#!/usr/bin/env python3
"""Render original Duration diagrams and verify the diagram and photo credits."""

from __future__ import annotations

import argparse
from hashlib import sha256
from functools import lru_cache
from io import BytesIO
import json
import math
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont, ImageOps

from check_images import expected_basename

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset/raw/curated/duration.json"
CREDITS = ROOT / "images/credits/duration.json"
SIZE = (640, 400)
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
PAPER = "#f2eee4"
MUTED = "#acbec2"

PALETTES = {
    "matter": ("#161d35", "#283653", "#90c8ff", "#efac78"),
    "living": ("#0b2d30", "#244548", "#81e4c8", "#f3c583"),
    "human": ("#32211e", "#503a36", "#ffbd81", "#f9df96"),
    "earth": ("#1d2b26", "#35473d", "#b9db92", "#ffb87d"),
    "space": ("#211c34", "#39304d", "#c6aaff", "#f5bb8d"),
}


@lru_cache
def font(size):
    return ImageFont.load_default(size=size)


class Diagram:
    def __init__(self, family):
        self.bg, self.grid, self.ink, self.highlight = PALETTES[family]
        self.image = Image.new("RGB", SIZE, self.bg)
        self.draw = ImageDraw.Draw(self.image)
        for x in range(32, 640, 24):
            for y in range(27, 309, 24):
                self.dot(x, y, 1, self.grid)

    def line(self, coords, color=None, width=4):
        self.draw.line(coords, fill=color or self.ink, width=width, joint="curve")

    def dot(self, x, y, radius=6, color=None):
        self.draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill=color or self.ink)

    def ellipse(self, box, color=None, width=4):
        self.draw.ellipse(box, outline=color or self.ink, width=width)

    def box(self, box, fill=None, outline=None, width=3, radius=8):
        self.draw.rounded_rectangle(box, radius, fill=fill, outline=outline, width=width)

    def text(self, xy, label, size=23, color=PAPER, anchor="mm"):
        self.draw.text(xy, label, font=font(size), fill=color, anchor=anchor)

    def arrow(self, x, y, to_x, to_y, color=None):
        angle = math.atan2(to_y-y, to_x-x)
        self.line([(x, y), (to_x, to_y)], color)
        self.line([(to_x-13*math.cos(angle-0.5), to_y-13*math.sin(angle-0.5)),
                   (to_x, to_y),
                   (to_x-13*math.cos(angle+0.5), to_y-13*math.sin(angle+0.5))], color)

    def finish(self, metric, detail):
        self.line([(37, 309), (603, 309)], self.grid, 2)
        metric_size = 34
        detail_size = 22
        while font(metric_size).getlength(metric) + font(detail_size).getlength(detail) > 532:
            metric_size -= 1
            detail_size -= 1
        self.text((42, 352), metric, metric_size, self.ink, "lm")
        self.text((598, 353), detail, detail_size, PAPER, "rm")
        return self.image


def band(d, labels, *, elapsed=None):
    """A schematic sequence with one marked comparison interval."""
    first, last = 86, 554
    spacing = (last-first) / (len(labels)-1)
    d.line([(first, 167), (last, 167)], d.grid, 12)
    for i, label in enumerate(labels):
        x = first + spacing*i
        d.dot(x, 167, 10, d.ink if i in (0, len(labels)-1) else d.highlight)
        if i == 0:
            d.text((x-27, 210), label, 21, anchor="lm")
        elif i == len(labels)-1:
            d.text((x+27, 210), label, 21, anchor="rm")
        else:
            d.text((x, 210), label, 21)
    if elapsed is not None:
        left, right = [first + spacing*i for i in elapsed]
        d.line([(left, 137), (left, 112), (right, 112), (right, 137)], d.ink)


def curve(d, points, axes, *, mark=None):
    x_label, y_label = axes
    d.arrow(92, 253, 573, 253, d.grid)
    d.arrow(92, 253, 92, 57, d.grid)
    d.text((570, 279), x_label, 21, MUTED, "rm")
    d.text((96, 39), y_label, 21, MUTED, "lm")
    coords = [(96+465*x, 248-178*y) for x,y in points]
    d.line(coords, d.ink, 5)
    if mark is not None:
        x, y = coords[mark]
        d.line([(x, y), (x, 252)], d.highlight, 2)
        d.dot(x, y, 7, d.highlight)


