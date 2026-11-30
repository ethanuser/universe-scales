#!/usr/bin/env python3
"""Render the original Costs diagrams and their credited thumbnail pairs."""

from __future__ import annotations

import argparse
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import yaml

from check_images import expected_basename

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset/raw/curated/costs.json"
UNITS = ROOT / "dataset/raw/legacy_yaml/costs.yaml"
CREDITS = ROOT / "images/credits/costs.json"
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
H10 = "https://www.federalreserve.gov/releases/h10/20260105/"

# Subject symbols use a 24 by 24 drawing grid. Each shape is a polyline,
# rounded rectangle, ellipse, or arc. These are illustrations of the
# benchmark's subject, independent of the product's shape or brand.
GLYPHS = {
    "rice": [("e", 3, 6, 7, 14), ("e", 10, 4, 14, 12), ("e", 16, 9, 20, 17), ("e", 8, 13, 12, 21)],
    "clip": [("a", 6, 2, 18, 14, 180, 360), ("l", 6, 8, 6, 17), ("a", 6, 12, 14, 22, 0, 180),
             ("l", 14, 17, 14, 8), ("a", 10, 6, 14, 10, 180, 360), ("l", 10, 8, 10, 17), ("l", 18, 8, 18, 17)],
    "stamp": [("r", 2, 7, 22, 20), ("l", 3, 8, 12, 14, 21, 8), ("r", 15, 3, 21, 7)],
    "coffee": [("r", 4, 9, 17, 20), ("a", 14, 10, 22, 17, 270, 90),
               ("l", 3, 22, 20, 22), ("l", 8, 6, 9, 3), ("l", 13, 6, 14, 3)],
    "sandwich": [("l", 2, 12, 12, 4, 22, 12, 22, 19, 2, 19, 2, 12),
                 ("l", 2, 14, 7, 16, 12, 14, 17, 16, 22, 14)],
    "film": [("r", 2, 6, 22, 18), ("l", 7, 6, 7, 18), ("l", 17, 6, 17, 18),
             ("l", 2, 10, 7, 10), ("l", 2, 14, 7, 14), ("l", 17, 10, 22, 10), ("l", 17, 14, 22, 14)],
    "book": [("l", 12, 6, 7, 4, 2, 5, 2, 18, 7, 17, 12, 20, 17, 17, 22, 18, 22, 5, 17, 4, 12, 6, 12, 20)],
    "cable": [("r", 3, 4, 8, 10), ("r", 16, 14, 21, 20), ("l", 5, 2, 6, 2),
              ("l", 18, 22, 19, 22), ("l", 5, 10, 5, 13, 7, 15, 10, 15, 14, 9, 17, 9, 19, 11, 19, 14)],
    "headphones": [("a", 4, 3, 20, 19, 180, 360), ("r", 3, 11, 8, 20), ("r", 16, 11, 21, 20)],
    "phone": [("r", 6, 2, 18, 22), ("l", 10, 5, 14, 5), ("l", 10, 19, 14, 19)],
    "laptop": [("r", 4, 4, 20, 15), ("l", 4, 15, 2, 19, 2, 20, 22, 20, 22, 19, 20, 15), ("l", 10, 18, 14, 18)],
    "bicycle": [("e", 1, 12, 9, 20), ("e", 15, 12, 23, 20), ("l", 5, 16, 9, 9, 13, 16, 5, 16),
                ("l", 13, 16, 16, 8, 19, 16), ("l", 9, 9, 16, 9), ("l", 7, 8, 10, 8), ("l", 16, 8, 15, 5, 19, 5)],
    "motorcycle": [("e", 1, 13, 8, 20), ("e", 16, 13, 23, 20), ("l", 4, 16, 8, 10, 13, 10, 15, 7, 18, 9, 19, 16),
                   ("l", 7, 15, 10, 17, 14, 17, 17, 12), ("l", 2, 9, 8, 10), ("l", 14, 6, 18, 6)],
    "car": [("l", 2, 16, 2, 12, 6, 10, 9, 6, 16, 6, 19, 10, 22, 11, 22, 16, 20, 16),
            ("l", 8, 16, 16, 16), ("l", 6, 10, 19, 10), ("e", 4, 14, 8, 18), ("e", 16, 14, 20, 18)],
    "luxury": [("l", 2, 16, 2, 13, 6, 11, 10, 7, 15, 7, 20, 11, 22, 12, 22, 16, 20, 16),
               ("l", 8, 16, 16, 16), ("l", 7, 11, 19, 11), ("e", 4, 14, 8, 18), ("e", 16, 14, 20, 18)],
    "apartment": [("r", 4, 3, 20, 22), ("l", 4, 9, 20, 9), ("l", 4, 15, 20, 15),
                  ("l", 9, 6, 10, 6), ("l", 14, 6, 15, 6), ("l", 9, 12, 10, 12), ("l", 14, 12, 15, 12), ("l", 10, 22, 10, 18, 14, 18, 14, 22)],
    "house": [("l", 2, 11, 12, 3, 22, 11), ("l", 5, 10, 5, 21, 19, 21, 19, 10), ("l", 10, 21, 10, 14, 14, 14, 14, 21)],
    "mansion": [("l", 1, 11, 5, 7, 8, 9, 12, 4, 16, 9, 19, 7, 23, 11),
                ("l", 2, 11, 2, 20, 22, 20, 22, 11), ("l", 8, 9, 8, 20), ("l", 16, 9, 16, 20),
                ("l", 11, 20, 11, 14, 13, 14, 13, 20), ("l", 5, 13, 5, 15), ("l", 19, 13, 19, 15)],
    "shop": [("l", 2, 10, 5, 5, 19, 5, 22, 10, 2, 10), ("l", 4, 10, 4, 21, 20, 21, 20, 10),
             ("l", 8, 21, 8, 14, 12, 14, 12, 21), ("r", 15, 14, 17, 17)],
    "restaurant": [("l", 3, 4, 3, 9, 5, 11, 7, 9, 7, 4), ("l", 5, 4, 5, 20),
                   ("e", 8, 5, 19, 17), ("e", 11, 8, 16, 14), ("l", 22, 20, 22, 4, 20, 8, 20, 11, 22, 11)],
    "office": [("l", 5, 22, 5, 4, 15, 2, 15, 22, 5, 22), ("l", 15, 8, 19, 10, 19, 22, 15, 22),
               ("l", 8, 8, 12, 7), ("l", 8, 12, 12, 11), ("l", 8, 16, 12, 15), ("l", 8, 20, 12, 19)],
    "bridge": [("l", 1, 12, 23, 12), ("l", 5, 5, 5, 19), ("l", 19, 5, 19, 19),
               ("l", 1, 11, 5, 5, 8, 9, 12, 11, 16, 9, 19, 5, 23, 11), ("l", 1, 21, 23, 21)],
    "airport": [("l", 2, 14, 6, 10, 18, 10, 22, 14, 2, 14), ("l", 4, 14, 4, 20, 20, 20, 20, 14),
                ("l", 9, 17, 15, 17), ("l", 10, 10, 10, 6, 14, 6, 14, 10), ("l", 9, 4, 15, 4)],
    "plane": [("l", 11, 3, 13, 3, 14, 10, 22, 15, 22, 17, 14, 15, 13, 19, 16, 21, 16, 22, 12, 21,
               8, 22, 8, 21, 11, 19, 10, 15, 2, 17, 2, 15, 10, 10, 11, 3)],
    "station": [("l", 2, 12, 22, 12), ("r", 9, 9, 15, 15), ("r", 2, 5, 6, 10), ("r", 2, 14, 6, 19),
                ("r", 18, 5, 22, 10), ("r", 18, 14, 22, 19), ("l", 4, 10, 4, 14), ("l", 20, 10, 20, 14)],
    "outlays": [("r", 4, 2, 20, 22), ("l", 7, 7, 14, 7), ("l", 7, 10, 12, 10), ("l", 14, 12, 14, 18),
                ("l", 11, 15, 14, 18, 17, 15)],
    "gdp": [("l", 2, 3, 2, 21, 23, 21), ("r", 5, 14, 9, 19), ("r", 11, 10, 15, 19), ("r", 17, 5, 21, 19)],
    "world": [("e", 2, 2, 22, 22), ("e", 8, 2, 16, 22), ("l", 3, 12, 21, 12)],
    "power": [("l", 13, 2, 5, 13, 11, 13, 10, 22, 19, 10, 13, 10, 13, 2)],
    "server": [("r", 3, 4, 21, 10), ("r", 3, 14, 21, 20), ("l", 6, 7, 7, 7), ("l", 6, 17, 7, 17),
               ("l", 12, 7, 18, 7), ("l", 12, 17, 18, 17)],
    "chip": [("r", 5, 5, 19, 19), ("r", 9, 9, 15, 15)] +
            [("l", x, a, x, b) for x in (8, 12, 16) for a, b in ((2, 5), (19, 22))] +
            [("l", a, y, b, y) for y in (8, 12, 16) for a, b in ((2, 5), (19, 22))],
    "article": [("l", 13, 22, 4, 22, 4, 2, 16, 2, 20, 6, 20, 10), ("l", 8, 7, 14, 7),
                ("l", 8, 11, 12, 11), ("l", 8, 15, 11, 15), ("r", 15, 15, 22, 21), ("a", 16, 10, 22, 18, 180, 350)],
    "violin": [("l", 15, 3, 16, 4, 11, 12, 13, 14, 12, 18, 9, 21, 5, 22, 2, 19,
                3, 15, 7, 12, 9, 12, 14, 4, 15, 3), ("l", 6, 18, 15, 4), ("l", 14, 21, 22, 4)],
    "tuition": [("l", 2, 10, 12, 5, 22, 10, 12, 15, 2, 10), ("l", 6, 12, 6, 17, 12, 20, 18, 17, 18, 12), ("l", 22, 10, 22, 16)],
    "crown": [("l", 4, 7, 7, 4, 12, 5, 17, 4, 20, 7, 20, 12, 18, 15, 6, 15, 4, 12, 4, 7),
              ("l", 7, 15, 8, 21, 10, 21, 12, 17, 14, 21, 16, 21, 17, 15)],
    "textbook": [("r", 5, 2, 19, 22), ("l", 8, 3, 8, 21), ("l", 11, 7, 16, 7), ("l", 11, 10, 16, 10),
                 ("l", 13, 2, 13, 16, 15, 14, 17, 16, 17, 2)],
    "tram": [("r", 5, 4, 19, 19), ("l", 5, 13, 19, 13), ("l", 12, 5, 12, 13), ("l", 8, 19, 6, 22),
             ("l", 16, 19, 18, 22), ("l", 8, 16, 9, 16), ("l", 15, 16, 16, 16)],
    "mobile": [("r", 5, 2, 19, 22), ("l", 10, 18, 14, 18), ("l", 8, 14, 8, 12),
               ("l", 11, 14, 11, 10), ("l", 14, 14, 14, 8), ("l", 17, 14, 17, 6)],
    "concert": [("l", 2, 20, 2, 5, 22, 5, 22, 20), ("l", 2, 11, 8, 8, 12, 11, 16, 8, 22, 11),
                ("e", 7, 16, 11, 19), ("l", 11, 17, 11, 12, 16, 11, 16, 15), ("e", 12, 14, 16, 17)],
    "note": [("r", 2, 8, 22, 18), ("e", 9, 10, 15, 16), ("l", 5, 11, 7, 11), ("l", 17, 15, 19, 15), ("l", 4, 5, 20, 5)],
    "property": [("l", 1, 12, 7, 7, 13, 12), ("l", 3, 11, 3, 21, 22, 21, 22, 4, 15, 4, 15, 21),
                 ("l", 11, 11, 11, 21), ("l", 6, 21, 6, 16, 8, 16, 8, 21), ("l", 17, 8, 20, 8), ("l", 17, 13, 20, 13)],
    "net": [("r", 5, 3, 19, 21), ("l", 8, 8, 16, 8), ("l", 8, 12, 12, 12), ("l", 8, 17, 16, 17),
            ("l", 15, 11, 15, 14), ("l", 14, 12.5, 16, 12.5)],
    "portfolio": [("r", 2, 8, 22, 20), ("r", 8, 4, 16, 8), ("l", 2, 12, 12, 15, 22, 12), ("l", 10, 14, 14, 14)],
    "oil": [("r", 5, 3, 19, 21), ("l", 5, 8, 19, 8), ("l", 5, 16, 19, 16),
            ("l", 12, 9, 14, 12, 14, 13, 13, 15, 11, 15, 10, 13, 10, 12, 12, 9)],
    "gross": [("r", 6, 4, 20, 18), ("l", 4, 7, 4, 21, 17, 21), ("l", 13, 7, 13, 15), ("l", 9, 11, 17, 11)],
    "ecosystem": [("l", 12, 21, 12, 11, 15, 8), ("l", 12, 15, 7, 13, 4, 9, 4, 5, 9, 6, 12, 11),
                  ("l", 12, 12, 14, 6, 20, 3, 20, 9, 17, 13, 12, 15), ("a", 2, 19, 11, 23, 180, 360), ("a", 13, 19, 22, 23, 180, 360)],
}

