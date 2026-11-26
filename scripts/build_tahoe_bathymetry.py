#!/usr/bin/env python3
"""Convert the public USGS DDS-55 Tahoe grid into a closed water-volume GLB.

Stage lt_bathy.e00.gz from the URL in the source note. The numeric E00 grid
(not the colorized TIFF) contains bed elevations in metres.
"""

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from build_everest_dem import glb_primitive
from fetch_model_assets import pack_glb


SOURCE_SHA256 = "59ba7f215e2d7b5f0e1d293b2c309d24ba2ab1447631c63e141d237384852037"
LAKE_LEVEL = 1899.0
CELL = 10
ROWS, COLS = 3416, 1992
BLOCK = 24


def read_depths(path):
    compressed = path.read_bytes()
    if hashlib.sha256(compressed).hexdigest() != SOURCE_SHA256:
        raise ValueError("Unexpected USGS grid checksum")
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
        header = [next(stream) for _ in range(6)]
        if not header[0].startswith(b"EXP  0 ") or header[1].strip() != b"GRD  2":
            raise ValueError("Expected the uncompressed E00 floating-point grid")
        if tuple(map(int, header[2][:20].split())) != (COLS, ROWS):
            raise ValueError("Unexpected grid dimensions")
        # E00 packs five 14-character fields per line and pads each raster row.
        lines = (line.rstrip(b"\r\n") for line in stream)
        fields = (line[i:i+14] for line in lines for i in range(0, len(line), 14))
        stride = (COLS + 4) // 5 * 5
        bed = np.fromiter(map(float, fields), dtype=np.float64, count=ROWS * stride).reshape(ROWS, stride)[:, :COLS]
        if stream.readline().strip() != b"EOG":
            raise ValueError("Grid data did not end at the expected row")
    valid = bed > -1e30
    if not np.all((bed[valid] > 1300) & (bed[valid] < LAKE_LEVEL)):
        raise ValueError("Invalid lakebed elevation")
    return np.where(valid, LAKE_LEVEL - bed, 0)


def make_shell(depths, spacing, *, block=BLOCK):
    """Clip the block-averaged grid at 50% wet coverage, then cap at water level."""
    rows, cols = depths.shape
    pad = tuple((0, -n % block) for n in depths.shape)
    reduced_shape = ((rows + block - 1) // block, block, (cols + block - 1) // block, block)
    count = np.pad(depths > 0, pad).reshape(reduced_shape).sum(axis=(1, 3))
    total = np.pad(depths, pad).reshape(reduced_shape).sum(axis=(1, 3))
    depth = np.pad(total / np.maximum(count, 1), 1)
    wet = (np.pad(count, 1) / block**2).ravel()
    # Grid rows are north to south; +Z points south in the emitted model.
    rr, cc = np.indices(depth.shape)
    nodes = np.stack(((cc - (depth.shape[1] - 1) / 2) * block * spacing, depth,
                      (rr - (depth.shape[0] - 1) / 2) * block * spacing), axis=-1).reshape(-1, 3)
    points, faces, vertices = [], [], {}

    def vertex(a, b=None):
        key = (a,) if b is None else tuple(sorted((a, b)))
        if key not in vertices:
            vertices[key] = len(points)
            point = nodes[a]
            if b is not None:
                fraction = (.5 - wet[a]) / (wet[b] - wet[a])
                point = point + (nodes[b] - point) * fraction
            points.append(point)
        return vertices[key]

    stride = depth.shape[1]
    for row in range(depth.shape[0] - 1):
        for col in range(stride - 1):
            a = row * stride + col
            for triangle in ((a, a + stride, a + 1), (a + 1, a + stride, a + stride + 1)):
                polygon = []
                for start, end in zip(triangle, (*triangle[1:], triangle[0])):
                    # Treat exact threshold samples as shoreline vertices, not
                    # duplicate endpoints from adjoining clipped edges.
                    if wet[start] >= .5:
                        polygon.append(vertex(start))
                    if (wet[start] < .5 < wet[end]) or (wet[end] < .5 < wet[start]):
                        polygon.append(vertex(start, end))
                faces.extend((polygon[0], polygon[i], polygon[i+1]) for i in range(1, len(polygon) - 1))
    faces = np.array(faces)
    candidates = np.concatenate((faces[:, :2], faces[:, 1:], faces[:, [2, 0]]))
    graph = coo_matrix((np.ones(len(candidates), dtype=bool), candidates.T), shape=(len(points), len(points))).tocsr()
    _, components = connected_components(graph, directed=False)
    groups = components[faces[:, 0]]
    main = groups == np.bincount(groups).argmax()
    if main.mean() < .97:
        raise ValueError(f"Main basin contains only {main.mean():.1%} of the clipped footprint triangles")
    used, remapped = np.unique(faces[main], return_inverse=True)
    points = np.asarray(points)[used]
    faces = remapped.reshape(-1, 3)
    bottom = points.copy()
    bottom[:, 1] *= -1
    top = points.copy()
    top[:, 1] = 0
    n = len(points)
    boundary = set()
    for a, b, c in faces:
        for edge in ((a, b), (b, c), (c, a)):
            a1, b1 = edge
            if (b1, a1) in boundary:
                boundary.remove((b1, a1))
            else:
                boundary.add(edge)
    sides = [face for a, b in sorted(boundary) for face in ((b, a, a+n), (b, a+n, b+n))]
    return (np.vstack((top, bottom)).astype("<f4"), np.vstack((faces, faces[:, ::-1] + n, sides)),
            points[:, 1], int(np.count_nonzero(~main)))


def build(depths, output):
    pos, faces, vertex_depth, discarded = make_shell(depths, CELL)
    triangles = pos[faces].astype(np.float64)
    face_normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    normals = np.zeros_like(pos, dtype=np.float64)
    for i in range(3):
        np.add.at(normals, faces[:, i], face_normals)
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    volume = np.einsum("ij,ij->", triangles[:, 0], face_normals) / 6
    grid_volume = depths.sum() * CELL**2
    if not (abs(volume / grid_volume - 1) < .01 and len(faces) < 60000):
        raise ValueError("Mesh is outside the volume or triangle budget")
    t = (vertex_depth / 500).clip(0, 1)[:, None]
    colors = (1-t) * np.array([.22, .64, .62]) + t * np.array([.025, .105, .27])
    colors = np.vstack((colors, colors * .73))
    doc = {
        "asset": {"version": "2.0", "generator": "Universe Scales USGS bathymetry conversion"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "name": "USGS surveyed Lake Tahoe water column"}],
        "materials": [{"pbrMetallicRoughness": {"metallicFactor": 0, "roughnessFactor": .86}}],
        "bufferViews": [], "accessors": [],
    }
    buf = bytearray()
    doc["meshes"] = [{"primitives": [glb_primitive(doc, buf, pos, normals, colors, faces.ravel(), 0)]}]
    doc["buffers"] = [{"byteLength": len(buf)}]
    output.write_bytes(pack_glb(doc, buf))
    return {
        "source_area_km2": float(np.count_nonzero(depths) * CELL**2 / 1e6),
        "source_max_depth_m": float(depths.max()),
        "source_volume_m3": float(grid_volume),
        "mesh_volume_m3": float(volume),
        "reference_size": float(np.cbrt(volume)),
        "extent_m": np.ptp(pos, axis=0).tolist(),
        "triangles": len(faces),
        "discarded_fragment_top_triangles": discarded,
        "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
    }


