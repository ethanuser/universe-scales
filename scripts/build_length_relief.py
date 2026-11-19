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
        datum=455.5, value=1642, yaw=-12, pitch=33, extent=10, layout_width=1.75, focus=12,
        stops=(-1650, -1250, -600, -50, 0, 20, 600),
        colors=((15, 34, 76), (28, 69, 118), (39, 129, 162), (101, 183, 197),
                (157, 207, 208), (110, 139, 87), (177, 165, 119)),
        note="NOAA's relief grid shows part of Baikal's central basin at true scale. The vertical "
             "line marks the published 1,642 m sounding. The gridded bottom near the sounding is "
             "about 1,640 m below the nominal lake surface. Color represents elevation and depth.",
    ),
    "etopo-mauna-kea-relief": dict(
        item="Mauna Kea", tile="N30W165",
        tile_sha="8265ec91d7db7644d227374afe91d23662203a4eb3fd580626b3f7d3d27dc85c",
        crop_sha="d0fbb019d823ad4c13c4bcef330ccab894479d091a39a3453c53412695559a32",
        bounds=(-155.85, 19.60, -154.60, 20.90), stride=2, center=(-155.225, 20.25),
        datum=0, value=10211, yaw=18, pitch=40, extent=12, layout_width=1.5, focus=12,
        stops=(-5800, -4500, -2000, -30, 0, 30, 1000, 2500, 4205),
        colors=((14, 37, 78), (24, 68, 109), (34, 104, 142), (108, 184, 197),
                (160, 204, 194), (94, 128, 79), (126, 129, 80), (158, 141, 108), (218, 204, 180)),
        note="NOAA's relief grid shows Mauna Kea, nearby terrain and the deep Pacific floor. Blue "
             "marks terrain below sea level. The crop spans about 9.92 km of elevation at true "
             "scale. Its lowest cell is part of the regional seafloor, while the listed USGS "
             "height uses an approximate ocean-floor base.",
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


def add_sounding(glb, config):
    x, z = horizontal(*SOUNDING, config["center"])
    depth = config["value"]
    vertices = np.array([[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
                         [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]], float) / 2
    indices = [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4,
               3, 7, 6, 3, 6, 2, 0, 4, 7, 0, 7, 3, 1, 2, 6, 1, 6, 5]
    material = glb.material("Sounding guide", color=(0.98, 0.78, 0.25, 1))
    glb.doc["extensionsUsed"] = ["KHR_materials_unlit"]
    glb.doc["materials"][material]["extensions"] = {"KHR_materials_unlit": {}}
    glb.mesh_node("Sounding from nominal lake level", [glb.primitive(vertices, indices, material)],
                  [x, -depth / 2, z])
    glb.doc["nodes"][-1].update(scale=[4, depth, 4],
                                extras={"screenLine": {"axis": "y", "length": depth}})


def build(model_id, config, crop, out):
    if sha256(crop) != config["crop_sha"]:
        raise ValueError(f"Unexpected ETOPO crop hash: {crop.name}")
    with np.load(crop) as source:
        lon, lat = np.meshgrid(source["longitude"], source["latitude"])
        height = source["elevation_m"].astype(float) - config["datum"]
    x, z = horizontal(lon, lat, config["center"])
    points = np.stack((x, height, z), axis=-1).reshape(-1, 3)
    triangles = grid_indices(*height.shape).reshape(-1, 3)
    colors = np.stack([np.interp(points[:, 1], config["stops"], channel)
                       for channel in np.asarray(config["colors"]).T], axis=1) / 255
    # The palette is specified in sRGB. glTF vertex colors are linear.
    colors = np.where(colors <= 0.04045, colors / 12.92, ((colors + 0.055) / 1.055) ** 2.4)
    glb = GLB("Universe Scales ETOPO 2022 Length relief")
    material = glb.material("Elevation colors")
    glb.mesh_node("ETOPO 2022 terrain", [glb.primitive(
        points, triangles.ravel(), material, normals=normals(points, triangles), colors=colors, rgba8=True)])
    if model_id == "etopo-baikal-central-basin":
        add_sounding(glb, config)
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
                        elevation_range_m=[float(height.min()), float(height.max())]),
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