def resonance(d):
    xs = [i/144 for i in range(145)]
    curve(d, [(x, 0.97/(1+((x-0.5)/0.116)**2)) for x in xs],
          ("Energy", "Relative signal"))
    d.line([(275, 162), (382, 162)], d.highlight, 3)
    d.line([(275, 154), (275, 171)], d.highlight, 3)
    d.line([(382, 154), (382, 171)], d.highlight, 3)
    d.text((418, 162), "Width", 20, d.highlight, "lm")


def decay(d):
    xs = [i/120 for i in range(121)]
    curve(d, [(x, math.exp(-4*x)) for x in xs], ("Time", "Surviving fraction"), mark=30)
    d.text((228, 155), "1 mean lifetime", 20, d.highlight, "lm")


def square_wave(d, cycles, label):
    xs = [76 + i*(488/(cycles*2)) for i in range(cycles*2+1)]
    points = [(xs[0], 197)]
    for i, x in enumerate(xs[:-1]):
        y = 110 if i % 2 == 0 else 197
        points.extend(((x, y), (xs[i+1], y)))
    d.line(points, width=6)
    d.line([(xs[0], 233), (xs[0], 246), (xs[2], 246), (xs[2], 233)], d.highlight)
    d.text(((xs[0]+xs[2])/2, 277), label, 20, d.highlight)


def disk(d, *, mode):
    center = (322, 159)
    d.dot(*center, 22, d.highlight)
    if mode == "bohr":
        d.ellipse((188, 55, 456, 263))
        d.dot(456, 159, 11)
        d.arrow(456, 163, 445, 198)
        d.text((321, 209), "Proton", 19)
        return
    for i, (rx, ry) in enumerate(((63,26), (96,42), (137,57), (185,73))):
        x,y = center
        d.ellipse((x-rx, y-ry, x+rx, y+ry), d.ink if i == 2 else d.grid)
    if mode == "galaxy":
        d.dot(435, 192, 8)
        d.text((467, 207), "Sun", 21)
        d.text((322, 280), "Circular path at the Sun’s radius", 22)
    else:
        for x,y,r in [(360,180,9),(404,184,7),(188,155,5),(502,156,5)]:
            d.dot(x, y, r)
        d.arrow(502,156,563,99)
        d.text((310, 280), "Stellar flybys can unbind planets", 21)


def vibration(d):
    for y, offset in [(103, 29), (220, -29)]:
        left, right = 235+offset, 382-offset/3
        d.line([(left, y), (right, y)], d.grid, 10)
        d.dot(left, y, 16, d.ink)
        d.dot(right, y, 32, d.highlight)
        d.text((left, y), "H", 18, d.bg)
        d.text((right, y), "Cl", 21, d.bg)
    d.arrow(144, 105, 144, 216)
    d.arrow(490, 220, 490, 110, d.highlight)


def light_path(d):
    d.box((80, 123, 147, 208), fill=d.grid, outline=d.ink)
    d.box((493, 123, 560, 208), fill=d.grid, outline=d.ink)
    for y in range(152, 190, 12):
        d.arrow(167, y, 474, y, d.highlight)
    d.text((114, 240), "Emit", 23)
    d.text((527, 240), "Arrive", 23)
    d.text((321, 105), "1 m in vacuum", 24)


def blink(d):
    for x, height in [(129, 46), (322, 1), (513, 46)]:
        points = [(x+u, 139-height*math.cos(u*math.pi/142)) for u in range(-71,72)]
        d.line(points, width=6)
        d.line([(x+u, 139+height*0.74*math.cos(u*math.pi/142)) for u in range(-71,72)], width=4)
        if height > 1:
            d.dot(x, 135, 21, d.highlight)
            d.dot(x, 135, 8, d.bg)
    d.arrow(88, 237, 552, 237)
    for x, label in [(129, "Open"), (322, "Closed"), (513, "Reopened")]:
        d.text((x, 273), label, 22)