def build_images(depths, directory):
    """Render the survey footprint north-up without painting over missing cells."""
    background, foreground = (12, 29, 44), (242, 249, 249)
    ramp = np.array([[126, 225, 202], [52, 156, 184], [47, 108, 176], [31, 57, 121]])
    fraction = np.arange(501) / 500
    palette = np.stack([np.interp(fraction, [0, .22, .58, 1], ramp[:, i]) for i in range(3)], axis=1).astype(np.uint8)
    lut = palette[np.rint(depths).clip(0, 500).astype(np.int32)]
    lut[depths == 0] = background
    lake = Image.fromarray(lut)
    height = 528
    lake = lake.resize((round(lake.width * height / lake.height), height), Image.Resampling.LANCZOS)
    image = Image.new("RGB", (816, 600), background)
    image.paste(lake, (435, 36))
    draw = ImageDraw.Draw(image)

    def label(y, text, size, color=foreground):
        draw.text((64, y), text, fill=color, font=ImageFont.load_default(size=size))

    label(111, "Lake Tahoe", 49)
    label(181, "Water depth", 26, (178, 211, 219))
    label(246, "USGS sonar survey, 1998", 22, (178, 211, 219))
    gradient = Image.fromarray(np.tile(palette[::2], (14, 1, 1)))
    image.paste(gradient, (64, 333))
    label(355, "0 m", 22)
    draw.text((315, 355), "500 m", fill=foreground, font=ImageFont.load_default(size=22), anchor="ra")
    scale_px = 5000 * height / (ROWS * CELL)
    draw.line((64, 443, 64 + scale_px, 443), fill=foreground, width=2)
    label(456, "5 km", 22)
    name = "volume_lake_tahoe_volume.jpg"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "thumbs").mkdir(exist_ok=True)
    image.save(directory / name, quality=92, optimize=True)
    image.thumbnail((300, 300), Image.Resampling.LANCZOS)
    image.save(directory / "thumbs" / name, quality=89, optimize=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("e00_gz", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--images", type=Path, help="also write the depth-map JPEG and thumbnail to this directory")
    args = parser.parse_args()
    depths = read_depths(args.e00_gz)
    print(json.dumps(build(depths, args.output), indent=2))
    if args.images:
        build_images(depths, args.images)
