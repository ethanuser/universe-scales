"""Check the measured altitude and geographic length conventions in the delivered GLBs."""

import json
from pathlib import Path
import sys
import unittest

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_danyang_bridge as bridge
import build_hunga_plume as hunga
from build_route_models import geographic_frame, geodesic_km, lines_from_geojson
from build_terrain3d_models import coordinates, frame
from render_glb_preview import accessor, read_glb


class HungaAndDanyangModels(unittest.TestCase):
    def scene(self, module):
        return read_glb(module.MODEL_DIR / f"{module.MODEL_ID}.glb")

    def primitive(self, doc, binary, name):
        mesh = next(mesh for mesh in doc["meshes"] if mesh["name"] == name)
        primitive = mesh["primitives"][0]
        return accessor(doc, binary, primitive["attributes"]["POSITION"]), primitive

    def test_hunga_vertices_and_faces_follow_native_samples(self):
        doc, binary = self.scene(hunga)
        with np.load(hunga.INPUT_DIR / "data.npz") as source:
            shape = source["cloud_valid"].shape
            grid = frame(hunga.CONFIG["hunga-tonga"], source["cloud_ll"], source["cloud_m"]).astype(np.float32)
            valid = source["cloud_valid"]
        mesh, primitive = self.primitive(doc, binary, "Retrieved cloud top")
        isolated, _ = self.primitive(doc, binary, "Isolated cloud-top retrievals")
        self.assertEqual(len(mesh) + len(isolated), 449)
        self.assertEqual(set(map(tuple, np.vstack([mesh, isolated]))), set(map(tuple, grid[valid])))

        # No face may span a missing row, missing column or unsampled grid cell.
        sample = {tuple(grid[r, c]): (r, c) for r, c in np.ndindex(shape) if valid[r, c]}
        rows_cols = np.array([sample[tuple(point)] for point in mesh])
        faces = accessor(doc, binary, primitive["indices"]).reshape(-1, 3)
        self.assertTrue(np.all(np.ptp(rows_cols[faces], axis=1) == 1))
        guide, _ = self.primitive(doc, binary, "Altitude guide")
        self.assertEqual(guide[:, 1].min(), 0)
        self.assertAlmostEqual(guide[:, 1].max(), float(grid[valid, 1].max()), places=3)

    def test_danyang_tracks_and_unexaggerated_context(self):
        tracks = json.loads((bridge.INPUT_DIR / "tracks.geojson").read_text())
        lines = lines_from_geojson(tracks)
        self.assertEqual([len(line) for line in lines], [705, 555])
        np.testing.assert_allclose([geodesic_km(line) for line in lines], [164.7446, 164.7423], atol=0.0001)

        doc, binary = self.scene(bridge)
        mesh, _ = self.primitive(doc, binary, "Copernicus elevations with mapped railway alignment")
        with np.load(bridge.INPUT_DIR / "terrain.npz") as source:
            lonlat = coordinates({"bounds": bridge.WINDOW, "shape": bridge.GRID})
            expected = geographic_frame(lonlat, bridge.CENTER, source["heights_m"] / 1000)
        np.testing.assert_array_equal(mesh, expected.reshape(-1, 3).astype(np.float32))
        ruler = next(node for node in doc["nodes"] if node.get("extras", {}).get("screenLine", {}).get("axis") == "x")
        self.assertEqual(ruler["extras"]["screenLine"]["length"], 164.851)

    def test_model_units_match_catalog_values(self):
        length = yaml.safe_load((ROOT / "data/length.yaml").read_text())
        values = {item["name"]: item["value"] for item in length["items"]}
        registry = json.loads((hunga.MODEL_DIR.parent / "models.json").read_text())
        entries = {entry["id"]: entry for entry in registry["models"]}
        for module, metres_per_unit in [(hunga, 1), (bridge, 1000)]:
            with self.subTest(item=module.ITEM):
                entry = entries[module.MODEL_ID]
                self.assertEqual(entry["matches"]["length"], [module.ITEM])
                self.assertAlmostEqual(entry["presentation"]["reference_size"] * metres_per_unit, values[module.ITEM])
