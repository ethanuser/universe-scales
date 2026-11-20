#!/usr/bin/env python3
"""Render the mapped Danyang–Kunshan viaduct alignment on unexaggerated terrain."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import numpy as np
from PIL import Image, ImageDraw

from build_route_models import OSM_LICENSE, add_ruler, geographic_frame, geodesic_km, lines_from_geojson
from build_terrain3d_models import coordinates, digest, drape, get, polygon_mask
from build_terrain3d2_models import ROOT, surface
from geo_glb_common import GLB
from register_model import register

MODEL_ID = "osm-danyang-kunshan-alignment"
ITEM = "Danyang-Kunshan Grand Bridge"
REFERENCE_KM = 164.851
BASIS = "https://www.crec.cn/web/cyyfw/jcssjs88/ql/index.html"
OSM = "https://www.openstreetmap.org/relation/8663896"
DEM_CREDIT = ("produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and "
              "Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved")
MODEL_DIR = ROOT / "content/visualizations/models"
INPUT_DIR = MODEL_DIR / "sources" / MODEL_ID
WINDOW = (119.54, 31.18, 121.24, 32.11)
CENTER = (120.39, 31.645)
GRID = (73, 129)


def track_features(raw):
    """Join the two OSM tracks by shared node IDs, retaining every mapped vertex."""
    doc = ElementTree.fromstring(raw)
    relation = doc.find("relation")
    if relation.get("id") != "8663896" or relation.get("version") != "6":
        raise ValueError("Expected version 6 of the bridge relation")
    members = {m.get("ref") for m in relation.findall("member") if m.get("type") == "way"}
    points = {n.get("id"): [float(n.get("lon")), float(n.get("lat"))] for n in doc.findall("node")}
    ways, at_end = {}, defaultdict(list)
    for way in doc.findall("way"):
        key = way.get("id")
        if key not in members:
            continue
        tags = {t.get("k"): t.get("v") for t in way.findall("tag")}
        if tags.get("railway") != "rail" or tags.get("bridge") != "yes":
            raise ValueError(f"Unexpected railway bridge tags for OSM way {key}")
        way_nodes = [n.get("ref") for n in way.findall("nd")]
        ways[key] = way_nodes
        for node in (way_nodes[0], way_nodes[-1]):
            at_end[node].append(key)
    ends = sorted((node for node, keys in at_end.items() if len(keys) == 1), key=points.get)
    if len(members) != 69 or ways.keys() != members or len(ends) != 4 or max(map(len, at_end.values())) != 2:
        raise ValueError("Expected two complete, unbranched tracks from 69 OSM ways")

    features, used = [], set()
    for node in ends[:2]:
        chain, ordered_ways = [node], []
        while remaining := [key for key in at_end[node] if key not in used]:
            key, = remaining
            used.add(key)
            ordered_ways.append(key)
            seq = ways[key] if ways[key][0] == node else ways[key][::-1]
            chain.extend(seq[1:])
            node = chain[-1]
        line = [points[n] for n in chain]
        if abs(geodesic_km(line) - REFERENCE_KM) > 0.3:
            raise ValueError("Mapped track length disagrees with the published bridge length")
        features.append({"type": "Feature", "properties": {"osm_way_ids": ordered_ways},
                         "geometry": {"type": "LineString", "coordinates": line}})
    if used != members:
        raise ValueError("Not all bridge segments belong to the two tracks")
    return {"type": "FeatureCollection", "source": OSM, "license": OSM_LICENSE,
            "attribution": "© OpenStreetMap contributors", "features": features}


def prepare(cache, provenance):
    def acquired(record):
        raw = get(record["url"], cache / record["filename"])
        if digest(cache / record["filename"]) != record["sha256"]:
            raise ValueError(f"Unexpected checksum for {record['url']}")
        return raw

    routes = track_features(acquired(provenance["tracks"]))
    lake_data = json.loads(acquired(provenance["lakes"]))
    west, south, east, north = WINDOW
    lakes = []
    for item in lake_data["features"]:
        geom = item["geometry"]
        polygons = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for polygon in polygons:
            lo, hi = np.min(polygon[0], axis=0), np.max(polygon[0], axis=0)
            if lo[0] < east and hi[0] > west and lo[1] < north and hi[1] > south:
                lakes.append({"type": "Feature", "properties": {"name": item["properties"]["name"]},
                              "geometry": {"type": "Polygon", "coordinates": polygon}})

    tiles = {}
    for record in provenance["elevations"]:
        acquired(record)
        with Image.open(cache / record["filename"]) as img:
            lon, lat = img.tag_v2[33922][3:5]
            if img.size != (1200, 1200) or img.tag_v2[33550][:2] != (1 / 1200, 1 / 1200):
                raise ValueError("Expected Copernicus GLO-90 point grid")
            tiles[int(lat) - 1, int(lon)] = np.asarray(img)
    mosaic = np.block([[tiles[lat, lon] for lon in (119, 120, 121)] for lat in (32, 31)])
    lonlat = coordinates({"bounds": WINDOW, "shape": GRID})
    # COG pixel centres start on integer longitude and latitude. Adjacent tiles
    # supply the east/south samples removed from each original overlapping grid.
    x, y = (lonlat[..., 0] - 119) * 1200, (33 - lonlat[..., 1]) * 1200
    i, j = x.astype(int), y.astype(int)
    u, v = x - i, y - j
    heights = ((1 - u) * (1 - v) * mosaic[j, i] + u * (1 - v) * mosaic[j, i + 1]
               + (1 - u) * v * mosaic[j + 1, i] + u * v * mosaic[j + 1, i + 1])
    if not np.all(np.isfinite(heights)) or not np.all(np.abs(heights) < 1_000):
        raise ValueError("Invalid elevation value in bridge map")
    np.savez_compressed(INPUT_DIR / "terrain.npz", heights_m=heights.astype("<f4"))
    for filename, data in (("tracks.geojson", routes),
                           ("lakes.geojson", {"type": "FeatureCollection", "features": lakes})):
        (INPUT_DIR / filename).write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")


def bridge_texture(heights, lines, lakes):
    # Terrain and lakes provide geographic context, with track paint a map symbol.
    stops = [0, 10, 60, 180, 400]
    palette = [(155, 174, 145), (188, 193, 160), (157, 168, 126), (116, 139, 100), (94, 118, 89)]
    colors = np.stack([np.interp(heights, stops, channel) for channel in zip(*palette)], axis=-1)
    size = (1024, 660)
    image = Image.fromarray(np.uint8(colors)).resize(size, Image.Resampling.BILINEAR)
    image.paste((82, 134, 157), (0, 0), polygon_mask(lakes, WINDOW, size))
    draw = ImageDraw.Draw(image)
    west, south, east, north = WINDOW
    for line in lines:
        xy = [((lon - west) / (east - west) * (size[0] - 1), (north - lat) / (north - south) * (size[1] - 1))
              for lon, lat in line]
        draw.line(xy, fill=(255, 239, 213), width=10, joint="curve")
        draw.line(xy, fill=(166, 45, 27), width=6, joint="curve")
    return image


def build(path, provenance):
    for name, sha in provenance["files"].items():
        if digest(INPUT_DIR / name) != sha:
            raise ValueError(f"Pinned bridge model input changed: {name}")
    lines = lines_from_geojson(json.loads((INPUT_DIR / "tracks.geojson").read_text()))
    lakes = json.loads((INPUT_DIR / "lakes.geojson").read_text())["features"]
    with np.load(INPUT_DIR / "terrain.npz") as data:
        heights = data["heights_m"]
    lonlat = coordinates({"bounds": WINDOW, "shape": GRID})
    terrain = geographic_frame(lonlat, CENTER, heights / 1000)
    glb = GLB("Universe Scales: mapped Danyang–Kunshan alignment")
    surface(glb, "Copernicus elevations with mapped railway alignment", terrain, bridge_texture(heights, lines, lakes))
    ends = np.asarray([lines[0][0], lines[0][-1]])
    for point, label in zip(drape(ends, lonlat, terrain), ["Danyang", "Kunshan"]):
        glb.label_node(label, point, label, labelLayout="orbit", labelPriority=0,
                       labelOffset={"x": 0, "y": -12})
    add_ruler(glb, REFERENCE_KM, float(terrain[..., 1].min()), float(terrain[..., 2].max()) + 1.5, "164.851 km")
    glb.doc["asset"]["copyright"] = f"© OpenStreetMap contributors (ODbL 1.0). {DEM_CREDIT}"
    glb.write(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", type=Path, metavar="CACHE", help="Regenerate subsets from checksum-pinned sources.")
    parser.add_argument("--check", action="store_true", help="Compare a fresh build with the registered GLB.")
    args = parser.parse_args()
    provenance_path = INPUT_DIR / "provenance.json"
    provenance = json.loads(provenance_path.read_text())
    if args.prepare:
        prepare(args.prepare, provenance)
    with TemporaryDirectory() as tmp:
        output = Path(tmp) / f"{MODEL_ID}.glb"
        build(output, provenance)
        if args.check:
            if output.read_bytes() != (MODEL_DIR / output.name).read_bytes():
                raise SystemExit("Bridge GLB differs from a fresh build")
            print(f"{MODEL_ID}: reproducible GLB")
            return
        entry = {
            "id": MODEL_ID,
            "source": OSM,
            "link_label": "OpenStreetMap alignment",
            "basis_url": BASIS,
            "basis_label": "China Railway Engineering Group bridge inventory",
            "author": f"© OpenStreetMap contributors. Made with Natural Earth. Terrain {DEM_CREDIT}.",
            "license": "ODbL-1.0 route data, Copernicus DEM free and open licence, Natural Earth public domain",
            "license_url": "https://www.openstreetmap.org/copyright",
            "license_files": ["licenses/ODbL-1.0.txt", f"sources/{MODEL_ID}.md"],
            "additional_sources": [
                {"label": "OpenStreetMap data licence", "url": "https://www.openstreetmap.org/copyright"},
            ],
            "matches": {"length": [ITEM]},
            "representation": "geographic_route",
            "volume_semantics": "not_applicable",
            "presentation": {"reference_size": REFERENCE_KM, "pitch": 62, "layout_width_factor": 1.2},
            "note": "The red trace follows both mapped tracks of the viaduct over Copernicus terrain. "
                    "Each track measures about 164.74 km along the map. The separate ruler marks the builder's "
                    "164.851 km length. The trace is a map symbol for the alignment. Deck elevation, span "
                    "shapes and piers are outside the scope of this geographic model. © OpenStreetMap contributors.",
            "processing": {
                "script": "scripts/build_danyang_bridge.py",
                "provenance": str(provenance_path.relative_to(ROOT)),
                "units": "kilometres",
                "vertical_gain": 1,
            },
        }
        entry_path = Path(tmp) / "entry.json"
        entry_path.write_text(json.dumps(entry))
        register(entry_path, output, "length")


if __name__ == "__main__":
    main()