def film(d, mode):
    for i in range(3):
        left = 81 + 164*i
        d.box((left, 93, left+150, 242), fill=d.grid, outline=d.ink, radius=7)
        for x in range(left+8, left+150-8, 22):
            d.box((x, 100, x+12, 109), fill=d.bg, radius=1)
            d.box((x, 225, x+12, 234), fill=d.bg, radius=1)
        if mode == "frame":
            d.dot(left+28+41*i, 167, 16, d.highlight)
        elif mode == "mars":
            d.dot(left+75, 167, 29+6*i, d.ink)
        else:
            y = 187 - 14*i
            d.line([(left+17,y+12), (left+60,y+12), (left+78,y-19),
                    (left+89,y+12), (left+131,y+12)], d.highlight, 5)


def appliance(d, washer):
    d.box((182,76,458,254), fill=d.grid, outline=d.ink, width=4, radius=15)
    if washer:
        d.ellipse((235,119,405,241), d.highlight, 7)
        d.ellipse((249,131,391,231), d.ink, 4)
        d.line([(261,180),(292,189),(319,172),(351,190),(378,180)], d.ink, 5)
        d.dot(393,100,9,d.highlight)
    else:
        d.box((203,99,380,228), fill=d.bg, outline=d.ink)
        d.line([(261,155),(275,200),(317,200),(327,155),(261,155)], d.highlight, 5)
        d.line([(269,177),(321,177)], d.ink)
        for y in (126,162,198):
            d.dot(416,y,8,d.highlight)


def calendar(d, n, active):
    columns = min(n, 10)
    for i in range(n):
        row,col = divmod(i,columns)
        width = min(58, 480/columns)
        x = 320 - width*columns/2 + col*width
        y = 89 + row * (102 if n<21 else 45)
        d.box((x+3,y,x+width-3,y+35), fill=d.highlight if i in active else d.grid, radius=3)
    d.arrow(105, 264, 534, 264, d.ink)


def population_grid(d):
    for row, count in enumerate((4, 7, 10)):
        y = 92+68*row
        for i in range(count):
            x = 132 + 40*i
            d.dot(x, y, 8, d.highlight if i == count-1 else d.ink)
            d.line([(x, y+12), (x, y+30)], d.ink, 6)
    d.text((533, 122), "Time", 22, MUTED)
    d.arrow(535, 141, 535, 250, d.grid)


def benchmarks(d, kind):
    if kind == "glacial":
        xs = [i/140 for i in range(141)]
        points = [(x, 0.18 + 0.70*((x*4 + 0.15) % 1)**0.72) for x in xs]
        curve(d, points, ("Time", "Illustrative ice volume"))
    elif kind == "afterglow":
        xs = [i/120 for i in range(121)]
        # Log-log slope taken from the campaign; vertical origin is arbitrary.
        curve(d, [(x, 0.94-0.83*x) for x in xs], ("Log time", "Log X-ray brightness"), mark=-1)
    elif kind == "neuron":
        points = [(0,.15),(.20,.15),(.37,.24),(.46,.91),(.50,.99),
                  (.56,.63),(.65,.24),(.76,.08),(.87,.11),(1,.15)]
        curve(d, points, ("Time", "Illustrative voltage"))
        d.line([(288,147),(363,147)], d.highlight, 3)
        d.text((386,142), "Half-height", 20, d.highlight, "lm")
    elif kind == "breath":
        curve(d, [(i/180, 0.2+0.65*(1-math.cos(i*math.tau/90))/2)
                  for i in range(181)], ("Time", "Illustrative lung volume"))
    else:
        points = [(0,.42),(.13,.42),(.18,.5),(.23,.42),(.31,.42),
                  (.35,.92),(.38,.23),(.43,.42),(.55,.42),(.63,.6),(.72,.42),(1,.42)]
        curve(d, points, ("Time", "Illustrative ECG"))


