#!/usr/bin/env python3
"""Real terrain for Angel Falls, Victoria Falls and Mount Thor from CMPLab's Sketchfab DEM models.

    ./venv/bin/python scripts/build_sketchfab_terrain.py [--only angel-falls] [--register]

CMPLab (Sketchfab user secad, CC BY 4.0) published each place as a qgis2threejs export: the
ALOS AW3D30 surface model draped with satellite imagery, 100 units wide, heights in metres and a
vertical exaggeration that the upload does not state. Stage the originals outside the repo first:

    SSL_CERT_FILE=/etc/ssl/cert.pem python3 scripts/sketchfab_models.py stage \\
        --token-file ~/.config/universe-scales/sketchfab-token --output-dir /private/tmp/us-sketchfab-terrain \\
        --max-archive-mb 40 --max-glb-mb 120 --texture-size 16384 --uid <uid> ...

This builder recovers each model's true horizontal scale and position by fitting its heights to
Mapzen terrarium elevation tiles (recorded below, and re-checked on every build), so the result is
at true scale with no vertical exaggeration. It then crops a window around the feature, resamples
it to a light grid, crops the imagery to match and adds plain side walls.
"""
import argparse
import hashlib
import io
import json
import math
import struct
import subprocess
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.interpolate import LinearNDInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from geo_glb_common import GLB, grid_indices, grid_normals  # noqa: E402

STAGED = Path("/private/tmp/us-sketchfab-terrain")
TILES = Path("/private/tmp/us-sketchfab-terrain/tiles")
HANDOFF = ROOT / "handoff/sketchfab-terrain"
R = 6378137.0
AUTHOR = "CMPLab (secad) on Sketchfab"
DERIVED = ("CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) "
           "and satellite imagery from Esri's ArcGIS World Imagery.")

CONFIG = {
    "angel-falls": dict(
        uid="35335ce7bb8f40b1b8ec5bc2b83989f2", item="Angel Falls", title="Salto Ángel, Bolívar, Venezuela",
        archive_sha256="3f5a4c9dbad437ba8be42beeefbcf4641062843daa46691155a13399177fa7c2", fit=dict(m_per_unit=42.269, lat=5.96584, lon=-62.52943, zoom=13),
        feature=(5.9675, -62.5356), window=(2400, 2000), grid=180, reference=979.0, axis="y",
        presentation=dict(yaw=-90, pitch=16), replaces="measured-angel-falls",
        note=("Angel Falls (Kerepakupai Merú) on the wall of Auyán-tepui, Venezuela, as real terrain: a 2.4 by 2.0 km "
              "window of CMPLab's Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from "
              "the east. The white streak down the wall is the falls in the imagery. The listed 979 m is the total drop "
              "surveyed in 1949, an 807 m free plunge and the cascades below it. The model is at true scale with no "
              "vertical exaggeration, its scale recovered by matching its heights to public elevation tiles. A 30 m "
              "elevation grid softens the sheer wall, and the imagery, shot from above, smears on the steepest rock.")),
    "victoria-falls": dict(
        uid="e735131ffef44d3596077ccbba54d46c", item="Victoria Falls", title="Cataratas Victoria, río Zambeze, Zambia/Zimbabue",
        archive_sha256="659ea89a5e0a43c5a651e647288e551681421680f99c3bc7cc47a517d19648c3", fit=dict(m_per_unit=82.541, lat=-17.92379, lon=25.85515, zoom=13),
        feature=(-17.9244, 25.8567), window=(2900, 2200), grid=180, reference=1708.0, axis="x",
        presentation=dict(yaw=0, pitch=38), replaces="measured-victoria-falls",
        note=("Victoria Falls on the Zambezi, between Zambia and Zimbabwe, as real terrain: a 2.9 by 2.2 km window of "
              "CMPLab's Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from the south. "
              "The white band is the spray of the falls along the listed 1,708 m lip, with the river above and the "
              "zigzag gorges it has cut below. At true scale, with no vertical exaggeration, the roughly 100 m drop is "
              "small beside the width, as it is in reality. The scale was recovered by matching the model's heights to "
              "public elevation tiles; a 30 m elevation grid rounds off the gorge walls.")),
    "mount-thor": dict(
        uid="8c007fe69c0c4187bbccbbe0daacc5be", item="Mount Thor Cliff", title="Monte Thor, Isla de Baffin, Canada",
        archive_sha256="224ecf3b25e6baa97da48ec2eb417005ec04c1d37280953f77843fde7d64f77a", fit=dict(m_per_unit=85.96, lat=66.53447, lon=-65.31449, zoom=12),
        feature=(66.5413, -65.3328), window=(2800, 2600), grid=180, reference=1250.0, axis="y",
        presentation=dict(yaw=90, pitch=12),
        note=("Mount Thor in Auyuittuq National Park, Baffin Island, as real terrain: a 2.8 by 2.6 km window of CMPLab's "
              "Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from the west, the side of "
              "its famous face. The listed 1,250 m is the climbing expedition's approximate height for the west face. The model is at true scale "
              "with no vertical exaggeration, its scale recovered by matching its heights to public elevation tiles. A "
              "30 m elevation grid cannot hold the face's slight overhang, so it reads as a very steep slope, and the "
              "imagery, shot from above, smears down the wall.")),
}