# The short captions distinguish what each amount buys or measures.
ARTWORK = {
    "Grain of Rice": ("rice", "Per grain in a bulk bag"),
    "Paper Clip": ("clip", "Per clip in a 1,000 pack"),
    "Stamp": ("stamp", "USPS first-ounce postage"),
    "Cup of Coffee": ("coffee", "Regular hot coffee"),
    "Sandwich": ("sandwich", "Subway footlong promotion"),
    "Movie Ticket": ("film", "Cinemark U.S. average"),
    "Book": ("book", "The Great Gatsby paperback"),
    "USB Cable": ("cable", "Apple 60 W cable, 1 meter"),
    "Headphones": ("headphones", "Audio-Technica ATH-M20x"),
    "Smartphone": ("phone", "iPhone 16 launch price"),
    "Laptop": ("laptop", "13-inch M4 MacBook Air"),
    "Bicycle": ("bicycle", "Retrospec Barron 7-speed"),
    "Motorcycle": ("motorcycle", "Yamaha MT-07 MSRP"),
    "Car": ("car", "Honda Civic LX MSRP"),
    "Luxury Car": ("luxury", "Porsche Panamera MSRP"),
    "Apartment (Monthly)": ("apartment", "U.S. gross rent per month"),
    "House": ("house", "U.S. median new-house sale"),
    "Mansion": ("mansion", "Pacific Palisades sale"),
    "Small Business": ("shop", "First-year startup financing"),
    "Restaurant": ("restaurant", "New Chipotle buildout"),
    "Office Building": ("office", "Allenby Building construction"),
    "Bridge": ("bridge", "Rourke Bridge contract"),
    "Airport": ("airport", "Denver terminal renovation"),
    "Space Station": ("station", "NASA investment through 2022"),
    "US Military Budget (Annual)": ("outlays", "U.S. defense outlays"),
    "US GDP (Annual)": ("gdp", "Annual U.S. output"),
    "Global GDP (Annual)": ("world", "Annual world output"),
    "Electricity (per kWh)": ("power", "Per kWh, U.S. residential"),
    "Cloud VM (per hour)": ("server", "Per t3.large instance-hour"),
    "SSD Storage (per GB)": ("chip", "Per GB of a 1 TB drive"),
    "Open Access Article Fee": ("article", "PLOS One publication fee"),
    "Flight Ticket Transatlantic": ("plane", "New York to London return"),
    "Violin (Student High End)": ("violin", "Violin, bow and case"),
    "University Tuition (Semester)": ("tuition", "In-state tuition and fees"),
    "Dental Crown": ("crown", "One porcelain or ceramic crown"),
    "Used Textbook": ("textbook", "Used Biology, 7th edition"),
    "Transit Pass (Monthly)": ("tram", "Muni monthly pass"),
    "Mobile Plan (Monthly)": ("mobile", "One Verizon line per month"),
    "Concert Ticket": ("concert", "Top 100 tours, average ticket"),
    "Zimbabwe 100 trillion dollar note (peak street value)": ("note", "Per note in a 100-note bundle"),
    "Global Real Estate Value": ("property", "Real estate worldwide"),
    "Global Household Wealth (Net)": ("net", "Household assets less debts"),
    "Wealth of Top 1 percent": ("share", "Top 1% by net wealth"),
    "Wealth of Bottom 99 percent": ("share", "Bottom 99% by net wealth"),
    "Richest Person (current)": ("portfolio", "Forbes rank 1, March 2026"),
    "Richest Person (historical, adjusted)": ("oil", "Rockefeller in 2024 dollars"),
    "Total Assets of Everyone (gross)": ("gross", "Household assets before debts"),
    "Estimated Earth Value (annual ecosystem services)": ("ecosystem", "Per year in 2007 dollars"),
}

