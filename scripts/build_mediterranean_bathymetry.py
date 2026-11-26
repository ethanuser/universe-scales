#!/usr/bin/env python3
"""Convert the pinned ETOPO1 sample to a closed Mediterranean water shell."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from scipy.ndimage import label

from build_everest_dem import glb_primitive
from build_tahoe_bathymetry import make_shell
from fetch_model_assets import pack_glb


ETOPO_HASH = "9c29be177916f54ce37d5837cfea259d6e73aa96f447f74358dfed7d557ac1b0"
EARTH_RADIUS = 6371007.181  # WGS84 authalic sphere
STEP = .2
CATALOG_VOLUME = 3.708e15


def sea_mask(depths, lat, lon):
    """Select the connected basin after cutting its outlets at grid resolution."""
    east, north = np.meshgrid(lon, lat)
    # Grid approximations to Gibraltar, the Dardanelles and the Suez Canal.
    west = east >= -6.000001
    aegean = (east < 26.2) | (north < 40)
    suez = (east < 31.9) | (north > 31.1)
    groups, _ = label((depths > 0) & west & aegean & suez)
    central_basin = groups[np.argmin(abs(lat - 35)), np.argmin(abs(lon - 18))]
    if not central_basin:
        raise ValueError('No submerged grid cell at the Mediterranean seed point')
    return groups == central_basin


def read_grid(csv):
    if sha256(csv.read_bytes()).hexdigest() != ETOPO_HASH:
        raise ValueError('Unexpected ETOPO1 CSV checksum')
    rows = np.loadtxt(csv, delimiter=',')
    lat, lon = (np.unique(rows[:, i]) for i in (0, 1))
    if not (np.allclose(np.diff(lat), STEP) and np.allclose(np.diff(lon), STEP)
            and np.array_equal(rows[:, :2], np.column_stack((np.repeat(lat, len(lon)), np.tile(lon, len(lat)))))):
        raise ValueError('Unexpected grid order or sampling')
    lat = lat[::-1]
    depths = -rows[:, 2].reshape(len(lat), len(lon))[::-1]
    return np.where(sea_mask(depths, lat, lon), depths, 0), lat, lon


def equal_earth(lon, lat):
    """Equal Earth on an authalic sphere, centered on 15 E; +Z points south."""
    a1, a2, a3, a4 = 1.340264, -.081106, .000893, .003796
    theta = np.arcsin(np.sqrt(3) / 2 * np.sin(np.radians(lat)))
    derivative = a1 + 3 * a2 * theta**2 + 7 * a3 * theta**6 + 9 * a4 * theta**8
    x = EARTH_RADIUS * 2 * np.sqrt(3) * np.radians(lon - 15) * np.cos(theta) / (3 * derivative)
    z = -EARTH_RADIUS * theta * (a1 + a2 * theta**2 + a3 * theta**6 + a4 * theta**8)
    return x, z


def build(depths, lat, lon, output):
    positions, faces, depth, discarded = make_shell(depths, STEP, block=1)
    x, z = equal_earth(positions[:, 0].astype(float) + lon.mean(), lat.mean() - positions[:, 2])
    positions[:, 0], positions[:, 2] = x, z - (z.min() + z.max()) / 2
    tri = positions[faces].astype(float)
    face_normals = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    normals = np.zeros_like(positions, dtype=float)
    for i in range(3):
        np.add.at(normals, faces[:, i], face_normals)
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    volume = float(np.einsum('ij,ij->', tri[:, 0], face_normals) / 6)
    grid_volume = float((depths * np.cos(np.radians(lat))[:, None]).sum() * (EARTH_RADIUS * np.radians(STEP))**2)
    if not (abs(volume / grid_volume - 1) < .02 and abs(volume / CATALOG_VOLUME - 1) < .04
            and len(faces) < 60000 and np.isfinite(normals).all()):
        raise ValueError(f'Unexpected shell: {volume=}, {grid_volume=}, {len(faces)=}')
    fraction = (depth / 5000).clip(0, 1)[:, None]
    color = (1 - fraction) * [.15, .63, .60] + fraction * [.012, .047, .16]
    document = {
        'asset': {'version': '2.0', 'generator': 'Universe Scales ETOPO1 conversion'},
        'scene': 0, 'scenes': [{'nodes': [0]}],
        'nodes': [{'mesh': 0, 'name': 'Mediterranean water column'}],
        'materials': [{'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': .88}}],
        'bufferViews': [], 'accessors': [],
    }
    binary = bytearray()
    surface = glb_primitive(document, binary, positions, normals, np.vstack((color, color * .72)), faces.ravel(), 0)
    document['meshes'] = [{'primitives': [surface]}]
    document['buffers'] = [{'byteLength': len(binary)}]
    built = pack_glb(document, binary)
    if len(built) > 1500000:
        raise ValueError('Mediterranean model exceeds the mobile asset budget')
    output.write_bytes(built)
    return {'source_grid_volume_m3': grid_volume, 'mesh_volume_m3': volume, 'discarded_top_triangles': discarded,
            'extent_m': np.ptp(positions, axis=0).tolist(), 'reference_size': float(np.cbrt(volume)),
            'triangles': len(faces), 'bytes': len(built), 'sha256': sha256(built).hexdigest()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('etopo_csv', 'output'):
        parser.add_argument(field, type=Path)
    args = parser.parse_args()
    print(json.dumps(build(*read_grid(args.etopo_csv), args.output), indent=2))