def read_source(path):
    """Terrain vertices (x, y in model units, z in metres), their UVs and the imagery."""
    data = path.read_bytes()
    n = struct.unpack("<I", data[12:16])[0]
    doc = json.loads(data[20:20 + n])
    binary = data[20 + n + 8:]

    def accessor(index, comps):
        a = doc["accessors"][index]
        view = doc["bufferViews"][a["bufferView"]]
        offset = view.get("byteOffset", 0) + a.get("byteOffset", 0)
        size = 4 * comps
        stride = view.get("byteStride", size)
        raw = np.frombuffer(binary, np.uint8, count=stride * (a["count"] - 1) + size, offset=offset)
        return np.lib.stride_tricks.as_strided(raw, (a["count"], size), (stride, 1)).copy().view("<f4").reshape(-1, comps)

    positions, uvs = [], []
    for node in doc["nodes"]:
        for primitive in doc["meshes"][node["mesh"]]["primitives"] if "mesh" in node else []:
            if primitive.get("material") == 0:   # the draped surface; 1 is the qgis2threejs frame
                positions.append(accessor(primitive["attributes"]["POSITION"], 3))
                uvs.append(accessor(primitive["attributes"]["TEXCOORD_0"], 2))
    texture = doc["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]
    view = doc["bufferViews"][doc["images"][doc["textures"][texture]["source"]]["bufferView"]]
    image = Image.open(io.BytesIO(binary[view.get("byteOffset", 0):view.get("byteOffset", 0) + view["byteLength"]]))
    return np.concatenate(positions).astype(float), np.concatenate(uvs).astype(float), image.convert("RGB")


def dem_sampler(west, south, east, north, zoom):
    """Bilinear samples of Mapzen terrarium tiles (public; cached outside the repo)."""
    TILES.mkdir(parents=True, exist_ok=True)

    def tile(lon, lat):
        return (lon + 180) / 360 * 2 ** zoom, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** zoom
    (x0, y0), (x1, y1) = tile(west, north), tile(east, south)
    rows = []
    for ty in range(int(y0), int(y1) + 1):
        row = []
        for tx in range(int(x0), int(x1) + 1):
            path = TILES / f"{zoom}-{tx}-{ty}.png"
            if not path.exists():
                url = f"https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{zoom}/{tx}/{ty}.png"
                path.write_bytes(urllib.request.urlopen(url, timeout=60).read())
            rgb = np.asarray(Image.open(path).convert("RGB")).astype(float)
            row.append(rgb[..., 0] * 256 + rgb[..., 1] + rgb[..., 2] / 256 - 32768)
        rows.append(np.concatenate(row, axis=1))
    mosaic = np.concatenate(rows, axis=0)

    def sample(lon, lat):
        px = (lon + 180) / 360 * 2 ** zoom * 256 - int(x0) * 256 - .5
        py = (1 - np.arcsinh(np.tan(np.radians(lat))) / np.pi) / 2 * 2 ** zoom * 256 - int(y0) * 256 - .5
        ix = np.clip(np.floor(px).astype(int), 0, mosaic.shape[1] - 2)
        iy = np.clip(np.floor(py).astype(int), 0, mosaic.shape[0] - 2)
        fx, fy = np.clip(px - ix, 0, 1), np.clip(py - iy, 0, 1)
        return (mosaic[iy, ix] * (1 - fx) * (1 - fy) + mosaic[iy, ix + 1] * fx * (1 - fy)
                + mosaic[iy + 1, ix] * (1 - fx) * fy + mosaic[iy + 1, ix + 1] * fx * fy)
    return sample


def check_fit(points, fit):
    """Correlation between the model's heights and Mapzen at the recorded scale and position."""
    sample_points = points[np.random.default_rng(1).choice(len(points), 4000, replace=False)]
    s, lat0, lon0 = fit["m_per_unit"], fit["lat"], fit["lon"]
    lat = lat0 + np.degrees(sample_points[:, 1] * s / R)
    lon = lon0 + np.degrees(sample_points[:, 0] * s / (R * math.cos(math.radians(lat0))))
    pad = 0.6 * 100 * s
    dlat, dlon = math.degrees(pad / R), math.degrees(pad / (R * math.cos(math.radians(lat0))))
    dem = dem_sampler(lon0 - dlon, lat0 - dlat, lon0 + dlon, lat0 + dlat, fit["zoom"])(lon, lat)
    h = sample_points[:, 2]
    return float(np.mean((h - h.mean()) * (dem - dem.mean())) / (h.std() * dem.std())), float(np.median(np.abs(dem - h)))


def build(name, out_dir):
    c = CONFIG[name]
    source = STAGED / f"{c['uid']}.glb"
    staged = json.loads((STAGED / f"{c['uid']}.json").read_text())
    if c["archive_sha256"] and staged["source_sha256"] != c["archive_sha256"]:
        raise ValueError(f"{name}: the Sketchfab archive changed; re-fit before rebuilding")
    points, uvs, image = read_source(source)
    correlation, median_dh = check_fit(points, c["fit"])
    if correlation < 0.97:
        raise ValueError(f"{name}: terrain no longer matches the recorded fit (r = {correlation:.3f})")
    s, lat0, lon0 = c["fit"]["m_per_unit"], c["fit"]["lat"], c["fit"]["lon"]
    east, north = points[:, 0] * s, points[:, 1] * s
    fe = math.radians(c["feature"][1] - lon0) * R * math.cos(math.radians(lat0))
    fn = math.radians(c["feature"][0] - lat0) * R
    width, depth = c["window"]
    near = (abs(east - fe) < width * .6) & (abs(north - fn) < depth * .6)
    interpolate = LinearNDInterpolator(np.c_[east[near], north[near]], np.c_[points[near, 2], uvs[near]])
    cols = c["grid"]
    rows = max(2, round(cols * depth / width))
    ge, gn = np.meshgrid(np.linspace(fe - width / 2, fe + width / 2, cols), np.linspace(fn + depth / 2, fn - depth / 2, rows))
    values = interpolate(ge, gn)
    if np.isnan(values).any():
        raise ValueError(f"{name}: the window reaches past the source tile")
    heights, grid_uv = values[..., 0], values[..., 1:]
    # Crop the imagery to the window and keep it at most 2048 px on its long side.
    w, h = image.size
    u0, u1 = grid_uv[..., 0].min(), grid_uv[..., 0].max()
    v0, v1 = grid_uv[..., 1].min(), grid_uv[..., 1].max()
    box = (math.floor(u0 * w), math.floor(v0 * h), math.ceil(u1 * w), math.ceil(v1 * h))
    crop = image.crop(box)
    scale = min(1, 2048 / max(crop.size))
    crop = crop.resize((max(1, round(crop.width * scale)), max(1, round(crop.height * scale))), Image.LANCZOS)
    local_uv = np.stack(((grid_uv[..., 0] * w - box[0]) / (box[2] - box[0]),
                         (grid_uv[..., 1] * h - box[1]) / (box[3] - box[1])), axis=-1)
    stream = io.BytesIO()
    crop.save(stream, format="JPEG", quality=88, optimize=True)
    relief = heights.max() - heights.min()
    base = heights.min() - max(40.0, 0.06 * relief)
    # glTF axes: +X east, +Y up (metres above the base), +Z south, centred on the feature.
    x = ge - fe
    z = -(gn - fn)
    y = heights - base
    glb = GLB("Universe Scales: CMPLab Sketchfab terrain at true scale")
    surface = glb.material("Satellite imagery on ALOS AW3D30 surface", texture=glb.texture(stream.getvalue(), "image/jpeg"),
                           rough=0.95, double_sided=False)
    positions = np.stack((x, y, z), axis=-1).reshape(-1, 3)
    normals = grid_normals(y, width / (cols - 1), depth / (rows - 1))
    glb.mesh_node("Terrain", [glb.primitive(positions, grid_indices(rows, cols), surface, normals=normals,
                                            uvs=local_uv.reshape(-1, 2))])
    # Plain side walls down to a flat base, coloured like the imagery's darker ground.
    rgb = np.asarray(crop).reshape(-1, 3).mean(axis=0) / 255 * 0.55
    wall = glb.material("Cut edge (not terrain)", color=(*rgb, 1), rough=1.0)
    edges = [(slice(0, 1), slice(None), (0, 0, -1)), (slice(-1, None), slice(None), (0, 0, 1)),
             (slice(None), slice(0, 1), (-1, 0, 0)), (slice(None), slice(-1, None), (1, 0, 0))]
    wall_prims = []
    for rs, cs, normal in edges:
        top = np.stack((x[rs, cs], y[rs, cs], z[rs, cs]), axis=-1).reshape(-1, 3)
        bottom = top.copy()
        bottom[:, 1] = 0
        count = len(top)
        verts = np.concatenate((top, bottom))
        idx = []
        for i in range(count - 1):
            idx += [i, i + 1, count + i, i + 1, count + i + 1, count + i]
        wall_prims.append(glb.primitive(verts, np.array(idx), wall, normals=np.tile(normal, (len(verts), 1))))
    corners = np.array([[x[0, 0], 0, z[0, 0]], [x[0, -1], 0, z[0, -1]], [x[-1, -1], 0, z[-1, -1]], [x[-1, 0], 0, z[-1, 0]]])
    wall_prims.append(glb.primitive(corners, np.array([0, 2, 1, 0, 3, 2]), wall, normals=np.tile((0, -1, 0), (4, 1))))
    glb.mesh_node("Cut edges and base", wall_prims)
    out = out_dir / f"sketchfab-terrain-{name}.glb"
    glb.write(out)
    stats = dict(correlation=round(correlation, 4), median_abs_height_difference_m=round(median_dh, 1),
                 relief_m=round(float(relief), 1), base_m=round(float(base), 1), triangles=glb.triangles,
                 bytes=out.stat().st_size, texture_px=list(crop.size))
    print(name, json.dumps(stats))
    return out, stats, staged


def entry(name, stats, staged):
    c = CONFIG[name]
    width, depth = c["window"]
    presentation = {"reference_size": c["reference"], "measure_axis": c["axis"], **c["presentation"]}
    if c["axis"] == "x":
        presentation["layout_width_factor"] = round(width / c["reference"], 3)
    else:
        presentation["layout_width_factor"] = round(max(width, depth) / c["reference"] * 0.9, 3)
    presentation["focus_scale_factor"] = presentation["layout_width_factor"]
    extra = {"replaces": c["replaces"]} if c.get("replaces") else {}
    return {**extra,
        "id": f"sketchfab-terrain-{name}", "title": c["title"], "author": AUTHOR, "sketchfab_author": "secad",
        "sketchfab_uid": c["uid"], "source": f"https://sketchfab.com/3d-models/{c['uid']}",
        "license": "CC-BY-4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "matches": {"length": [c["item"]]}, "representation": "dem_terrain", "geometry": "mesh",
        "volume_semantics": "not_applicable", "presentation": presentation,
        "note": c["note"] + " " + DERIVED,
        "license_files": ["licenses/CC-BY-4.0.txt", f"sources/sketchfab-terrain-{name}.md"],
        "processing": {"builder": "scripts/build_sketchfab_terrain.py", "source_archive_sha256": staged["source_sha256"],
                       "fit_against": "Mapzen terrarium tiles (AWS Terrain Tiles)", **c["fit"], "window_m": c["window"],
                       "vertical_exaggeration": 1, **stats},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--out", type=Path, default=Path("/private/tmp/us-sketchfab-terrain/built"))
    parser.add_argument("--register", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.only or CONFIG:
        out, stats, staged = build(name, args.out)
        if args.register:
            HANDOFF.mkdir(parents=True, exist_ok=True)
            path = HANDOFF / f"{name}.entry.json"
            data = entry(name, stats, staged)
            path.write_text(json.dumps(data, indent=2) + "\n")
            fit = data["processing"]
            (ROOT / "content/visualizations/models/sources" / f"sketchfab-terrain-{name}.md").write_text(
                f"# {CONFIG[name]['item']} (sketchfab-terrain-{name})\n\n{data['note']}\n\n## Source\n\n"
                f"- \"{CONFIG[name]['title']}\" by CMPLab (secad), {data['source']}, CC BY 4.0. Modified: cropped to a "
                f"{fit['window_m'][0]:,} by {fit['window_m'][1]:,} m window, resampled, rescaled to true size and given side walls.\n"
                f"- {DERIVED}\n\n## Scale\n\n"
                f"The upload does not state its scale or vertical exaggeration. Fitting its heights to Mapzen terrarium "
                f"tiles gives {fit['m_per_unit']} m per model unit (correlation {fit['correlation']}, median height "
                f"difference {fit['median_abs_height_difference_m']} m), centred at {fit['lat']}, {fit['lon']}. The "
                f"model is rebuilt in metres with heights unexaggerated.\n\nBuilt by `scripts/build_sketchfab_terrain.py`.\n")
            subprocess.run([sys.executable, str(ROOT / "scripts/register_model.py"), str(path), str(out)], check=True)


if __name__ == "__main__":
    main()
