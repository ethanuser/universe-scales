#!/usr/bin/env python3
"""Land-only outlines for Manhattan and Rhode Island, whose listed values are Census land areas.

    python3 scripts/prepare_land_outlines.py --work /private/tmp/us-land-outlines   (needs shapely, pyshp)

The Census 1:500,000 cartographic county outlines include rivers, bays and coastal water (Manhattan's
encloses 82 km2 against 58.7 km2 of land), which is why earlier versions were rejected. This script
subtracts the Census TIGER/Line AREAWATER polygons of each county, drops pieces and holes under 0.05 km2 and
simplifies slightly. The outlines are then uniformly calibrated to the listed area at runtime.
Writes content/visualizations/area-sources/{manhattan,rhode-island}.geojson and adds or replaces their
entries in handoff/area-gis/entries.json and area-sources/manifest.json.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

import numpy as np
import shapefile
import shapely
from shapely.geometry import mapping, shape
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
R = 6378137.0
COUNTIES_URL = "https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_500k.zip"
COUNTIES_SHA256 = "da4051717caec55c75e3748c3608c2a3dbde8d1ff401bbaf4f952e3c3fb63ef1"
WATER_URL = "https://www2.census.gov/geo/tiger/TIGER2024/AREAWATER/tl_2024_{fips}_areawater.zip"
CENSUS = {"author": "U.S. Census Bureau (cartographic boundary counties and TIGER/Line area water)",
          "license": "Public domain (U.S. Government work)",
          "license_url": "https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2022/TGRSHP2022_TechDoc_Ch1.pdf"}
RECORDS = [
    dict(id="manhattan", name="Manhattan", state="36", counties=["061"], listed=59.1e6, tolerance=0.0001,
         central_longitude=-73.97),
    dict(id="rhode-island", name="Rhode Island", state="44", counties=["001", "003", "005", "007", "009"],
         listed=2678e6, tolerance=0.001, central_longitude=-71.5),
]


def fetch(url, path):
    if not path.exists():
        request = urllib.request.Request(url, headers={"User-Agent": "universe-scales-area-gis/1.0"})
        data = urllib.request.urlopen(request, timeout=120).read()
        if not data.startswith(b"PK"):
            return None  # the Census server sometimes refuses a request with an HTML page
        path.write_bytes(data)
    return path


def equal_area_m2(geometry):
    """Spherical cylindrical equal-area area (R = 6378137 m), as for the other outlines."""
    return shapely.transform(geometry, lambda c: np.c_[R * np.radians(c[:, 0]), R * np.sin(np.radians(c[:, 1]))]).area


def build(record, counties_zip, work):
    reader = shapefile.Reader(str(counties_zip))
    fields = [f[0] for f in reader.fields[1:]]
    rows = [(dict(zip(fields, sr.record)), shape(sr.shape.__geo_interface__)) for sr in reader.iterShapeRecords()]
    rows = [(p, g) for p, g in rows if p["STATEFP"] == record["state"] and p["COUNTYFP"] in record["counties"]]
    county = unary_union([g for _, g in rows])
    water, missing = [], []
    for code in record["counties"]:
        fips = record["state"] + code
        path = fetch(WATER_URL.format(fips=fips), work / f"tl_2024_{fips}_areawater.zip")
        if path is None:
            missing.append(fips)
            continue
        water += [shape(s.__geo_interface__).buffer(0) for s in shapefile.Reader(str(path)).shapes()]
    land = shapely.make_valid(county.difference(unary_union(water)))
    # Keep fragments and water holes larger than 0.05 km2; smaller ponds and slivers only add vertices.
    parts = [shapely.Polygon(p.exterior, [h for h in p.interiors if equal_area_m2(shapely.Polygon(h)) > 5e4])
             for p in getattr(land, "geoms", [land]) if p.geom_type == "Polygon" and equal_area_m2(p) > 5e4]
    land = unary_union(parts).simplify(record["tolerance"], preserve_topology=True)
    aland = sum(p["ALAND"] for p, _ in rows)
    return land, aland, sum(p["AWATER"] for p, _ in rows if p["COUNTYFP"] in [m[2:] for m in missing]), missing


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--work", type=Path, default=Path("/private/tmp/us-land-outlines"))
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    counties = fetch(COUNTIES_URL, args.work / "cb_2024_us_county_500k.zip")
    if hashlib.sha256(counties.read_bytes()).hexdigest() != COUNTIES_SHA256:
        raise ValueError("Census county snapshot changed")
    entries_path = ROOT / "handoff/area-gis/entries.json"
    manifest_path = ROOT / "content/visualizations/area-sources/manifest.json"
    entries, manifest = json.loads(entries_path.read_text()), json.loads(manifest_path.read_text())
    for record in RECORDS:
        land, aland, unsubtracted_water, missing = build(record, counties, args.work)
        area = equal_area_m2(land)
        if abs(area / record["listed"] - 1) > 0.03:
            raise ValueError(f"{record['name']}: outline encloses {area / 1e6:.1f} km2, too far from the listed value")
        target = ROOT / "content/visualizations/area-sources" / f"{record['id']}.geojson"
        payload = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"name": record["name"]},
                                                              "geometry": mapping(land)}]}
        target.write_text(json.dumps(payload, separators=(",", ":")) + "\n")
        note = (f"Census county outline{'s' if len(record['counties']) > 1 else ''} with the TIGER/Line area-water "
                f"polygons removed, so rivers, bays and lakes are cut out: the land enclosed is "
                f"{area / 1e6:,.1f} square kilometers against the Census land area of {aland / 1e6:,.1f}, and it is "
                f"uniformly calibrated to the listed area.")
        if missing:
            note += (f" The Census server refused the water file for county {', '.join(missing)}, so its "
                     f"{unsubtracted_water / 1e6:.0f} km2 of inland water (mostly reservoirs) remains inside the outline.")
        if record["id"] == "manhattan":
            note += " New York County also includes Roosevelt, Randalls and Wards islands, Governors Island and Marble Hill."
        entry = {"id": record["id"], "name": record["name"], "geojson": str(target.relative_to(ROOT)),
                 "central_longitude": record["central_longitude"], "source": COUNTIES_URL, **CENSUS, "note": note}
        item = {"listed_area_m2": record["listed"], "quantity_definition": "Land area",
                "source_sha256": COUNTIES_SHA256, "source_feature": f"STATEFP {record['state']} COUNTYFP {', '.join(record['counties'])}",
                "source_feature_count": len(record["counties"]), "clip_source": "Census TIGER/Line 2024 AREAWATER (subtracted)",
                "water_files_missing": missing, "simplification_tolerance_degrees": record["tolerance"],
                "output_vertices": int(shapely.get_num_coordinates(land)), "output_bytes": target.stat().st_size,
                "output_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                "calibration": "uniform scale to listed quantity; preserve source aspect ratio", **entry}
        entries = [e for e in entries if e["id"] != record["id"]] + [entry]
        manifest["items"] = [i for i in manifest["items"] if i["id"] != record["id"]] + [item]
        print(f"{record['name']}: {area / 1e6:.2f} km2 enclosed, Census land {aland / 1e6:.2f} km2, "
              f"{item['output_vertices']} vertices, {item['output_bytes']:,} bytes")
    manifest["total_geometry_bytes"] = sum(i["output_bytes"] for i in manifest["items"])
    entries_path.write_text(json.dumps(entries, indent=2) + "\n")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
