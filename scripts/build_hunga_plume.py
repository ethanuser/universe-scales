#!/usr/bin/env python3
"""Build the Hunga plume cloud-top model offline from pinned stereo heights."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from build_route_models import add_lines
from build_terrain3d2_models import CONFIG, NASA, ROOT, SOURCE, normals, palette
from build_terrain3d_models import digest, frame
from geo_glb_common import GLB, grid_indices
from register_model import register

MODEL_ID = "nasa-hunga-plume-top"
ITEM = "Hunga Tonga Eruption Plume"
CATALOG_METRES = 58_000
PAPER = "https://doi.org/10.1029/2022GL102341"
MODEL_DIR = ROOT / "content/visualizations/models"
INPUT_DIR = SOURCE / "hunga-tonga"


def cloud_triangles(valid):
    rows, cols = valid.shape
    native = grid_indices(rows, cols).reshape(-1, 2, 3)
    keep = valid.ravel()[native].all(axis=-1)
    # If the default diagonal misses a three-sample cell, use its other diagonal.
    corner = native[:, 0, 0]
    other = corner[:, None, None] + np.array([[[0, cols, cols + 1], [0, cols + 1, 1]]])
    other = other[~keep.any(axis=1)]
    triangles = np.concatenate((native[keep], other[valid.ravel()[other].all(axis=-1)]))
    return triangles[:, ::-1]  # Native latitude increases down the array, so +Y faces up.


def add_surface(glb, name, grid, triangles, colors):
    used, indices = np.unique(triangles.ravel(), return_inverse=True)
    mat = glb.material(name)
    glb.mesh_node(name, [glb.primitive(
        grid.reshape(-1, 3)[used], indices, mat,
        normals=normals(grid, triangles.ravel())[used],
        colors=colors.reshape(-1, 3)[used],
    )])
    return used


def build(path):
    source = INPUT_DIR / "data.npz"
    provenance = json.loads((INPUT_DIR / "provenance.json").read_text())
    if digest(source) != provenance["files"][source.name]:
        raise ValueError("Pinned Hunga stereo/bathymetry subset changed")
    config = CONFIG["hunga-tonga"]
    glb = GLB("Universe Scales NASA Hunga stereo cloud top")
    with np.load(source) as data:
        heights = data["heights"]
        sea_grid = frame(config, data["lonlat"], heights)
        add_surface(glb, "Historical NOAA ETOPO1 bathymetry", sea_grid,
                    grid_indices(*heights.shape).reshape(-1, 3), palette(heights, "hunga-tonga"))

        valid = data["cloud_valid"]
        cloud_m = np.where(valid, data["cloud_m"], 0.0)
        cloud = frame(config, data["cloud_ll"], cloud_m)
        # Use an altitude palette for legibility. The recorded heights set the vertices.
        stops = [32_000, 42_000, 53_000, 59_000]
        colors = [(0.16, 0.23, 0.39), (0.28, 0.41, 0.62), (0.58, 0.69, 0.81), (0.88, 0.89, 0.87)]
        rgb = np.stack([np.interp(cloud_m, stops, channel) for channel in zip(*colors)], axis=-1)
        used = add_surface(glb, "Retrieved cloud top", cloud, cloud_triangles(valid), rgb)
        points = np.setdiff1d(np.flatnonzero(valid), used)
        if points.size:
            mat = glb.material("Isolated cloud-top retrievals", (0.47, 0.61, 0.81, 1))
            coords = glb._accessor(cloud.reshape(-1, 3)[points].astype("<f4"), 5126, "VEC3", 34962, True)
            glb.mesh_node("Isolated cloud-top retrievals", [
                {"attributes": {"POSITION": coords}, "mode": 0, "material": mat},
            ])
            glb.doc["nodes"][-1]["extras"] = {"pointSize": {"max": 2, "perPixel": 0.008}}
        peak = cloud.reshape(-1, 3)[cloud_m.argmax()]

    # A measurement guide, separate from the data surface, spans sea level to the peak.
    x, h, z = 30_000, float(peak[1]), float(peak[2])
    add_lines(glb, "Altitude guide", [np.array(segment) for segment in (
        [(x, 0, z), (x, h, z)],
        [(x - 2_000, 0, z), (x + 2_000, 0, z)],
        [(x - 2_000, h, z), (x + 2_000, h, z)],
    )], (0.80, 0.36, 0.10, 1))
    glb.label_node("Approximate peak altitude", (x, h / 2, z), "58 km",
                   labelRole="dimension", labelOffset={"x": -23, "y": 0})
    glb.label_node("Altitude datum", (x, 0, z), "Sea level", labelOffset={"x": -20, "y": 16})
    glb.write(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare a fresh build with the registered GLB.")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        output = Path(tmp) / f"{MODEL_ID}.glb"
        build(output)
        if args.check:
            if output.read_bytes() != (MODEL_DIR / output.name).read_bytes():
                raise SystemExit("Hunga plume GLB differs from a fresh build")
            print(f"{MODEL_ID}: reproducible GLB")
            return
        entry = {
            "id": MODEL_ID,
            "source": NASA,
            "link_label": "NASA satellite data",
            "basis_url": PAPER,
            "basis_label": "Study of the eruption plume",
            "author": "Kristopher Bedka and Konstantin Khlopenkov, NASA Langley Research Center. Bathymetry by NOAA.",
            "license": "NASA data with unrestricted use and NOAA public-domain bathymetry",
            "license_url": NASA + "data/A2022015.0430.stereo_CTH.nc",
            "license_files": [f"sources/{MODEL_ID}.md"],
            "matches": {"length": [ITEM]},
            "representation": "scientific_data_surface",
            "volume_semantics": "not_applicable",
            "presentation": {
                "reference_size": CATALOG_METRES, "measure_axis": "y",
                "pitch": 22, "layout_width_factor": 1.3,
            },
            "note": "Satellite pairs measured the top of the plume near 04:37 UTC on 15 January 2022. "
                    "The colored surface follows those heights at true scale, and gaps mark missing retrievals. "
                    "The guide measures altitude above sea level. The lower surface shows historical Pacific "
                    "bathymetry. The crop covers 64 km around the peak and shows only the observed upper surface.",
            "processing": {
                "script": "scripts/build_hunga_plume.py",
                "provenance": str((INPUT_DIR / "provenance.json").relative_to(ROOT)),
                "units": "metres",
                "vertical_gain": 1,
            },
        }
        entry_path = Path(tmp) / "entry.json"
        entry_path.write_text(json.dumps(entry))
        register(entry_path, output, "length")


if __name__ == "__main__":
    main()
