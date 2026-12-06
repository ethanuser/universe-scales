"""Check the native metre scale and separate surveyed depth guide in the GLBs."""
import json
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_length_relief import CONFIG, SOUNDING, SOURCES, retained_rows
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
                    heights = source["elevation_m"].astype(float) - config["datum"]
                    lat = np.repeat(source["latitude"][:, None], len(east), axis=1)
                    z = np.repeat(south[:, None], len(east), axis=1)
                    keep, _ = retained_rows(config, lat, z, heights)
                    south = south[keep]
                    np.testing.assert_allclose(np.ptp(points[:, [0, 2]], axis=0),
                                               [np.ptp(east), np.ptp(south)], atol=0.02, rtol=0)
                    np.testing.assert_allclose(points[:, 1], heights[keep].ravel(), atol=0.001, rtol=0)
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
        # The guide stands just in front of the cut face, which is the grid row nearest the sounding.
        self.assertLess(abs(lat0 - z / degrees_to_m - SOUNDING[1]), 0.006)
        self.assertEqual(guide["extras"]["screenLine"], {"axis": "y", "length": 1642})
        self.assertEqual(y + guide["scale"][1] / 2, 0)
        self.assertEqual(y - guide["scale"][1] / 2, -1642)


class MaunaKeaGuideTests(unittest.TestCase):
    def test_guide_runs_listed_height_down_from_summit_to_block_base(self):
        model_id = "etopo-mauna-kea-relief"
        doc, data = read_glb(ROOT / f"content/visualizations/models/{model_id}.glb")
        terrain = accessor(doc, data, doc["meshes"][0]["primitives"][0]["attributes"]["POSITION"])
        guide = next(node for node in doc["nodes"] if "screenLine" in node.get("extras", {}))
        top = guide["translation"][1] + guide["scale"][1] / 2
        self.assertAlmostEqual(top, float(terrain[:, 1].max()), places=2)
        self.assertEqual(guide["extras"]["screenLine"], {"axis": "y", "length": 10211})
        walls = np.concatenate([accessor(doc, data, p["attributes"]["POSITION"])
                                for p in doc["meshes"][0]["primitives"][1:]])
        self.assertAlmostEqual(float(walls[:, 1].min()), top - 10211, places=1)
