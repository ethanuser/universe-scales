#!/usr/bin/env python3
"""Convert pinned ETOPO 2022 samples to unexaggerated Length terrain.

Build from the checked-in crops by default. Pass --tiles DIR to reproduce the
crops from the NOAA GeoTIFFs in DIR. Pass --register to install the models or
--check to compare regenerated assets and registry entries without writing.
"""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image

from build_retry3d_models import BASE, MODELS, PRODUCT, RIGHTS, ROOT, normals
from fetch_model_assets import inspect_glb
from geo_glb_common import GLB, grid_indices
from register_model import REGISTRY, register


SOURCES = MODELS / "sources"
SOUNDING = (108 + 5 / 60 + 11 / 3600, 53 + 14 / 60 + 59 / 3600)
CONFIG = {
    "etopo-baikal-central-basin": dict(
        item="Lake Baikal Depth", tile="N60E105",
        tile_sha="fb76fee09f9b921c1423eb7f74a50824890fd09ed923f35c9b2938bb2fc6a87f",
        crop_sha="ab3c3526bd1b3d31aed08738336ac228a3af0d2f117af0d706ef039f27df7ed7",
        bounds=(107.75, 53.165, 108.13, 53.325), stride=1, center=(107.94, 53.245),
        datum=455.5, value=1642, yaw=-14, pitch=14, cut="sounding", block_depth=None, extent=10, layout_width=1.75, focus=12,
        stops=(-1650, -1250, -600, -50, 0, 20, 600),
        colors=((15, 34, 76), (28, 69, 118), (39, 129, 162), (101, 183, 197),
                (157, 207, 208), (110, 139, 87), (177, 165, 119)),
        note="NOAA's relief grid shows part of Baikal's central basin at true scale, cut open "
             "along the latitude of the deepest sounding so the front face is the basin's depth "
             "profile. The translucent sheet is the lake surface and the vertical line marks the "
             "published 1,642 m sounding. Color represents elevation and depth.",
    ),
    "etopo-mauna-kea-relief": dict(
        item="Mauna Kea", tile="N30W165",
        tile_sha="8265ec91d7db7644d227374afe91d23662203a4eb3fd580626b3f7d3d27dc85c",
        crop_sha="d0fbb019d823ad4c13c4bcef330ccab894479d091a39a3453c53412695559a32",
        bounds=(-155.85, 19.60, -154.60, 20.90), stride=2, center=(-155.225, 20.25),
        datum=0, value=10211, yaw=14, pitch=10, cut="summit", block_depth=40000, extent=12, layout_width=1.5, focus=12,
        stops=(-5800, -4500, -2000, -30, 0, 30, 1000, 2500, 4205),
        colors=((14, 37, 78), (24, 68, 109), (34, 104, 142), (108, 184, 197),
                (160, 204, 194), (94, 128, 79), (126, 129, 80), (158, 141, 108), (218, 204, 180)),
        note="NOAA's relief grid shows Mauna Kea and the deep Pacific floor at true scale, cut "
             "open through the summit so the front face is the volcano's profile. The translucent "
             "sheet is sea level. The vertical line runs 10,211 m down from the sampled summit, "
             "the USGS height above an approximate deep ocean floor, and the block's base is drawn "
             "at its foot.",
    ),
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def filename(config):
    return f"ETOPO_2022_v1_15s_{config['tile']}_surface.tif"


def extract(config, tile, out):
    if sha256(tile) != config["tile_sha"]:
        raise ValueError(f"Unexpected ETOPO tile hash: {tile}")
    with Image.open(tile) as image:
        dx, dy = image.tag_v2[33550][:2]
        west, north = image.tag_v2[33922][3:5]
        grid = np.asarray(image)
    longitude = west + (np.arange(grid.shape[1]) + 0.5) * dx
    latitude = north - (np.arange(grid.shape[0]) + 0.5) * dy
    w, s, e, n = config["bounds"]
    rows = np.flatnonzero((latitude >= s) & (latitude <= n))
    cols = np.flatnonzero((longitude >= w) & (longitude <= e))
    crop = grid[np.ix_(rows, cols)]
    # Keep the actual grid high and low cells when decimating the larger crop.
    extrema = np.unravel_index([crop.argmin(), crop.argmax()], crop.shape)
    rows = np.union1d(rows[::config["stride"]], rows[extrema[0]])
    cols = np.union1d(cols[::config["stride"]], cols[extrema[1]])
    np.savez_compressed(out, longitude=longitude[cols].astype("<f8"),
                        latitude=latitude[rows].astype("<f8"),
                        elevation_m=grid[np.ix_(rows, cols)].astype("<f4"))
    if sha256(out) != config["crop_sha"]:
        raise ValueError(f"Unexpected ETOPO extraction hash: {out.name}")


def horizontal(lon, lat, center):
    lon0, lat0 = center
    radius = 6378137
    return (np.radians(lon - lon0) * radius * np.cos(np.radians(lat0)),
            np.radians(lat0 - lat) * radius)


def add_guide(glb, name, x, z, top, length):
    """A screen-space vertical line from `top` down `length` metres at (x, z)."""
    depth = length
    vertices = np.array([[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
                         [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]], float) / 2
    indices = [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4,
               3, 7, 6, 3, 6, 2, 0, 4, 7, 0, 7, 3, 1, 2, 6, 1, 6, 5]
    material = glb.material("Sounding guide", color=(0.98, 0.78, 0.25, 1))
    glb.doc["extensionsUsed"] = ["KHR_materials_unlit"]
    glb.doc["materials"][material]["extensions"] = {"KHR_materials_unlit": {}}
    glb.mesh_node(name, [glb.primitive(vertices, indices, material)], [x, top - depth / 2, z])
    glb.doc["nodes"][-1].update(scale=[4, depth, 4],
                                extras={"screenLine": {"axis": "y", "length": depth}})


def retained_rows(config, lat, z, height):
    """Rows kept north of the cut latitude (summit row or deepest-sounding row), and the
    summit column. A shallow block keeps the cut face, not the top, in front of the eye."""
    peak_col = None
    if config["cut"] == "summit":
        cut_row, peak_col = np.unravel_index(height.argmax(), height.shape)
    else:
        cut_row = int(np.abs(lat[:, 0] - SOUNDING[1]).argmin())
    keep = lat[:, 0] >= lat[cut_row, 0]
    if config["block_depth"]:
        keep &= z[:, 0] >= z[cut_row, 0] - config["block_depth"]
    return keep, peak_col


def srgb_to_linear(colors):
    return np.where(colors <= 0.04045, colors / 12.92, ((colors + 0.055) / 1.055) ** 2.4)


def palette(heights, config):
    # The palette is specified in sRGB. glTF vertex colors are linear.
    colors = np.stack([np.interp(heights, config["stops"], channel)
                       for channel in np.asarray(config["colors"]).T], axis=1) / 255
    return srgb_to_linear(colors)


def build(model_id, config, crop, out):
    if sha256(crop) != config["crop_sha"]:
        raise ValueError(f"Unexpected ETOPO crop hash: {crop.name}")
    with np.load(crop) as source:
        lon, lat = np.meshgrid(source["longitude"], source["latitude"])
        height = source["elevation_m"].astype(float) - config["datum"]
    x, z = horizontal(lon, lat, config["center"])
    # Cut the block open along one latitude row: through the summit (Mauna Kea) or the deepest
    # sounding (Baikal). The rows north of the cut stay, so the cut is the south (+z) face,
    # which faces the camera and shows the true-scale profile.
    keep, peak_col = retained_rows(config, lat, z, height)
    x, z, height = x[keep], z[keep], height[keep]
    if config["cut"] == "summit":
        summit = float(height.max())
        guide_top, base = summit, summit - config["value"]
        guide_x = float(x[-1, peak_col])
    else:
        guide_x, _ = horizontal(*SOUNDING, config["center"])
        guide_top, base = 0.0, -float(config["value"])
    base = min(base, float(height.min())) - 0.0
    front = float(z.max())
    guide_z = front + 0.004 * float(x.max() - x.min())

    glb = GLB("Universe Scales ETOPO 2022 Length relief")
    material = glb.material("Elevation colors")
    points = np.stack((x, height, z), axis=-1).reshape(-1, 3)
    triangles = grid_indices(*height.shape).reshape(-1, 3)
    colors = palette(points[:, 1], config)
    primitives = [glb.primitive(points, triangles.ravel(), material,
                                normals=normals(points, triangles), colors=colors, rgba8=True)]
    # Cut faces are earth-coloured whatever the depth, so the boundary with the water column
    # traces the profile: lighter under the surface, darker toward the base.
    rock_top = srgb_to_linear(np.array([[150, 128, 104]]) / 255)
    rock = srgb_to_linear(np.array([[62, 54, 48]]) / 255)
    water = glb.material("Water", color=(0.30, 0.60, 0.86, 0.36), rough=0.35, blend=True)
    water_parts = []
    edges = {"north": (0, slice(None)), "south": (-1, slice(None)),
             "west": (slice(None), 0), "east": (slice(None), -1)}
    outward = {"north": (0, 0, -1), "south": (0, 0, 1), "west": (-1, 0, 0), "east": (1, 0, 0)}
    for side, index in edges.items():
        ex, ey, ez = x[index], height[index], z[index]
        n = len(ex)
        quads = np.arange(n - 1)
        strip = np.stack((quads, quads + n, quads + 1, quads + 1, quads + n, quads + n + 1), axis=1).ravel()
        # Rock wall from the terrain edge down to the base, darkening with depth.
        wall = np.concatenate((np.stack((ex, ey, ez), 1), np.stack((ex, np.full(n, base), ez), 1)))
        wall_colors = np.concatenate((np.repeat(rock_top, n, axis=0), np.repeat(rock, n, axis=0)))
        primitives.append(glb.primitive(wall, strip, material, normals=np.tile(outward[side], (2 * n, 1)),
                                        colors=wall_colors, rgba8=True))
        # Water column between the submerged edge and the surface.
        if (ey < 0).any():
            column = np.concatenate((np.stack((ex, np.zeros(n), ez), 1),
                                     np.stack((ex, np.minimum(ey, 0), ez), 1)))
            water_parts.append((column, strip, np.tile(outward[side], (2 * n, 1))))
    if (height < 0).any():
        x0, x1, z0, z1 = float(x.min()), float(x.max()), float(z.min()), float(z.max())
        sheet = np.array([[x0, 0, z0], [x1, 0, z0], [x1, 0, z1], [x0, 0, z1]])
        water_parts.append((sheet, np.array([0, 2, 1, 0, 3, 2]), np.tile((0, 1, 0), (4, 1))))
    glb.mesh_node("ETOPO 2022 terrain block", primitives)
    if water_parts:
        glb.mesh_node("Sea or lake level", [glb.primitive(p, i, water, normals=nrm) for p, i, nrm in water_parts])
    add_guide(glb, "USGS height from the ocean floor" if config["cut"] == "summit"
              else "Sounding from nominal lake level", guide_x, guide_z, guide_top, config["value"])
    glb.write(out)

    stats = inspect_glb(out.read_bytes())
    if stats["bytes"] > 1_500_000 or stats["triangle_count"] > 60_000:
        raise ValueError(f"{model_id}: model budget exceeded")
    return dict(
        id=model_id, src=str((MODELS / out.name).relative_to(ROOT)), matches={"length": [config["item"]]},
        source=PRODUCT, download_url=BASE + filename(config), source_sha256=config["tile_sha"],
        author="NOAA National Centers for Environmental Information and ETOPO 2022 contributors",
        license="CC0-1.0", license_url=RIGHTS, license_files=["licenses/CC0-1.0.txt"],
        reference=str((SOURCES / f"{model_id}.md").relative_to(ROOT)),
        geometry="mesh", representation="data-derived", volume_semantics="not_a_volume_measurement",
        closed_volume_checked=False, note=config["note"],
        presentation=dict(reference_size=config["value"], measure_axis="y", yaw=config["yaw"],
                          pitch=config["pitch"], layout_width_factor=config["layout_width"],
                          display_extent_factor=config["extent"], focus_scale_factor=config["focus"]),
        processing=dict(builder="scripts/build_length_relief.py", pinned_input=str(crop.relative_to(ROOT)),
                        pinned_input_sha256=config["crop_sha"], vertical_exaggeration=1,
                        bounds_requested=config["bounds"], source_stride=config["stride"],
                        center_lonlat=config["center"], vertical_datum_offset_m=config["datum"],
                        elevation_range_m=[float(height.min()), float(height.max())],
                        cut=f"open along the {config['cut']} latitude; rows north of it kept",
                        block_base_m=round(base, 2)),
        **stats,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tiles", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--register", action="store_true")
    args = parser.parse_args()
    models = {entry["id"]: entry for entry in json.loads(REGISTRY.read_text())["models"]}
    with TemporaryDirectory() as temporary:
        work = Path(temporary)
        for model_id, config in CONFIG.items():
            crop = SOURCES / f"{model_id}.npz"
            if args.tiles:
                extracted = work / crop.name
                extract(config, args.tiles / filename(config), extracted)
                if args.check:
                    if extracted.read_bytes() != crop.read_bytes():
                        raise SystemExit(f"{crop.name} differs from the pinned tile")
                else:
                    crop.write_bytes(extracted.read_bytes())
            path = (work if args.check or args.register else MODELS) / f"{model_id}.glb"
            entry = build(model_id, config, crop, path)
            # Normalize tuples to the representation written in the registry.
            encoded = json.dumps(entry, indent=2)
            if args.check:
                if path.read_bytes() != (MODELS / path.name).read_bytes() or json.loads(encoded) != models.get(model_id):
                    raise SystemExit(f"{model_id} asset or registry entry is stale")
                print(f"Verified {model_id}: {entry['bytes']:,} bytes, {entry['triangle_count']:,} triangles")
            elif args.register:
                entry_path = work / f"{model_id}.json"
                entry_path.write_text(encoded + "\n")
                register(entry_path, path, "length")


if __name__ == "__main__":
    main()
