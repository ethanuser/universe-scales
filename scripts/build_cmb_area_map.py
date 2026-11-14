#!/usr/bin/env python3
"""Unfold the WMAP microwave sky into an equal-area map for "Observable universe boundary area".

    ./venv/bin/python scripts/build_cmb_area_map.py [--fits wmap_ilc_9yr_v5.fits] [--check]

The listed area is the surface of the observable universe's boundary sphere. The cosmic microwave
background we see in every direction comes from just inside that boundary, so its all-sky map is a
picture of that surface. Each pixel of the same Equal Earth frame as the planet maps is projected back
to Galactic coordinates and samples the WMAP 9-year ILC HEALPix map (public NASA data, LAMBDA).
Galactic longitude increases to the left, as on astronomical sky maps; the center is the direction of
the Galactic center. The footprint covers one normalized area unit, like the planet maps.
"""
import argparse
import hashlib
import io
import json
import math
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_observable_universe_model import (DOWNLOAD, SOURCE, ang2pix_nest, read_healpix_fits,  # noqa: E402
                                             temperature_color)

OUT = ROOT / "content/visualizations/area-maps/observable-universe-cmb.png"
ENTRIES = ROOT / "handoff/area-cmb/entries.json"
DEFAULT_FITS = Path("/private/tmp/us-next-models/wmap_ilc_9yr_v5.fits")
A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2
RASTER = (1024, 498)                     # the planet maps' raster


def equal_earth_inverse(x, y):
    """(x, y) on the unit-sphere Equal Earth plane -> (longitude, latitude) in radians, or None."""
    theta = y / A1
    for _ in range(12):
        f = A4 * theta ** 9 + A3 * theta ** 7 + A2 * theta ** 3 + A1 * theta - y
        df = 9 * A4 * theta ** 8 + 7 * A3 * theta ** 6 + 3 * A2 * theta ** 2 + A1
        theta -= f / df
    if abs(theta) > math.pi / 3 + 1e-9:
        return None
    denominator = 2 * math.sqrt(3) * math.cos(theta)
    lam = 3 * x * (9 * A4 * theta ** 8 + 7 * A3 * theta ** 6 + 3 * A2 * theta ** 2 + A1) / denominator
    if abs(lam) > math.pi:
        return None
    return lam, math.asin(max(-1.0, min(1.0, math.sin(theta) / M)))


def build(fits):
    nside, values, fits_sha = read_healpix_fits(fits)
    x_max = 2 * math.sqrt(3) * math.pi / (3 * A1)
    t = math.pi / 3
    y_max = A4 * t ** 9 + A3 * t ** 7 + A2 * t ** 3 + A1 * t
    width, height = RASTER
    image = Image.new("RGBA", RASTER, (0, 0, 0, 0))
    pixels = image.load()
    for j in range(height):
        y = y_max - 2 * y_max * (j + 0.5) / height
        for i in range(width):
            x = -x_max + 2 * x_max * (i + 0.5) / width
            lonlat = equal_earth_inverse(x, y)
            if lonlat is None:
                continue
            lam, lat = lonlat
            longitude = (-lam) % (2 * math.pi)           # Galactic longitude increases to the left
            pixels[i, j] = (*temperature_color(values[ang2pix_nest(nside, math.pi / 2 - lat, longitude)]), 255)
    stream = io.BytesIO()
    image.save(stream, format="PNG", optimize=True)
    data = stream.getvalue()
    alpha = np.asarray(image)[:, :, 3].astype(float).sum() / 255
    footprint = alpha / (width * height) * (2 * x_max) * (2 * y_max)
    entry = {"id": "equal-earth-cmb", "name": "Observable universe boundary area",
             "src": str(OUT.relative_to(ROOT)), "projection": "Equal Earth", "source": SOURCE,
             "author": "NASA/WMAP Science Team (LAMBDA)",
             "license": "U.S. public-domain NASA data; credit the WMAP Science Team",
             "license_url": "https://lambda.gsfc.nasa.gov/product/wmap/dr5/",
             "note": ("The observable universe's boundary is a sphere about 93 billion light-years across, and the "
                      "listed area is that sphere's surface. The cosmic microwave background, the oldest light, comes "
                      "from just inside it in every direction, so its all-sky map shows that surface: here WMAP's "
                      "nine-year map, unfolded with the Equal Earth projection so equal patches of the map are equal "
                      "areas of sky, with the Galactic center in the middle and Galactic longitude increasing to the "
                      "left. Red and blue are differences of about a quarter of a thousandth of a degree around "
                      "2.725 K; the foreground glow of our own galaxy has been removed. The full colored footprint, "
                      "not its rectangle, equals the listed area."),
             "source_fits_sha256": fits_sha, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
             "width": 2 * x_max / math.sqrt(4 * math.pi), "height": 2 * y_max / math.sqrt(4 * math.pi),
             "raster": list(RASTER), "raster_area_ratio": footprint / (4 * math.pi),
             "additional_sources": [{"label": "Projection method", "url": "https://doi.org/10.1080/13658816.2018.1504949"},
                                    {"label": "WMAP 9-year ILC map", "url": DOWNLOAD}]}
    return data, entry


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fits", type=Path, default=DEFAULT_FITS)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.fits.exists():
        args.fits.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(DOWNLOAD, headers={"User-Agent": "universe-scales-model-builder"})
        args.fits.write_bytes(urllib.request.urlopen(request, timeout=300).read())
    data, entry = build(args.fits)
    if abs(entry["raster_area_ratio"] - 1) > 0.002:
        raise ValueError(f"Footprint is off by {entry['raster_area_ratio'] - 1:.4%}")
    if args.check:
        if OUT.read_bytes() != data or json.loads(ENTRIES.read_text()) != [entry]:
            raise ValueError("Stale microwave-sky area map")
    else:
        OUT.write_bytes(data)
        ENTRIES.parent.mkdir(parents=True, exist_ok=True)
        ENTRIES.write_text(json.dumps([entry], indent=2) + "\n")
    print(f"{entry['name']}: {entry['bytes']:,} bytes, footprint ratio {entry['raster_area_ratio']:.6f}")


if __name__ == "__main__":
    main()
