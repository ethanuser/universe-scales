"""Check the native metre scale and separate surveyed depth guide in the GLBs."""
import json
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_length_relief import CONFIG, SOUNDING, SOURCES
from render_glb_preview import accessor, read_glb


class LengthReliefTests(unittest.TestCase):
    def test_terrain_and_catalog_reference_stay_in_metres(self):
        registry = json.loads((ROOT / "content/visualizations/models.json").read_text())["models"]
        dataset = json.loads((ROOT / "exports/json/dimensions/length.json").read_text())
        values = {item["name"]: item["value"] for item in dataset["items"]}
        for model_id, config in CONFIG.items():
            with self.subTest(model=model_id):
                entry = next(model for model in registry if model["id"] == model_id)
                self.assertEqual(entry["presentation"]["reference_size"], values[config["item"]])
                doc, data = read_glb(ROOT / entry["src"])
                terrain = doc["meshes"][0]["primitives"][0]
                points = accessor(doc, data, terrain["attributes"]["POSITION"])
                with np.load(SOURCES / f"{model_id}.npz") as source:
                    degrees_to_m = np.pi * 6378137 / 180
                    lon0, lat0 = config["center"]
                    east = (source["longitude"] - lon0) * degrees_to_m * np.cos(np.deg2rad(lat0))
                    south = (lat0 - source["latitude"]) * degrees_to_m
                    np.testing.assert_allclose(np.ptp(points[:, [0, 2]], axis=0),
                                               [np.ptp(east), np.ptp(south)], atol=0.02, rtol=0)
                    expected_heights = source["elevation_m"].ravel() - config["datum"]
                    np.testing.assert_allclose(points[:, 1], expected_heights, atol=0.001, rtol=0)
                    indices = accessor(doc, data, terrain["indices"]).reshape(-1, 3)
                    self.assertEqual(len(indices), 2 * (len(east) - 1) * (len(south) - 1))

    def test_baikal_sounding_at_published_position(self):
        model_id = "etopo-baikal-central-basin"
        doc, _ = read_glb(ROOT / f"content/visualizations/models/{model_id}.glb")
        guide = next(node for node in doc["nodes"] if "screenLine" in node.get("extras", {}))
        x, y, z = guide["translation"]
        lon0, lat0 = CONFIG[model_id]["center"]
        degrees_to_m = np.pi * 6378137 / 180
        self.assertAlmostEqual(lon0 + x / (degrees_to_m * np.cos(np.deg2rad(lat0))), SOUNDING[0])
        self.assertAlmostEqual(lat0 - z / degrees_to_m, SOUNDING[1])
        self.assertEqual(guide["extras"]["screenLine"], {"axis": "y", "length": 1642})
        self.assertEqual(y + guide["scale"][1] / 2, 0)
        self.assertEqual(y - guide["scale"][1] / 2, -1642)
