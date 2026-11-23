#!/usr/bin/env python3
"""Reconstruct the published Giant Arc candidates as a comoving point cloud."""

import argparse
from collections import Counter
import csv
import hashlib
from itertools import product
import json
from pathlib import Path
import tempfile
from typing import NamedTuple
from urllib.request import urlopen

import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import cdist

from build_deepsky3d_models import LY_M, MPC_M, comoving_mpc, sky_frame, unit_vectors
from nebula_volume import srgb_to_linear
from register_model import MODELS, register
from volume_glb import VolumeGLB


MODEL_ID = "lopez-giant-arc-absorbers"
ITEM = "Putative Giant Arc"
PAPER = "https://doi.org/10.1093/mnras/stac2204"
SOURCE = "https://knowledge.lancashire.ac.uk/id/eprint/43480/"
CATALOG = "https://www.guangtunbenzhu.com/jhu-sdss-metal-absorber-catalog"
SOURCE_FILE = MODELS / "sources" / f"{MODEL_ID}.csv"
INPUTS = {
    "figure-paper.pdf": (
        "https://clok.uclan.ac.uk/43480/1/2201.06875v2.pdf",
        "6cebc1cf6cc7a373119dbe5cdd5ab3df3be0409c4500d60ca21ab498a2b13a49",
    ),
    "DR7.fits": (
        "https://s3.us-east-2.amazonaws.com/jhu-sdss-qsoabs/Absorber/Trimmed_SDSS_DR7_107.fits",
        "1377466ecd60e6a2af4dd55c168a51d5f1df71b27ca0f2b03cb003614f448325",
    ),
    "DR12.fits": (
        "https://s3.us-east-2.amazonaws.com/jhu-sdss-qsoabs/Absorber/Trimmed_BOSS_DR12_107.fits",
        "929f22dd3ad99726e2dfdd6ff56c17dfc20f886f9699fc8e66a9c38948c8cc36",
    ),
}
GROUPS = {"main": 44, "secondary": 11}
LINK_MPC = 95
REFERENCE_MPC = 3.3e9 * LY_M / MPC_M


class Absorber(NamedTuple):
    group: str
    release: str
    plate: int
    mjd: int
    fiber: int
    ra_deg: float
    dec_deg: float
    z_abs: float


def pinned_file(directory, filename):
    url, expected = INPUTS[filename]
    path = directory / filename
    if path.exists():
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=60) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {filename}")
    if not path.exists():
        path.write_bytes(data)
    return path


def figure_sightlines(paper):
    import pymupdf

    with pymupdf.open(paper) as document:
        paths = document[6].get_drawings()
    colors = {(0, 0, 0): "main", (1, 0, 0): "secondary"}
    markers = []
    for path in paths:
        if [item[0] for item in path["items"]] != ["c"] * 4:
            continue
        rect = path["rect"]
        x = (rect.x0 + rect.x1) / 2
        y = (rect.y0 + rect.y1) / 2
        # Figure 5 tick locations for RA 200/225 and Dec 30/45 in PDF points.
        ra = 200 + (x - 92.618) * 25 / (240.310 - 92.618)
        dec = 30 + (438.348 - y) * 15 / (438.348 - 323.680)
        markers.append((colors[path["color"]], ra, dec))
    if Counter(group for group, _, _ in markers) != GROUPS:
        raise ValueError("Figure 5 must contain 44 main and 11 secondary markers")
    return markers


def comoving_positions(rows):
    ra, dec, z = np.array([(r.ra_deg, r.dec_deg, r.z_abs) for r in rows]).T
    return unit_vectors(ra, dec) * comoving_mpc(z, h0=70, omega_m=0.27)[:, None]


def figure_groups_match(rows):
    if Counter(row.group for row in rows) != GROUPS or len(set(rows)) != sum(GROUPS.values()):
        return False
    points = comoving_positions(rows)
    count, labels = connected_components(cdist(points, points) <= LINK_MPC)
    return count == len(GROUPS) and len(set(zip(labels, (row.group for row in rows)))) == count


def match_sightline(catalogs, group, ra, dec):
    matches = []
    for release, data in catalogs.items():
        close = np.hypot(data["RA"] - ra, data["DEC"] - dec) < 0.001
        matches.extend(Absorber(group, release, int(row["PLATE"]), int(row["MJD"]), int(row["FIBER"]),
                                float(row["RA"]), float(row["DEC"]), float(row["ZABS"]))
                       for row in data[close])
    # Preserve distinct absorbers on a sightline. Prefer DR12 for repeated detections.
    latest = [row for row in matches if row.release == "DR12"]
    return [row for row in matches if row.release == "DR12" or
            all(abs(row.z_abs - other.z_abs) > 0.001 for other in latest)]


