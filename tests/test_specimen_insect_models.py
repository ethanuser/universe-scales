"""Check the exhibited length against the actual specimen GLB vertices."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_model_assets import float_vectors, read_glb, scene_bounds  # noqa: E402


class SpecimenInsectModels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry = ROOT / "content/visualizations/models.json"
        catalog = ROOT / "exports/json/dimensions/length.json"
        cls.models = {model["id"]: model for model in json.loads(registry.read_text())["models"]}
        cls.lengths = {item["name"]: item["value"] for item in json.loads(catalog.read_text())["items"]}

    def load(self, model_id, axis):
        entry = self.models[model_id]
        name, = entry["matches"]["length"]
        self.assertEqual(entry["presentation"]["measure_axis"], axis)
        self.assertAlmostEqual(entry["presentation"]["reference_size"] / 1000, self.lengths[name])
        return self.lengths[name] * 1000, read_glb((ROOT / entry["src"]).read_bytes())

    def test_titan_is_calibrated_to_body_excluding_antennae(self):
        length, (document, binary) = self.load("titan-beetle-morphology", "y")
        body = next(mesh for mesh in document["meshes"] if mesh["name"].startswith("Body,"))
        y = [point[1] for primitive in body["primitives"] for point in float_vectors(
            document, binary, primitive["attributes"]["POSITION"])]
        self.assertAlmostEqual(max(y) - min(y), length, places=4)
        self.assertGreater(scene_bounds(document, binary)["max"][1], max(y))

    def test_birdwing_has_four_two_sided_wings_at_the_listed_span(self):
        span, (document, binary) = self.load("queen-alexandra-birdwing-specimen", "x")
        bounds = scene_bounds(document, binary)
        self.assertAlmostEqual(bounds["max"][0] - bounds["min"][0], span, places=4)
        wings = [mesh for mesh in document["meshes"] if mesh["name"].endswith("wing")]
        self.assertEqual(len(wings), 4)
        for wing in wings:
            self.assertEqual(len({side["material"] for side in wing["primitives"]}), 2)


if __name__ == "__main__":
    unittest.main()
