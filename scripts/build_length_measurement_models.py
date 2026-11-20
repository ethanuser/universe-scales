#!/usr/bin/env python3
"""Build the lightning footprint and BAO sound-horizon diagrams as GLBs."""

import argparse
import hashlib
import json
import math
import subprocess
import tempfile
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from PIL import Image

from build_measured_models import ball, merge, rod
from geo_glb_common import grid_indices
from register_model import MODELS, register as register_model
from volume_glb import VolumeGLB

LIGHTNING_KM = 829.0
EARTH_KM = 6371.0088
SOUND_HORIZON_MPC = 147.09
PETERSON = "https://doi.org/10.1175/BAMS-D-25-0037.1"
PLANCK = "https://doi.org/10.1051/0004-6361/201833910"
INPUTS = {
    "peterson.pdf": (
        "https://ntrs.nasa.gov/api/citations/20250007235/downloads/BAMS-D-25-0037_R2-1.pdf?attachment=true",
        "b3d5ea759918d9aee029feed154a74b7705b9ee88af574a27bf91d5513823302",
    ),
    "states.geojson": (
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_110m_admin_1_states_provinces_lines.geojson",
        "f204e94d5c4d16c6ce4b59ecb50e264bd95c22b9138d8a994c010c222e186aad",
    ),
}
FIGURE_SHA256 = "05b6561651eb6215613ea1182acc28588104c178483ea3527ca33b80217c6df0"
LIGHTNING_ID = "goes16-2017-megaflash"
BAO_ID = "planck-bao-sound-horizon"
BASE_PATH = Path("scripts/build_length_measurement_models.py")


def checked_file(directory, filename):
    url, digest = INPUTS[filename]
    path = directory / filename
    if path.exists():
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=30) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch: {filename}")
    if not path.exists():
        path.write_bytes(data)
    return path