PALETTES = {
    "retail": ("#161d27", "#263745", "#9ee6d9"),
    "survey": ("#162a2a", "#28403e", "#aee6b3"),
    "tariff": ("#172838", "#293d52", "#a8d5ff"),
    "rate": ("#172838", "#293d52", "#a8d5ff"),
    "fee": ("#172838", "#293d52", "#a8d5ff"),
    "sale": ("#161d27", "#263745", "#9ee6d9"),
    "project": ("#2e2018", "#47372b", "#ffd09a"),
    "annual": ("#2c2030", "#443348", "#efbee7"),
    "stock": ("#25223a", "#3d3754", "#d7c8ff"),
    "exchange": ("#1b2824", "#30443a", "#c6e4ad"),
}


@lru_cache
def font(size: int):
    return ImageFont.load_default(size=size)


def dollar_label(value: float) -> str:
    for scale, suffix in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if value >= scale:
            return f"${value / scale:.4g}{suffix}"
    if value < 1:
        return f"${value:.6f}".rstrip("0")
    if float(value).is_integer():
        return f"${value:,.0f}"
    return f"${value:,.2f}"


def pictogram(draw, glyph, foreground, x=436, y=124, scale=5.5):
    for mode, *coords in GLYPHS[glyph]:
        if mode == "a":
            *coords, start, end = coords
        points = tuple(round((x if i % 2 == 0 else y) + v * scale) for i, v in enumerate(coords))
        if mode == "l":
            draw.line(list(zip(points[::2], points[1::2])), fill=foreground, width=5, joint="curve")
        elif mode == "r":
            draw.rounded_rectangle(points, radius=4, outline=foreground, width=5)
        elif mode == "e":
            draw.ellipse(points, outline=foreground, width=5)
        else:
            draw.arc(points, start=start, end=end, fill=foreground, width=5)