def symbol(d, kind):
    if kind == "lift":
        for y in [96, 210]:
            d.box((218,y-46,340,y+46), fill=d.grid, outline=d.ink)
            d.line([(279,y-44),(279,y+44)], d.ink, 3)
        d.arrow(388,222,388,83,d.highlight)
        d.text((431,153), "3.5 m", 22, PAPER, "lm")
    elif kind == "pregnancy":
        band(d, ["Week 0", "Week 13", "Week 27", "Week 40"], elapsed=(0,3))
    elif kind == "impact":
        d.line([(82,224),(235,224),(275,255),(357,255),(401,224),(558,224)], d.ink, 5)
        d.dot(240,88,15,d.highlight)
        d.arrow(260,110,316,207,d.highlight)
        for x,y in [(282,182),(364,169),(390,198),(320,156)]:
            d.dot(x,y,5)
    elif kind == "work":
        for i in range(24):
            angle = math.tau*i/24 - math.pi/2
            d.dot(321+100*math.cos(angle),154+100*math.sin(angle),8,
                  d.highlight if i < 8 else d.grid)
        d.text((321,155), "8 of 24", 33)
    elif kind == "life":
        band(d, ["Birth", "20", "40", "60", "79"], elapsed=(0,4))
    elif kind == "cat":
        d.ellipse((201,150,410,242), d.ink, 7)
        d.ellipse((360,115,438,193), d.ink, 7)
        d.line([(368,140),(364,94),(394,120),(427,93),(431,139)], d.highlight, 5)
        d.draw.arc((137,157,242,242),85,270,fill=d.ink,width=7)
    elif kind == "dog":
        d.ellipse((184,136,374,228), d.ink, 7)
        d.ellipse((348,106,430,178), d.ink, 7)
        d.line([(373,110),(388,88),(402,113),(438,137),(465,140),
                (460,173),(412,177)], d.highlight, 6)
        d.line([(204,195),(198,250),(240,250),(250,219)], d.ink, 7)
        d.line([(334,220),(345,251),(390,251),(371,212)], d.ink, 7)
        d.arrow(192,164,143,113)
    else:
        raise ValueError(kind)


def ship(d):
    d.line([(84,223),(554,223)], d.grid, 8)
    d.draw.polygon([(130,184),(520,184),(478,221),(166,221)], fill=d.ink)
    d.box((178,143,455,183), fill=d.grid, outline=d.ink, radius=2)
    d.box((264,111,399,142), fill=d.grid, outline=d.ink, radius=2)
    d.box((308,79,347,112), fill=d.highlight, radius=3)
    for x in range(192,448,19):
        d.dot(x, 161, 3, d.highlight)
    d.text((320,269), "Southampton to New York", 22)


