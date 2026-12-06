"""Guard the published candidate split and the physical scale of the GLB."""

from collections import Counter
import json
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.spatial.distance import pdist


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_giant_arc_model as arc
from render_glb_preview import accessor, read_glb


class GiantArcModel(unittest.TestCase):
    def test_published_membership_and_ambiguous_sightline(self):
        rows = arc.read_source()
        self.assertEqual(Counter(row.group for row in rows), {"main": 44, "secondary": 11})
        self.assertEqual(len({(row.ra_deg, row.dec_deg) for row in rows}), 55)
        index = next(i for i, row in enumerate(rows) if (row.plate, row.mjd, row.fiber) == (1464, 53091, 600))
        self.assertAlmostEqual(rows[index].z_abs, 0.809288, places=6)
        rows[index] = rows[index]._replace(z_abs=0.8455132842063904)
        self.assertFalse(arc.figure_groups_match(rows))

    def test_glb_retains_comoving_distances_and_catalog_calibration(self):
        manifest = json.loads((arc.MODELS.parent / "models.json").read_text())
        entry = next(entry for entry in manifest["models"] if entry["id"] == arc.MODEL_ID)
        length = json.loads((ROOT / "exports/json/dimensions/length.json").read_text())
        catalog = next(item for item in length["items"] if item["name"] == arc.ITEM)
        self.assertEqual(entry["matches"], {"length": [arc.ITEM]})
        self.assertAlmostEqual(entry["presentation"]["reference_size"] * arc.MPC_M / catalog["value"], 1, places=12)

        document, binary = read_glb(ROOT / entry["src"])
        clouds = []
        for mesh in document["meshes"]:
            primitive = mesh["primitives"][0]
            self.assertEqual(primitive["mode"], 0)
            clouds.append(accessor(document, binary, primitive["attributes"]["POSITION"]))
        self.assertEqual([len(cloud) for cloud in clouds], [44, 11])
        for node in document["nodes"]:
            self.assertTrue({"matrix", "translation", "rotation", "scale"}.isdisjoint(node))

        rows = arc.read_source()
        ra, dec = np.radians([(row.ra_deg, row.dec_deg) for row in rows]).T
        directions = np.column_stack((np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)))
        radii = [299792.458 / 70 * quad(lambda z: 1 / np.sqrt(0.27 * (1 + z)**3 + 0.73), 0, row.z_abs)[0]
                 for row in rows]
        separations = pdist(np.vstack(clouds))
        np.testing.assert_allclose(separations, pdist(directions * np.array(radii)[:, None]), rtol=0, atol=0.0001)
        self.assertAlmostEqual(separations.max(), 885.91, places=2)