def panel(kind, metric, caption, period):
    background, panel_color, foreground = PALETTES[kind]
    image = Image.new("RGB", (640, 400), background)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((397, 75, 609, 317), radius=24, fill=panel_color)
    draw.line((37, 285, 371, 285), fill=panel_color, width=2)
    metric_size = 64
    while font(metric_size).getlength(metric) > 333:
        metric_size -= 2
    draw.text((37, 180), metric, font=font(metric_size), fill=foreground, anchor="lm")
    draw.text((38, 244), caption, font=font(21), fill="#fbf5ec", anchor="lm")
    draw.text((38, 310), period, font=font(19), fill="#d8d5da", anchor="lm")
    return image, draw, foreground


def render_item(row, top_share):
    name = row["canonical_name"]
    glyph, caption = ARTWORK[name]
    kind = row["qualifiers"]["benchmark_type"]
    period = row["qualifiers"]["reference_period"]
    if period == "2026-11-26":
        period = "Listing checked Nov 2026"
    if name == "Mansion":
        period = "Broker-reported sale"
    image, draw, foreground = panel(kind, dollar_label(row["value_base"]), caption, period)
    if glyph == "share":
        share = top_share if name == "Wealth of Top 1 percent" else 1 - top_share
        draw.arc((440, 134, 566, 260), 0, 360, fill="#89829d", width=16)
        draw.arc((440, 134, 566, 260), -90, -90 + share * 360, fill=foreground, width=16)
        draw.text((503, 198), f"{share:.1%}", font=font(26), fill=foreground, anchor="mm")
    else:
        pictogram(draw, glyph, foreground)
    return image


