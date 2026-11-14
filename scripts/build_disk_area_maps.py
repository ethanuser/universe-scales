#!/usr/bin/env python3
"""Plan-view disks for two Area items whose listed area is a disk of a stated radius.

    ./venv/bin/python scripts/build_disk_area_maps.py [--image PIA10748.jpg] [--check]

- Milky Way stellar disk area: NASA/JPL-Caltech's face-on Milky Way (PIA10748, R. Hurt) cut to a disk
  of the catalog's 50,000 light-year radius. The image scale follows build_milky_way_model.py: the Sun
  is 1,067 px from the Galactic center at 5600 px, which is 8.18 kpc (GRAVITY Collaboration 2019).
- Solar system disk to Neptune: the planets' orbits drawn to scale inside a disk reaching Neptune's
  orbit (semi-major axes from JPL; orbits drawn as circles).
Each PNG's alpha footprint is one normalized area unit, scaled by sqrt(listed area) at runtime.
"""
import argparse
import hashlib
import io
import json
import math
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content/visualizations/area-maps/diagrams"
ENTRIES = ROOT / "handoff/area-disks/entries.json"
IMAGE_URL = "https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia10/pia10748/PIA10748.jpg"
DEFAULT_IMAGE = Path("/private/tmp/us-next-models/PIA10748.jpg")
SIZE = 1024
UNIT = 2 / math.sqrt(math.pi)           # width and height of a unit-area disk's square frame
# JPL approximate mean orbital elements: semi-major axes in au.
ORBITS = [("Mercury", 0.38710), ("Venus", 0.72333), ("Earth", 1.00000), ("Mars", 1.52368),
          ("Jupiter", 5.20289), ("Saturn", 9.53668), ("Uranus", 19.18917), ("Neptune", 30.06992)]


def disk_mask(size):
    """An antialiased disk filling the frame (4x supersampled)."""
    big = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    return big.resize((size, size), Image.LANCZOS)


def finish(image, slug, name, source, author, license_, license_url, note, extra):
    stream = io.BytesIO()
    image.save(stream, format="PNG", optimize=True)
    data = stream.getvalue()
    alpha = np.asarray(image)[:, :, 3].astype(float).sum() / 255
    entry = {"id": f"plan-area-{slug}", "name": name, "src": str((OUT / f"{slug}.png").relative_to(ROOT)),
             "projection": "Orthographic plan", "source": source, "author": author, "license": license_,
             "license_url": license_url, "note": note + " The full colored disk, not its square frame, equals the listed area.",
             "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "width": UNIT, "height": UNIT,
             "raster": [SIZE, SIZE], "raster_area_ratio": alpha / (SIZE * SIZE) * UNIT * UNIT, **extra}
    return slug, data, entry


def milky_way(image_path):
    image = Image.open(image_path).convert("RGB")
    if image.size != (5600, 5600):
        raise ValueError(f"Expected the 5600 px PIA10748 image, got {image.size}")
    px_per_kpc = 1067.5 / 8.18
    radius_kpc = 50_000 * 9.4607304725808e15 / 3.0856775814913673e19
    r = radius_kpc * px_per_kpc
    cx, cy = 2800.0, 2780.0
    crop = image.crop((round(cx - r), round(cy - r), round(cx + r), round(cy + r))).resize((SIZE, SIZE), Image.LANCZOS)
    crop.putalpha(disk_mask(SIZE))
    return finish(crop, "milky-way-disk", "Milky Way stellar disk area", "https://science.nasa.gov/photojournal/our-milky-way-gets-a-makeover-artist-concept/",
                  "NASA/JPL-Caltech/R. Hurt (SSC)", "NASA/JPL image; public use with credit",
                  "https://www.jpl.nasa.gov/jpl-image-use-policy",
                  "NASA/JPL-Caltech's map of the Milky Way seen from above, pieced together from infrared surveys "
                  "taken from inside the galaxy, cut to the listed disk 100,000 light-years across. The map's scale "
                  "puts the Sun 8.18 kpc (26,700 light-years) from the center, below it in this view. No one has "
                  "seen the galaxy face-on: this is an artist's concept based on data, and the disk has no sharp edge.",
                  {"radius_kpc": radius_kpc, "image_px_per_kpc": px_per_kpc})


def solar_system():
    image = Image.new("RGBA", (SIZE * 2, SIZE * 2), (0, 0, 0, 0))
    full = SIZE * 2
    draw = ImageDraw.Draw(image)
    draw.ellipse((0, 0, full - 1, full - 1), fill=(14, 20, 38, 255))
    centre, scale = full / 2, (full / 2) / ORBITS[-1][1]
    for name, a in ORBITS:
        rr = a * scale
        width = 6 if name == "Neptune" else 3
        colour = (120, 170, 235, 255) if name in ("Jupiter", "Saturn", "Uranus", "Neptune") else (235, 205, 140, 255)
        draw.ellipse((centre - rr, centre - rr, centre + rr, centre + rr), outline=colour, width=width)
    draw.ellipse((centre - 9, centre - 9, centre + 9, centre + 9), fill=(255, 220, 120, 255))
    alpha = disk_mask(SIZE)
    image = image.resize((SIZE, SIZE), Image.LANCZOS)
    image.putalpha(alpha)
    return finish(image, "solar-system-disk", "Solar system disk to Neptune", "https://ssd.jpl.nasa.gov/planets/approx_pos.html",
                  "Universe Scales; orbital elements from NASA/JPL", "CC0-1.0", "https://creativecommons.org/publicdomain/zero/1.0/",
                  "A disk out to Neptune's orbit, 30.07 au (4.5 billion km) in radius, with the eight planets' orbits "
                  "drawn to scale as circles from JPL's mean orbital elements. The four inner orbits crowd into the "
                  "middle, and almost all of the disk is empty space. Planets and the Sun would be far too small to see at this scale.",
                  {"radius_au": ORBITS[-1][1]})


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--image", type=Path, default=DEFAULT_IMAGE)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.image.exists():
        args.image.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(IMAGE_URL, headers={"User-Agent": "universe-scales-model-builder"})
        data = urllib.request.urlopen(request, timeout=300).read()
        if not data.startswith(b"\xff\xd8"):
            raise ValueError(f"{IMAGE_URL} did not return a JPEG")
        args.image.write_bytes(data)
    built = [milky_way(args.image), solar_system()]
    entries = []
    for slug, data, entry in built:
        if abs(entry["raster_area_ratio"] - 1) > 0.002:
            raise ValueError(f"{entry['name']}: footprint is off by {entry['raster_area_ratio'] - 1:.4%}")
        path = OUT / f"{slug}.png"
        if args.check and path.read_bytes() != data:
            raise ValueError(f"Stale disk map: {path}")
        if not args.check:
            path.write_bytes(data)
        entries.append(entry)
        print(f"{entry['name']}: {entry['bytes']:,} bytes, footprint ratio {entry['raster_area_ratio']:.6f}")
    if args.check:
        if json.loads(ENTRIES.read_text()) != entries:
            raise ValueError("Stale disk map entries")
    else:
        ENTRIES.parent.mkdir(parents=True, exist_ok=True)
        ENTRIES.write_text(json.dumps(entries, indent=2) + "\n")


if __name__ == "__main__":
    main()
