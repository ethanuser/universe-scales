#!/usr/bin/env python3
"""Build the CC0 explanatory JPEGs for Mass using Pillow."""

import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PAPER = "#122535"
INK = "#f8f4e8"
SECONDARY = "#b9cdd5"
GOLD = "#f4cc82"
MINT = "#7ee1cf"
QUIET = "#35596b"


def canvas(header, value, exponent=None):
    image = Image.new("RGB", (960, 600), PAPER)
    draw = ImageDraw.Draw(image)
    label(draw, (56, 53), header, 35, SECONDARY)
    label(draw, (56, 112), value, 82)
    if exponent is not None:
        end = 56 + draw.textlength(value, font=ImageFont.load_default(size=82))
        label(draw, (end + 4, 106), exponent, 43)
        end += draw.textlength(exponent, font=ImageFont.load_default(size=43))
        label(draw, (end + 23, 112), "kg", 82)
    draw.line((56, 223, 904, 223), fill=QUIET, width=3)
    return image, draw


def label(draw, xy, text, size, color=INK, anchor="lt"):
    draw.text(xy, text, font=ImageFont.load_default(size=size), fill=color, anchor=anchor)


def electron():
    image, draw = canvas("ELECTRON REST MASS", "9.109 x 10", "-31")
    draw.rounded_rectangle((58, 291, 302, 504), radius=18, fill="#244458")
    label(draw, (180, 325), "e-", 90, MINT, "mt")
    label(draw, (180, 458), "electron", 30, SECONDARY, "mt")
    label(draw, (360, 322), "1 proton has the mass of", 38)
    label(draw, (360, 389), "about 1,836 electrons", 47, GOLD)
    return image


def proton():
    image, draw = canvas("PROTON REST MASS", "1.673 x 10", "-27")
    draw.rounded_rectangle((58, 291, 302, 504), radius=18, fill="#244458")
    label(draw, (180, 325), "p+", 90, GOLD, "mt")
    label(draw, (180, 458), "proton", 30, SECONDARY, "mt")
    label(draw, (360, 322), "Nearly all the mass of", 38)
    label(draw, (360, 389), "one hydrogen atom", 47, MINT)
    return image


def water_molecule():
    image, draw = canvas("MASS OF ONE WATER MOLECULE", "18.0153 Da")
    left, right = 56, 904
    split = left + round((right - left) * 0.888)
    draw.rectangle((left, 305, split - 1, 401), fill=MINT)
    draw.rectangle((split, 305, right, 401), fill=GOLD)
    label(draw, (left + 24, 335), "89%", 43, PAPER)
    label(draw, (right - 11, 342), "11%", 34, PAPER, "rt")
    label(draw, (left, 438), "One oxygen atom", 40, MINT)
    label(draw, (right, 438), "Two hydrogen atoms", 40, GOLD, "rt")
    label(draw, (left, 530), "Averaged over naturally occurring isotopes", 30, SECONDARY)
    return image


def planck_mass():
    image, draw = canvas("PLANCK MASS", "~22 micrograms")
    for x, symbol, name in [(174, "h-bar", "Quantum scale"), (478, "c", "Speed of light"), (783, "G", "Gravity")]:
        draw.rounded_rectangle((x - 117, 287, x + 117, 472), radius=16, fill="#244458")
        label(draw, (x, 310), symbol, 79, GOLD, "mt")
        label(draw, (x, 417), name, 29, SECONDARY, "mt")
    label(draw, (480, 525), "Natural mass unit built from three constants", 37, INK, "mt")
    return image


def human():
    image, draw = canvas("ADULT REFERENCE MASS", "70 kg")
    draw.ellipse((172, 264, 231, 323), fill=MINT)
    draw.rounded_rectangle((161, 327, 242, 418), radius=22, fill=MINT)
    draw.line((169, 344, 139, 410), fill=MINT, width=20)
    draw.line((234, 344, 264, 410), fill=MINT, width=20)
    draw.line((183, 396, 179, 497), fill=MINT, width=25)
    draw.line((219, 396, 223, 497), fill=MINT, width=25)
    draw.rounded_rectangle((104, 507, 299, 537), radius=9, fill=GOLD)
    label(draw, (344, 343), "Example target mean", 45)
    label(draw, (344, 413), "for a group of adults", 42, SECONDARY)
    return image


def observable_universe():
    image, draw = canvas("MATTER WITHIN TODAY'S HORIZON", "~9.6 x 10", "53")
    left, right = 56, 904
    split = left + round((right - left) * 0.84)
    draw.rectangle((left, 306, split - 1, 404), fill=MINT)
    draw.rectangle((split, 306, right, 404), fill=GOLD)
    label(draw, (left + 21, 334), "~84%", 45, PAPER)
    label(draw, (right - 13, 334), "~16%", 45, PAPER, "rt")
    label(draw, (left, 442), "Dark matter", 39, MINT)
    label(draw, (right, 442), "Ordinary matter", 39, GOLD, "rt")
    label(draw, (left, 536), "Matter shares in the Planck 2018 cosmology", 30, SECONDARY)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare generated JPEGs with the checked-in files.")
    args = parser.parse_args()
    for render in (electron, proton, water_molecule, planck_mass, human, observable_universe):
        original = render()
        thumb = original.resize((300, 188), Image.Resampling.LANCZOS)
        filename = f"mass_{render.__name__}.jpg"
        for image, path in ((original, ROOT / "images" / filename),
                            (thumb, ROOT / "images" / "thumbs" / filename)):
            encoded = BytesIO()
            image.save(encoded, format="JPEG", quality=89, optimize=True)
            data = encoded.getvalue()
            if args.check:
                if not path.is_file() or path.read_bytes() != data:
                    raise SystemExit(f"Out of date: {path.relative_to(ROOT)}")
            else:
                path.write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