def render_unit(unit):
    symbol = unit["symbol"]
    factor = unit["conversion_factor"]
    if symbol == "USD":
        image, draw, foreground = panel("exchange", "1 USD", "U.S. dollar", "Base currency")
    else:
        image, draw, foreground = panel("exchange", f"{factor:,.4g} {symbol}", "Equivalent to 1 U.S. dollar", "Federal Reserve, Dec 31 2025")
    draw.text((503, 196), symbol, font=font(50), fill=foreground, anchor="mm")
    return image


def jpeg(image, *, quality):
    buffer = BytesIO()
    image.save(buffer, "JPEG", quality=quality, optimize=True)
    return buffer.getvalue()


def write_or_check(path, data, check):
    if check:
        if not path.is_file() or path.read_bytes() != data:
            raise ValueError(f"Stale Costs artwork or credits: {path.relative_to(ROOT)}")
    else:
        path.write_bytes(data)


def save_pair(name, image, source, changes, check):
    filename = expected_basename("costs", name) + ".jpg"
    original = jpeg(image, quality=90)
    thumbnail = jpeg(image.resize((320, 200), Image.Resampling.LANCZOS), quality=85)
    write_or_check(ROOT / "images" / filename, original, check)
    write_or_check(ROOT / "images/thumbs" / filename, thumbnail, check)
    return {
        "file": "images/" + filename,
        "source": source,
        "title": name + " diagram",
        "author": "Universe Scales",
        "license": "CC0-1.0",
        "license_url": CC0,
        "changes": changes,
        "sha256": sha256(original).hexdigest(),
        "thumbnail_sha256": sha256(thumbnail).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    items = {row["canonical_name"]: row for row in json.loads(DATA.read_text())}
    if set(items) != set(ARTWORK):
        raise ValueError("Costs artwork list differs from the curated catalog")
    # The report's share is rounded to one decimal percentage point. The
    # displayed dollar values are also rounded, independently of the diagram.
    top_share = round(items["Wealth of Top 1 percent"]["value_base"] / items["Global Household Wealth (Net)"]["value_base"], 3)
    credits = [
        save_pair(name, render_item(row, top_share), row["source_url"],
                  "Original illustration of the audited benchmark. Subject geometry is schematic.", args.check)
        for name, row in items.items()
    ]
    for unit in yaml.safe_load(UNITS.read_text())["units"]:
        symbol = unit["symbol"]
        credits.append(save_pair(symbol, render_unit(unit), H10 if symbol != "USD" else None,
                                 "Original currency diagram. Uses the fixed chart conversion factor.", args.check))
    manifest = {
        "note": "Original Costs charts and subject diagrams, including their thumbnails. Source links identify the benchmark figures.",
        "images": credits,
    }
    write_or_check(CREDITS, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode(), args.check)
    print(f"{'Verified' if args.check else 'Built'} {len(credits)} Costs images and thumbnail pairs.")


if __name__ == "__main__":
    main()