def figure_footprint(paper, directory):
    """Extract the plotted GLM footprint as an occupancy grid, excluding the basemap."""
    base = directory / "figure"
    subprocess.run(["pdfimages", "-f", "4", "-l", "4", "-j", str(paper), str(base)], check=True)
    figure = directory / "figure-000.jpg"
    if hashlib.sha256(figure.read_bytes()).hexdigest() != FIGURE_SHA256:
        raise ValueError("The extracted figure does not match the pinned raster")
    x0, y0 = 425, 301
    with Image.open(figure) as source:
        pixels = np.asarray(source.crop((x0, y0, 825, 944)), dtype=np.int16)
    red, green, blue = np.moveaxis(pixels, -1, 0)
    ys, xs = np.nonzero((green - red >= 16) & (green - blue >= 16))
    cells, counts = np.unique(np.column_stack((xs // 8, ys // 7)), axis=0, return_counts=True)
    return cells[counts >= 3] * [8, 7] + [x0 + 3.5, y0 + 3]


def figure_lonlat(pixels):
    """Read longitude and latitude using the published 1.5 degree graticule."""
    return (np.asarray(pixels) - [246.5, 189.5]) * [9 / 797.5, -9 / 797.0] + [-99, 40.5]


def unit_vectors(lonlat):
    lon, lat = np.moveaxis(np.radians(lonlat), -1, 0)
    return np.stack((np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)), axis=-1)


def lightning_frame():
    # Tips of the published GLM trace beside the extent arrow. Use their midpoint and
    # direction. The author-reported separation, above, fixes the exact arc length.
    south, north = unit_vectors(figure_lonlat([(489, 936), (719, 308)]))
    up = south + north
    up /= np.linalg.norm(up)
    right = north - south
    right /= np.linalg.norm(right)
    return np.column_stack((right, up, np.cross(right, up)))


def earth_surface(x, z):
    return np.stack((x, np.sqrt(EARTH_KM**2 - x**2 - z**2) - EARTH_KM, z), axis=-1)


def draw_segments(glb, name, paths, material):
    """Draw drafting lines with fixed screen width using glTF LINES."""
    pairs = [np.stack((path[:-1], path[1:]), axis=1).reshape(-1, 3) for path in paths]
    positions = np.concatenate(pairs).astype(np.float32)
    attribute = glb._accessor(positions, 5126, "VEC3", 34962, True)
    glb.mesh_node(name, [{"attributes": {"POSITION": attribute}, "material": material, "mode": 1}])


def draw_rods(glb, name, paths, radius, material):
    parts = [rod(a, b, radius, segments=6) for path in paths for a, b in zip(path[:-1], path[1:])]
    pos, idx, normals = merge(parts)
    glb.mesh_node(name, [glb.primitive(pos, idx, material, normals=normals)])


def state_paths(states, frame, half_width, half_depth):
    """Resample state boundaries on the reference sphere and crop to the display window."""
    for feature in states["features"]:
        vertices = feature["geometry"]["coordinates"]
        # Subdivide to 0.02 degrees so the borders follow the surface between vertices.
        steps = [np.linspace(a, b, math.ceil(math.dist(a, b) / 0.02) + 1)[:-1]
                 for a, b in zip(vertices[:-1], vertices[1:])]
        points = unit_vectors(np.vstack([*steps, vertices[-1]])) @ frame
        points = points * EARTH_KM - [0, EARTH_KM, 0]
        inside = ((np.abs(points[:, 0]) < half_width) & (points[:, 1] > -70)
                  & (np.abs(points[:, 2]) < half_depth))
        for run in np.split(points[inside], np.flatnonzero(np.diff(np.flatnonzero(inside)) > 1) + 1):
            if len(run) > 1:
                yield run + [0, 0.12, 0]


def build_lightning(path, inputs):
    paper = checked_file(inputs, "peterson.pdf")
    states = json.loads(checked_file(inputs, "states.geojson").read_bytes())
    with tempfile.TemporaryDirectory() as temporary:
        pixels = figure_footprint(paper, Path(temporary))
    frame = lightning_frame()
    glb = VolumeGLB("Universe Scales lightning footprint builder")
    half_width, half_depth = 450, 270
    x, z = np.meshgrid(np.linspace(-half_width, half_width, 91), np.linspace(-half_depth, half_depth, 55))
    patch = earth_surface(x, z).reshape(-1, 3)
    base = glb.unlit("Spherical Earth reference surface", color=(0.024, 0.053, 0.083, 1), blend=False)
    glb.mesh_node("Earth curvature", [glb.primitive(patch, grid_indices(*x.shape), base)])
    borders = glb.unlit("State boundaries", color=(0.125, 0.217, 0.295, 1), blend=False)
    draw_segments(glb, "Natural Earth state boundaries", state_paths(states, frame, half_width, half_depth), borders)

    footprint = (unit_vectors(figure_lonlat(pixels)) @ frame) * EARTH_KM - [0, EARTH_KM, 0]
    points = glb.unlit("Optical detections", blend=False)
    positions = footprint + [0, 0.16, 0]
    point_cloud = glb.points(positions, np.tile([0.14, 0.73, 0.97], (len(positions), 1)), points)
    glb.node("Digitized GLM footprint", [point_cloud], extras={"pointSize": {"perPixel": 0.012, "max": 4}})

    arc = np.linspace(-LIGHTNING_KM / 2, LIGHTNING_KM / 2, 129) / EARTH_KM
    right = EARTH_KM * np.sin(arc)
    span = earth_surface(right, np.zeros_like(right)) + [0, 0.20, 0]
    amber = glb.unlit("Certified maximum extent", color=(1.0, 0.54, 0.17, 1), blend=False)
    draw_rods(glb, "829 km geodesic", [span], 1.8, amber)
    for name, point in zip(("Southern extreme", "Northern extreme"), span[[0, -1]]):
        pos, idx, normals = ball(point, 4.8)
        glb.mesh_node(name, [glb.primitive(pos, idx, amber, normals=normals)])
    glb.label_node("Footprint annotation", (0, 0, -200), "Satellite footprint")
    glb.label_node("Length annotation", (0, 0, 253), "829 km horizontal span", labelRole="dimension")
    glb.write(path)


def build_bao(path):
    glb = VolumeGLB("Universe Scales sound-horizon builder")
    radius = SOUND_HORIZON_MPC
    # One octant of the spherical front around a point perturbation. Omit the
    # pole row from the grid and close it with a non-degenerate triangle fan.
    theta, phi = np.meshgrid(np.linspace(0, math.pi / 2, 33)[1:], np.linspace(0, math.pi / 2, 33), indexing="ij")
    surface = np.stack((np.sin(theta) * np.cos(phi), np.cos(theta), -np.sin(theta) * np.sin(phi)), axis=-1)
    normals = np.vstack((surface.reshape(-1, 3), [0, 1, 0]))
    pole = len(normals) - 1
    top = np.column_stack((np.full(32, pole), np.arange(32), np.arange(1, 33))).ravel()
    indices = np.concatenate((grid_indices(*theta.shape), top))
    material = glb.material("Idealized acoustic wavefront", color=(0.12, 0.53, 0.81, 0.27),
                            blend=True, emissive=(0.07, 0.23, 0.36))
    glb.mesh_node("Sound horizon octant", [glb.primitive(normals * radius, indices, material, normals=normals)])

    guide = glb.unlit("Wavefront guides", color=(0.17, 0.62, 0.90, 1), blend=False)
    draw_segments(glb, "Three section arcs", [surface[-1] * radius, normals[[-1, *range(0, pole, 33)]] * radius,
                                             normals[[-1, *range(32, pole, 33)]] * radius], guide)
    amber = glb.unlit("Comoving radius marker", color=(1.0, 0.54, 0.17, 1), blend=False)
    origin, endpoint = (0, 0, 0), (radius, 0, 0)
    draw_rods(glb, "147.09 Mpc comoving radius", [np.array([origin, endpoint])], 0.75, amber)
    for name, center in (("Initial perturbation", origin), ("Wavefront intersection", endpoint)):
        pos, idx, nrm = ball(center, 2.2)
        glb.mesh_node(name, [glb.primitive(pos, idx, amber, normals=nrm)])
    glb.label_node("Radius annotation", (radius / 2, -11, 0), "147.09 Mpc radius", labelRole="dimension")
    glb.label_node("Wavefront annotation", (radius * 0.54, radius * 0.82, -radius * 0.20), "Idealized wavefront")
    glb.write(path)


ENTRIES = {
    LIGHTNING_ID: {
        "item": "Longest Lightning Flash",
        "source": PETERSON,
        "basis_label": "Peterson et al. (2025), GOES-16 GLM and WMO certification",
        "representation": "measurement_diagram",
        "presentation": {"reference_size": LIGHTNING_KM, "pitch": 58, "layout_width_factor": 1.14},
        "note": "Cyan marks sample the 22 October 2017 flash footprint published from GOES-16 optical detections. "
                "The marked 829 km arc gives the certified maximum horizontal separation (±8 km). Detection "
                "positions and state boundaries are projected onto the same curved Earth reference surface. "
                "Branch altitudes and channel lengths were outside this satellite measurement.",
    },
    BAO_ID: {
        "item": "Baryon Acoustic Oscillation Scale",
        "source": PLANCK,
        "basis_label": "Planck 2018 results VI, Table 2",
        "representation": "measurement_diagram",
        "presentation": {"reference_size": SOUND_HORIZON_MPC, "pitch": 14, "yaw": -20, "layout_width_factor": 1.2},
        "note": "An idealized spherical sound wave around one initial density perturbation, drawn as an open octant. "
                "The amber radius is the 147.09 Mpc comoving sound horizon inferred from Planck data at the end "
                "of baryon drag. In galaxy surveys, BAO appears as a statistical preference for pairs near this "
                "separation, across many overlapping perturbations.",
    },
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="*", choices=tuple(ENTRIES), default=None)
    parser.add_argument("--inputs", type=Path, help="directory to cache the pinned lightning inputs")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--register", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        inputs = args.inputs or directory
        inputs.mkdir(parents=True, exist_ok=True)
        for model_id in args.models or ENTRIES:
            path = directory / f"{model_id}.glb"
            if model_id == LIGHTNING_ID:
                build_lightning(path, inputs)
            else:
                build_bao(path)
            if args.check:
                if path.read_bytes() != (MODELS / path.name).read_bytes():
                    raise SystemExit(f"Rebuild differs: {path.name}")
                print(f"Verified {path.name}")
                continue
            metadata = dict(ENTRIES[model_id])
            item = metadata.pop("item")
            entry = {
                "id": model_id, "author": "Universe Scales", "license": "CC0-1.0",
                "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
                "basis_url": metadata["source"], "link_label": "Model basis",
                "matches": {"length": [item]},
                "processing": {"script": str(BASE_PATH), "source_note": f"sources/{model_id}.md"},
                **metadata,
            }
            config = directory / "entry.json"
            config.write_text(json.dumps(entry))
            register_model(config, path, "length")


if __name__ == "__main__":
    main()
