#!/usr/bin/env python3
"""Rebuild the audited Length JPEGs from pinned originals and the original coil artwork."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess

from cairosvg import svg2png
from PIL import Image, ImageDraw, ImageFont, ImageOps


HERE = Path(__file__).resolve().parent
IMAGES = HERE.parents[1] / "images"
RESAMPLE = Image.Resampling.LANCZOS


def acquire(name, pin, cache):
    path = cache / name
    if not path.exists():
        subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error",
                        "--retry", "2", "--max-time", "60", "--output", str(path), pin["url"]],
                       check=True)
    data = path.read_bytes()
    if sha256(data).hexdigest() != pin["sha256"]:
        raise ValueError(f"Unexpected input digest for {name}: {path}")
    with Image.open(BytesIO(data)) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    if "crop" in pin:
        image = image.crop(pin["crop"])
    return image


def label_baikal(image):
    top_margin = 16
    result = Image.new("RGB", (image.width, top_margin + image.height + 48), "white")
    result.paste(image, (0, top_margin))
    draw = ImageDraw.Draw(result)
    draw.text((result.width // 2, top_margin + image.height + 20), "GLOBathy model calibrated to surveyed maximum",
              font=ImageFont.load_default(size=22), fill="#20354b", anchor="mm")
    return result


def jpeg(image):
    stream = BytesIO()
    image.save(stream, "JPEG", quality=91, optimize=True, progressive=True)
    return stream.getvalue()


def save_pair(name, image, check):
    image.thumbnail((1200, 1200), RESAMPLE)
    full_path = IMAGES / f"length_{name}.jpg"
    thumb_width = 300
    thumb_height = round(image.height * thumb_width / image.width)
    thumb = image.resize((thumb_width, thumb_height), RESAMPLE)
    for path, data in [(full_path, jpeg(image)), (IMAGES / "thumbs" / full_path.name, jpeg(thumb))]:
        if check:
            if path.read_bytes() != data:
                raise ValueError(f"Outdated image: {path}")
        else:
            path.write_bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, help="Directory for verified source downloads")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    pins = json.loads((HERE / "image-inputs.json").read_text())
    for name, pin in pins.items():
        image = acquire(name, pin, args.cache)
        if name == "lake_baikal_depth":
            image = label_baikal(image)
        save_pair(name, image, args.check)

    raster = svg2png(url=str(HERE / "giant-siphonophore.svg"))
    with Image.open(BytesIO(raster)) as image:
        save_pair("giant_siphonophore", image.convert("RGB"), args.check)
    print(f"Verified {len(pins) + 1} Length image pairs." if args.check
          else f"Rebuilt {len(pins) + 1} Length image pairs.")


if __name__ == "__main__":
    main()