DIAGRAMS = {
    # Family, display-unit divisor, unit label, subject of the illustration, drawing.
    "Planck Time": ("matter", 1, "s", "Light crosses one Planck length",
                    lambda d: band(d, ["Start", "One Planck length"], elapsed=(0,1))),
    "Particle Resonance": ("matter", 1e-24, "ys", "Neutral rho meson", resonance),
    "Nuclear Reaction": ("matter", 1e-18, "as", "Beryllium-8", decay),
    "Electron Orbit": ("matter", 1e-18, "as", "Fixed-nucleus Bohr model",
                       lambda d: disk(d, mode="bohr")),
    "Molecular Vibration": ("matter", 1e-15, "fs", "HCl bond stretch", vibration),
    "Computer Clock Cycle": ("matter", 1e-9, "ns", "Intel Celeron 1019Y",
                             lambda d: square_wave(d, 3, "One cycle")),
    "Light Travel Time (1 meter)": ("matter", 1e-9, "ns", "One-way travel", light_path),
    "Weak Nuclear Decay": ("matter", 1e-9, "ns", "Charged pion at rest", decay),
    "Muon Lifetime": ("matter", 1e-6, "µs", "Positive muon at rest", decay),
    "Neuron Firing": ("living", 0.001, "ms", "Mean spike half-width",
                      lambda d: benchmarks(d, "neuron")),
    "Cinema Frame": ("human", 0.001, "ms", "24 frames per second",
                     lambda d: film(d, "frame")),
    "Human Reaction Time": ("living", 0.001, "ms", "Mean corrected delay",
                            lambda d: band(d, ["Visual cue", "Button press"], elapsed=(0,1))),
    "Blink": ("living", 0.001, "ms", "Full voluntary blink", blink),
    "Musical Beat (120 BPM)": ("human", 1, "s", "120 beats per minute",
                               lambda d: square_wave(d, 4, "Beat interval")),
    "Heartbeat": ("living", 1, "s", "72 beats per minute",
                  lambda d: benchmarks(d, "heart")),
    "Elevator Floor Travel": ("human", 1, "s", "Adjacent hospital floors",
                              lambda d: symbol(d, "lift")),
    "Breathing Cycle": ("living", 1, "s", "15.8 breaths per minute",
                        lambda d: benchmarks(d, "breath")),
    "Microwave Heating Time": ("human", 60, "min", "USDA boiling benchmark",
                               lambda d: appliance(d, False)),
    "Movie Trailer Duration": ("human", 60, "min", "The Martian, 2D trailer",
                               lambda d: film(d, "mars")),
    "Washing Machine Cycle": ("human", 60, "min", "Quick Wash setting",
                              lambda d: appliance(d, True)),
    "Feature Film Duration": ("human", 60, "min", "Jaws theatrical release",
                              lambda d: film(d, "shark")),
    "Universe Scales Website Creation": ("human", 3600, "h", "Elapsed repository time",
                                         lambda d: band(d, ["First commit", "Duration draft"], elapsed=(0,1))),
    "Work Shift Duration": ("human", 3600, "h", "ILO industrial workday",
                            lambda d: symbol(d, "work")),
    "Transatlantic Crossing": ("human", 86400, "d", "Queen Mary 2 itinerary", ship),
    "Week": ("human", 86400, "d", "Conventional week",
             lambda d: band(d, ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])),
    "Gamma-Ray Burst Afterglow": ("space", 1e6, "Ms", "Last X-ray detection",
                                  lambda d: benchmarks(d, "afterglow")),
    "Month": ("human", 86400, "d", "Mean Gregorian month",
              lambda d: calendar(d, 31, {28,29,30})),
    "Human Pregnancy": ("living", 604800, "weeks", "Gestational due date",
                        lambda d: symbol(d, "pregnancy")),
    "Dog Lifetime": ("living", 31557600, "yr", "Median survival in UK study",
                     lambda d: symbol(d, "dog")),
    "Cat Lifetime": ("living", 31557600, "yr", "Life expectancy at birth",
                     lambda d: symbol(d, "cat")),
    "Human Lifetime": ("living", 31557600, "yr", "2024 U.S. life expectancy",
                       lambda d: symbol(d, "life")),
    "Decade": ("human", 31557600, "yr", "10 Julian years",
               lambda d: calendar(d, 10, set(range(10)))),
    "Century": ("human", 31557600, "yr", "10 decades",
                lambda d: band(d, ["Start", "Five decades", "Ten decades"], elapsed=(0,2))),
    "Millennium": ("human", 31557600, "yr", "10 centuries",
                   lambda d: band(d, ["Start", "Five centuries", "Ten centuries"], elapsed=(0,2))),
    "Ice Age Cycle": ("earth", 31557600 * 1000, "kyr", "Late Pleistocene spacing",
                      lambda d: benchmarks(d, "glacial")),
    "Geological Epoch": ("earth", 31557600 * 1e6, "Myr", "Pleistocene epoch",
                         lambda d: band(d, ["2.58 Ma", "0.0117 Ma"], elapsed=(0,1))),
    "Dinosaurs Extinction": ("earth", 31557600 * 1e6, "Myr", "Chicxulub impact",
                             lambda d: symbol(d, "impact")),
    "Galactic Rotation Period": ("space", 31557600 * 1e6, "Myr", "Milky Way at the Sun",
                                 lambda d: disk(d, mode="galaxy")),
    "All Human Hours Ever": ("living", 3600 * 1e15, "quadrillion h", "Through 2022", population_grid),
    "Main Sequence Lifetime": ("space", 31557600 * 1e9, "Gyr", "Solar core hydrogen-burning phase",
                               lambda d: band(d, ["Hydrogen ignites", "Core fuel exhausted"], elapsed=(0,1))),
    "Planetary System Lifetime": ("space", 31557600 * 1e9, "Gyr", "Modeled giant planet loss",
                                  lambda d: disk(d, mode="planet")),
}


def digest(data):
    return sha256(data).hexdigest()


