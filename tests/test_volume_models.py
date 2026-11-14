"""Volume models built from stated dimensions stay equal to the catalog values they illustrate."""
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
