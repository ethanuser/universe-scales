"""Volume models built from stated dimensions stay equal to the catalog values they illustrate."""
import json
import math
import sys
import tempfile
import unittest
from itertools import combinations
from pathlib import Path
from unittest.mock import patch

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_volume_models as builder  # noqa: E402


class VolumeModels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.listed = {i["name"]: i["value"] for i in yaml.safe_load((ROOT / "exports/frontend/volume.yaml").read_text())["items"]}
        cls.registry = {e["id"]: e for e in json.loads((ROOT / "content/visualizations/models.json").read_text())["models"]}

    def test_built_volume_matches_the_current_catalog_value(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, meta in builder.MODELS.items():
                with self.subTest(name=name):
                    # A catalog edit must be carried into the model, not left behind.
                    self.assertAlmostEqual(meta["volume"] / self.listed[meta["item"]], 1, delta=0.01)
                    _, volume = meta["build"](Path(tmp) / f"{name}.glb")
                    if volume is not None:
                        self.assertAlmostEqual(volume / meta["volume"], 1, delta=0.01)

    def test_registry_entries_are_calibrated_to_the_listed_volume(self):
        for name, meta in builder.MODELS.items():
            with self.subTest(name=name):
                entry = self.registry[f"volume-{name}"]
                self.assertEqual(entry["matches"], {"volume": [meta["item"]]})
                if meta.get("geometry") == "sphere":
                    self.assertEqual(entry["geometry"], "sphere")
                    continue
                unit = {"salt-grain": 1e-6, "raindrop": 1e-3, "ecoli": 1e-6,
                        "hela": (3 * meta["volume"] / (4 * math.pi)) ** (1 / 3)}.get(name, 1.0)
                self.assertAlmostEqual(entry["presentation"]["reference_size"] * unit / meta["volume"] ** (1 / 3), 1, places=9)

    def test_pool_water_draws_only_the_surface(self):
        for build, width, length, depth in ((builder.swimming_pool, 8, 4, 1.25),
                                            (builder.olympic_pool, 50, 25, 2)):
            with self.subTest(build=build.__name__), patch.object(builder.Model, "write", autospec=True) as write:
                _, volume = build(None)
                parts = write.call_args.args[0].parts
                water = np.asarray(parts["water"])
                self.assertEqual(water.shape, (2, 3, 3))
                self.assertTrue(np.all(water[:, :, 1] == 0))
                normals = np.cross(water[:, 1] - water[:, 0], water[:, 2] - water[:, 0])
                self.assertTrue(np.all(normals[:, 1] > 0))
                self.assertAlmostEqual(normals[:, 1].sum() / 2, width * length)
                floor = np.asarray(parts["tile"][:12])
                self.assertAlmostEqual(floor[:, :, 1].max(), -depth)
                self.assertAlmostEqual(volume, width * length * depth)

    def test_olympic_lane_marking_tops_do_not_overlap(self):
        with patch.object(builder.Model, "write", autospec=True) as write:
            builder.olympic_pool(None)
        triangles = np.asarray(write.call_args.args[0].parts["line"]).reshape(-1, 12, 3, 3)
        # Each marking is a rectangular block. Positive area in both axes means two tops overlap.
        bounds = [(block.min(axis=(0, 1))[[0, 2]], block.max(axis=(0, 1))[[0, 2]]) for block in triangles]
        for (low1, high1), (low2, high2) in combinations(bounds, 2):
            self.assertFalse(np.all(np.minimum(high1, high2) - np.maximum(low1, low2) > 1e-10))


if __name__ == "__main__":
    unittest.main()