def jpegs(im, full_width):
    original = ImageOps.exif_transpose(im).convert("RGB")
    original.thumbnail((full_width, full_width), Image.Resampling.LANCZOS)
    thumb = original.copy()
    thumb.thumbnail((300, 300), Image.Resampling.LANCZOS)
    outputs = []
    for image, quality in [(original, 92), (thumb, 90)]:
        buffer = BytesIO()
        image.save(buffer, "JPEG", quality=quality, optimize=True, subsampling=0)
        outputs.append(buffer.getvalue())
    return outputs


def media_paths(name):
    file = expected_basename("duration", name) + ".jpg"
    return f"images/{file}", f"images/thumbs/{file}"


def render(item, spec):
    family, divisor, unit, detail, draw = spec
    diagram = Diagram(family)
    draw(diagram)
    value = item["value_base"] / divisor
    # Embedded Pillow font has the micro sign, but limited superscript glyphs.
    if unit == "quadrillion h":
        label = f"{value:.2g}"
    else:
        label = f"{value:,.0f}" if 1000 <= value < 1000000 else f"{value:.3g}"
    return jpegs(diagram.finish(label + " " + unit, detail), SIZE[0])


def photo_output(entry, photo_dir, download):
    if "input_file" in entry:
        data = (ROOT / entry["input_file"]).read_bytes()
    else:
        input_path = photo_dir / Path(entry["file"]).stem
        if download and not input_path.exists():
            request = Request(entry["original_url"], headers={"User-Agent": "Universe Scales image build"})
            with urlopen(request, timeout=30) as response:
                input_path.write_bytes(response.read())
        data = input_path.read_bytes()
    if digest(data) != entry["input_sha256"]:
        raise ValueError(f"Source hash changed for {entry['file']}")
    with Image.open(BytesIO(data)) as im:
        if im.mode in ("RGBA", "LA"):
            canvas = Image.new("RGBA", im.size, "#161d35")
            im = Image.alpha_composite(canvas, im.convert("RGBA")).convert("RGB")
        if "credit_lines" in entry:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((960, 890), Image.Resampling.LANCZOS)
            framed = Image.new("RGB", (960, im.height + 70), "#161d35")
            framed.paste(im, ((960 - im.width) // 2, 0))
            draw = ImageDraw.Draw(framed)
            for i, line in enumerate(entry["credit_lines"]):
                draw.text((14, im.height + 8 + i * 20), line, font=font(17), fill=PAPER)
            im = framed
        return jpegs(im, 960)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify files and recorded hashes.")
    parser.add_argument("--photo-dir", type=Path, help="Staged photo originals, with basenames from the credit catalog.")
    parser.add_argument("--download", action="store_true", help="Fetch missing originals into --photo-dir.")
    args = parser.parse_args()
    if args.download and not args.photo_dir:
        parser.error("--download requires --photo-dir")
    if args.photo_dir:
        args.photo_dir.mkdir(exist_ok=True, parents=True)
    catalog = json.loads(CREDITS.read_text())
    photos = {entry["file"]: entry for entry in catalog["images"] if "input_sha256" in entry}
    entries = []
    for item in json.loads(DATA.read_text()):
        if not item["display_eligible"]:
            continue
        name = item["canonical_name"]
        full, thumb = media_paths(name)
        entry = photos.get(full)
        if entry is not None:
            outputs = photo_output(entry, args.photo_dir, args.download) if args.photo_dir else None
        else:
            outputs = render(item, DIAGRAMS[name])
            entry = {
                "file": full,
                "source": item["source_url"],
                "title": f"{name} diagram",
                "author": "Universe Scales",
                "license": "CC0-1.0",
                "license_url": CC0,
                "changes": "Original diagram for this Duration benchmark. Illustrative geometry and curves.",
            }
        for i, (path, key) in enumerate([(full, "sha256"), (thumb, "thumbnail_sha256")]):
            target = ROOT / path
            if outputs is not None:
                entry[key] = digest(outputs[i])
                if not args.check:
                    target.write_bytes(outputs[i])
            if digest(target.read_bytes()) != entry[key]:
                raise ValueError(f"Stale image: {path}")
        entries.append(entry)
    result = json.dumps({"note": catalog["note"], "images": entries}, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if result != CREDITS.read_text():
            raise ValueError("Stale Duration image credit catalog")
    else:
        CREDITS.write_text(result)
    print(f"Verified {len(entries)} Duration images and {len(entries)} thumbnails.")


if __name__ == "__main__":
    main()