def prepare_source(directory, output):
    from astropy.io import fits

    markers = figure_sightlines(pinned_file(directory, "figure-paper.pdf"))
    catalogs = {}
    for release in ("DR7", "DR12"):
        with fits.open(pinned_file(directory, f"{release}.fits")) as hdus:
            data = hdus[1].data
            catalogs[release] = data[(0.742 <= data["ZABS"]) & (data["ZABS"] <= 0.862) & (data["ZQSO"] > 0.862)]
    candidates = [match_sightline(catalogs, *marker) for marker in markers]
    solutions = [rows for rows in product(*candidates) if figure_groups_match(rows)]
    if len(solutions) != 1:
        raise ValueError("Could not uniquely recover both Figure 5 groups at 95 Mpc")
    rows = sorted(solutions[0], key=lambda row: (row.group, row.ra_deg, row.dec_deg))
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(Absorber._fields)
        writer.writerows(rows)
    max_error = max(np.hypot(row.ra_deg - ra, row.dec_deg - dec)
                    for row, (_, ra, dec) in zip(solutions[0], markers))
    print(f"Matched {len(rows)} absorbers. Maximum plot cross-match residual: {max_error:.6f} degrees")


def read_source():
    with SOURCE_FILE.open(newline="") as stream:
        reader = csv.reader(stream)
        if tuple(next(reader)) != Absorber._fields:
            raise ValueError("Unexpected absorber CSV columns")
        rows = [Absorber(group, release, int(plate), int(mjd), int(fiber), float(ra), float(dec), float(z))
                for group, release, plate, mjd, fiber, ra, dec, z in reader]
    if not figure_groups_match(rows):
        raise ValueError("Absorber catalog does not reproduce both Figure 5 groups")
    return rows


def build(path):
    rows = read_source()
    points = comoving_positions(rows)
    positions = (points - points.mean(axis=0)) @ sky_frame(213, 39).T
    glb = VolumeGLB("Universe Scales Giant Arc absorber catalog conversion")
    material = glb.unlit("Mg II absorber markers")
    for group, color in (("main", (0.23, 0.65, 0.96)), ("secondary", (0.96, 0.52, 0.18))):
        samples = positions[[row.group == group for row in rows]]
        colors = np.broadcast_to(srgb_to_linear(np.array(color)), samples.shape)
        primitive = glb.points(samples, colors, material)
        glb.node(f"Candidate absorbers, {group} group", [primitive],
                 extras={"softPoints": True, "pointSize": {"perPixel": 1 / 58, "max": 8}})
    glb.write(path)


def registry_entry():
    return {
        "id": MODEL_ID, "source": SOURCE, "basis_url": PAPER, "link_label": "Lopez et al. (2022)",
        "author": "Alexia M. Lopez, Roger G. Clowes and Gerard M. Williger; Guangtun Zhu and Brice Ménard; SDSS",
        "license": "CC-BY-4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "license_files": ["licenses/CC-BY-4.0.txt", f"sources/{MODEL_ID}.md"],
        "matches": {"length": [ITEM]}, "geometry": "point cloud", "representation": "catalog",
        "volume_semantics": "not_a_volume", "closed_volume_checked": False,
        "presentation": {"reference_size": REFERENCE_MPC, "yaw": 0, "pitch": 0, "roll": 0},
        "processing": {"script": "scripts/build_giant_arc_model.py", "source_note": f"sources/{MODEL_ID}.md"},
        "note": "Blue and amber mark the 44 main and 11 secondary candidate absorbers in the published analysis. "
                "The distance to each marker is inferred from its absorption redshift using the paper’s cosmology. "
                "The two outermost tracers are 886 Mpc apart. The ruler uses the team’s rounded estimate for the "
                "pattern on the sky. The points show the reported selection, whose physical association is disputed.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare-source", type=Path, metavar="INPUT_DIR", help="reproduce the CSV from pinned inputs")
    mode.add_argument("--register", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        if args.prepare_source:
            args.prepare_source.mkdir(parents=True, exist_ok=True)
            prepared = directory / SOURCE_FILE.name
            prepare_source(args.prepare_source, prepared)
            SOURCE_FILE.write_bytes(prepared.read_bytes())
            return
        model = directory / f"{MODEL_ID}.glb"
        build(model)
        if args.check:
            if model.read_bytes() != (MODELS / model.name).read_bytes():
                raise SystemExit(f"Rebuild differs: {model.name}")
            print(f"Verified {model.name}")
        else:
            entry = directory / "entry.json"
            entry.write_text(json.dumps(registry_entry()))
            register(entry, model, "length")


if __name__ == "__main__":
    main()
