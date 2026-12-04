#!/usr/bin/env python3
"""Build the November 30 catalog image additions and their 300 px thumbnails.

Normal builds use hash-pinned photos in the cache, downloading any missing inputs.
--check runs offline, rebuilding the original diagrams and verifying photo hashes.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import re
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont, ImageOps
import yaml

ROOT = Path(__file__).resolve().parents[1]
INTER = ROOT / "scripts" / "assets" / "new_item_images" / "Inter-subset.ttf"
SIZE = (800, 500)
THUMB = (300, 188)
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
PAIR_COUNTS = {
    "absorbed-dose": 2,
    "agricultural-density": 5,
    "angle": 6,
    "charge": 3,
    "correlation": 2,
    "disease-rarity": 2,
    "event-rate": 7,
    "flops": 4,
    "historical-time": 8,
    "jerk": 12,
    "odor-concentration": 2,
    "population-density": 8,
    "specific-heat": 2,
}

PAPER = "#13222c"
PANEL = "#1b303c"
GRID = "#38505b"
WHITE = "#f3f4ec"
MUTED = "#b1c6ce"
MINT = "#88e0c3"
GOLD = "#ffc681"
BLUE = "#a3c8ff"
PINK = "#f59e9d"


@lru_cache
def font(size):
    return ImageFont.truetype(INTER, size)


def image_stem(dimension, name):
    def sanitize(value):
        return re.sub(r"[-\s]+", "_", re.sub(r"[^\w\s-]", "", value, flags=re.ASCII)).lower()

    return f"{sanitize(dimension)}_{sanitize(name)}"


class Diagram:
    def __init__(self, title, value, caption):
        self.image = Image.new("RGB", SIZE, PAPER)
        self.pen = ImageDraw.Draw(self.image)
        self.text(36, 39, title, 31, WHITE, "lm", max_width=728)
        self.line([(36, 75), (764, 75)], GRID, 2)
        self.line([(36, 384), (764, 384)], GRID, 2)
        self.text(36, 420, value, 42, MINT, "lm", max_width=728)
        self.text(36, 466, caption, 24, MUTED, "lm", max_width=728)

    def text(self, x, y, label, size=24, color=WHITE, anchor="mm", max_width=None):
        while max_width and self.pen.textlength(label, font=font(size)) > max_width:
            size -= 1
        self.pen.text((x, y), label, font=font(size), fill=color, anchor=anchor)

    def line(self, points, color=MINT, width=4):
        self.pen.line(points, fill=color, width=width, joint="curve")

    def dot(self, x, y, radius, color=MINT, outline=None):
        self.pen.ellipse((x - radius, y - radius, x + radius, y + radius),
                         fill=color, outline=outline, width=3)

    def box(self, x, y, w, h, fill=PANEL, outline=GRID):
        self.pen.rounded_rectangle((x, y, x + w, y + h), radius=10,
                                   fill=fill, outline=outline, width=2)

    def arrow(self, start, end, color=MINT, width=4):
        self.line([start, end], color, width)
        angle = math.atan2(end[1] - start[1], end[0] - start[0])
        wings = [
            (end[0] - 15 * math.cos(angle + offset), end[1] - 15 * math.sin(angle + offset))
            for offset in (-0.52, 0.52)
        ]
        self.pen.polygon([end, *wings], fill=color)

    def arc(self, x, y, r, start, end, color=GOLD, width=5):
        self.pen.arc((x-r, y-r, x+r, y+r), start, end, fill=color, width=width)


def expression(d, left, right, operator, left_tag, right_tag):
    for x, value, tag in [(48, left, left_tag), (443, right, right_tag)]:
        d.box(x, 137, 309, 166)
        d.text(x + 154, 199, value, 41, MINT, max_width=285)
        d.text(x + 154, 258, tag, 25, WHITE, max_width=285)
    d.text(400, 216, operator, 43, GOLD)


def series(d, x_values, y_values, x_label, y_label, x_text=None, y_text=None):
    """Connect the explicitly labeled samples, leaving room for point labels."""
    xs = [177 + 478 * (x - min(x_values)) / (max(x_values) - min(x_values)) for x in x_values]
    ys = [292 - 121 * (y - min(y_values)) / (max(y_values) - min(y_values)) for y in y_values]
    d.text(400, 103, y_label, 24, MUTED)
    d.line([(104, 141), (104, 323), (705, 323)], GRID, 3)
    d.line(list(zip(xs, ys, strict=True)))
    for x, y, x_num, y_num in zip(xs, ys, x_text or x_values, y_text or y_values, strict=True):
        d.line([(x, 320), (x, 330)], MUTED, 2)
        d.dot(x, y, 8, GOLD)
        d.text(x, y - 23, str(y_num), 26)
        d.text(x, 346, str(x_num), 23, MUTED)
    d.text(743, 346, x_label, 20, MUTED, "rm")


def waveform(d, period, unit, mode):
    left, right = 92, 708
    center = 208
    d.line([(left, center), (right, center)], GRID, 2)
    cycles = 6 if mode == "samples" else 2
    d.line([(x, center - 60 * math.cos(math.tau * cycles * (x-left) / (right-left)))
            for x in range(left, right+1)], BLUE, 4)
    if mode == "samples":
        step = (right-left) / 32
        for i in range(33):
            x = left + i * step
            y = center - 60 * math.cos(math.tau * cycles * i/32)
            d.line([(x, center), (x, y)], GRID, 2)
            d.dot(x, y, 5, GOLD)
        a, b = left + 15 * step, left + 16 * step
    else:
        a, b = left, (left + right) / 2
    d.line([(a, 290), (a, 309), (b, 309), (b, 290)], MINT, 3)
    d.text((a + b) / 2, 341, period + " " + unit, 26)


def directions(d, kind):
    if kind == "west":
        x, y = 400, 232
        d.dot(x, y, 107, None, GRID)
        for label, dx, dy in [("N", 0, -131), ("E", 131, 0), ("S", 0, 131), ("W", -131, 0)]:
            d.text(x+dx, y+dy, label, 26)
        d.arc(x, y, 76, 270, 540)
        d.pen.polygon([(x-76, y+1), (x-85, y+20), (x-67, y+20)], fill=GOLD)
        d.arrow((x, y), (x-109, y))
        d.dot(x, y, 6, WHITE)
    elif kind == "golden":
        x, y = 320, 231
        d.dot(x, y, 132, None, GRID)
        for i in range(150, 0, -1):
            angle = math.tau * i / ((1 + math.sqrt(5)) / 2)**2
            r = 10 * math.sqrt(i)
            d.dot(x + r * math.cos(angle), y - r * math.sin(angle), 3, MINT)
        for angle in (0, math.tau / ((1 + math.sqrt(5)) / 2)**2):
            d.line([(x, y), (x + 136 * math.cos(angle), y - 136 * math.sin(angle))], GOLD, 3)
        d.arc(x, y, 47, -137.5, 0)
        d.text(556, 195, "One turn", 29)
        d.text(556, 249, "÷ φ²", 42, GOLD)
    elif kind == "aberration":
        observer = (402, 312)
        d.line([observer, (402, 122)], BLUE, 3)
        d.line([observer, (509, 122)], GOLD, 4)
        d.arc(*observer, 72, 270, 300)
        d.dot(402, 122, 8, BLUE)
        d.dot(509, 122, 8, GOLD)
        d.text(379, 124, "True direction", 24, BLUE, "rm")
        d.text(532, 124, "Apparent", 24, GOLD, "lm")
        d.dot(*observer, 12, WHITE)
        d.arrow((428, 312), (615, 312))
        d.text(532, 348, "Earth’s motion", 24, MUTED)
    elif kind == "moon":
        earth, moon, observer = (175, 257), (638, 257), (194, 164)
        d.dot(*earth, 95, "#234b60", BLUE)
        d.line([earth, moon], BLUE, 3)
        d.line([observer, moon], GOLD, 4)
        d.line([earth, observer], GRID, 2)
        d.arc(*moon, 115, 180, 192)
        d.dot(*observer, 7, GOLD)
        d.dot(*moon, 16, WHITE)
        d.text(83, 133, "Observer", 24)
        d.text(175, 273, "Earth", 25)
        d.text(638, 305, "Moon", 25)
        d.text(488, 192, "Parallax", 24, GOLD)
    else:
        star, sun = (400, 118), (400, 317)
        d.pen.ellipse((195, 292, 605, 342), outline=GRID, width=3)
        d.line([star, sun], BLUE, 3)
        for x in (217, 583):
            d.line([star, (x, 329)], MINT, 3)
            d.dot(x, 329, 8, MINT)
        d.dot(*sun, 12, GOLD)
        d.dot(*star, 9, WHITE)
        d.arc(*star, 66, 48, 90)
        d.text(424, 118, "Proxima Centauri", 24, WHITE, "lm")
        d.text(520, 189, "Annual parallax", 24, GOLD, "lm")
        d.text(401, 361, "Earth, two orbital positions", 23, MUTED)


def charge(d, kind):
    if kind == "uranium":
        for index in range(92):
            col, row = index % 16, index // 16
            d.dot(108 + 25 * col, 150 + 29 * row, 8, GOLD)
        d.text(646, 198, "92", 60, GOLD)
        d.text(646, 251, "protons", 25)
        d.text(400, 346, "Each dot counts one positive elementary charge", 23, MUTED)
        return
    if kind == "toner":
        points = [(400 + (86 + 7 * math.sin(i * 1.7)) * math.cos(i * math.tau / 28),
                   224 + (75 + 9 * math.sin(i * 1.7)) * math.sin(i * math.tau / 28))
                  for i in range(28)]
        d.pen.polygon(points, fill="#354756", outline=BLUE, width=4)
        sign = "−"
    else:
        d.pen.ellipse((283, 159, 517, 285), fill="#224c64", outline=BLUE, width=5)
        d.arc(400, 238, 92, 208, 281, BLUE, 2)
        sign = "+ / −"
    for x, y in [(263, 135), (400, 122), (542, 151), (248, 278), (554, 270)]:
        d.text(x, y, sign, 29, GOLD)
    d.text(400, 346, "Charge on one particle" if kind == "toner" else "Charge on one raindrop", 25, MUTED)


# Transcription of Anscombe (1973), page 19. The fourth series has its own x values.
ANS_X = (10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5)
ANS_Y = (
    (8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68),
    (9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74),
    (7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73),
    (6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89),
)


def anscombe(d):
    for i, ys in enumerate(ANS_Y):
        xs = ANS_X if i < 3 else (8,) * 7 + (19,) + (8,) * 3
        x0, y0 = (89 + 354 * (i % 2), 103 + 135 * (i // 2))
        d.box(x0, y0, 265, 122)
        pos = lambda x, y: (x0 + 36 + 11 * x, y0 + 103 - 6.7 * y)
        d.line([pos(0, 0), pos(20, 0)], GRID, 2)
        d.line([pos(0, 0), pos(0, 13)], GRID, 2)
        d.line([pos(0, 3), pos(19, 12.5)], GRID, 2)
        for x, y in zip(xs, ys, strict=True):
            d.dot(*pos(x, y), 4.5, GOLD)
        d.text(x0 + 24, y0 + 22, ("I", "II", "III", "IV")[i], 18, MUTED)


def odor(d, threshold):
    # Shared log scale for the two study thresholds.
    x0, x1, y = 94, 706, 225
    d.line([(x0, y), (x1, y)], GRID, 5)
    for i, tick in enumerate(("0.1", "1", "10", "100", "1,000", "10,000")):
        x = x0 + (x1-x0) * i/5
        d.line([(x, y-10), (x, y+10)], BLUE, 3)
        d.text(x, y+42, tick, 23)
    marker = x0 + (x1-x0) * (math.log10(threshold) + 1) / 5
    d.arrow((marker, 143), (marker, y-16), GOLD)
    d.text(400, 328, "Vapor in air, parts per million by volume", 26, MUTED)


def heat(d, molecule):
    d.box(84, 139, 240, 174)
    d.box(476, 139, 240, 174)
    for x, temp in [(204, "25 °C"), (596, "26 °C")]:
        d.dot(x-19 if molecule == "D₂" else x, 205, 25, BLUE)
        if molecule == "D₂":
            d.dot(x+19, 205, 25, MINT)
        d.text(x, 205, molecule, 19, PAPER)
        d.text(x, 267, temp, 31)
    d.arrow((346, 227), (452, 227), GOLD)
    d.text(399, 194, "Heat", 24, GOLD)


def ice_history(d, kind):
    if kind == "sturtian":
        d.dot(249, 231, 110, "#286271", BLUE)
        d.line([(139, 231), (359, 231)], MUTED, 2)
        d.pen.polygon([(157, 226), (187, 224), (206, 186), (241, 215), (280, 205),
                       (308, 222), (322, 243), (274, 261), (222, 251), (184, 244)],
                      fill="#e0eced")
        d.text(249, 358, "Low-latitude ice", 24)
        d.box(467, 143, 205, 151, "#344957")
        d.pen.rectangle((468, 202, 670, 222), fill=GOLD)
        d.text(570, 344, "Dated ash layer", 24)
    elif kind == "wonderwerk":
        d.pen.polygon([(64, 313), (64, 185), (145, 116), (685, 116), (738, 170),
                       (738, 313), (589, 313), (591, 214), (520, 177), (192, 177),
                       (138, 226), (138, 313)], fill="#3f4240")
        for y, color in [(277, "#614b40"), (301, "#4d4741"), (330, "#2e3c45")]:
            d.pen.rectangle((138, y, 722, y+18), fill=color)
        for x, y in [(286, 302), (301, 309), (315, 301), (353, 311), (371, 303), (394, 307)]:
            d.dot(x, y, 4, GOLD)
        d.text(352, 226, "Burned bone and plant ash", 27)
        d.arrow((351, 253), (351, 298), GOLD)
    else:
        # One annotated basin section. All depths and shoreline positions are illustrative.
        d.pen.polygon([(54, 224), (150, 179), (237, 244), (316, 291), (589, 291),
                       (672, 231), (746, 196), (746, 345), (54, 345)], fill="#51453e")
        d.pen.polygon([(226, 232), (670, 232), (589, 291), (316, 291)],
                      fill="#2a5a76")
        d.line([(278, 269), (316, 291), (589, 291), (620, 269)], GOLD, 7)
        d.text(458, 211, "Mediterranean basin", 27)
        d.text(455, 324, "Evaporite deposits", 24, GOLD)


def orbit(d, kind):
    if kind == "one-year":
        cx, cy = 400, 227
        r = 92
        d.arc(cx, cy, r, 0, 360, GRID, 4)
        for label, x, y, alignment in [
            ("Mar equinox", 521, 227, "lm"), ("Jun solstice", 400, 349, "mm"),
            ("Sep equinox", 279, 227, "rm"), ("Dec solstice", 400, 105, "mm"),
        ]:
            d.text(x, y, label, 24, MUTED, alignment)
        for x, y in [(cx+r, cy), (cx, cy+r), (cx-r, cy), (cx, cy-r)]:
            d.dot(x, y, 8, BLUE)
        d.dot(cx, cy, 25, GOLD)
        d.arrow((487, 255), (468, 289), BLUE)
    else:
        d.dot(394, 235, 102, "#255676", BLUE)
        d.pen.ellipse((288, 211, 500, 259), outline=MINT, width=3)
        d.arrow((419, 212), (377, 212), MINT)
        d.dot(497, 235, 8, WHITE)
        d.arrow((493, 235), (397, 235), GOLD)
        d.arrow((498, 239), (498, 293), MINT)
        d.text(199, 219, "Equator", 24, BLUE)
        d.text(569, 210, "Acceleration", 24, GOLD, "lm")
        d.text(569, 275, "Jerk", 24, MINT, "lm")


def lane_change(d):
    for y in (154, 229, 304):
        d.line([(88, y), (712, y)], GRID, 3)
    for x in range(88, 692, 52):
        d.line([(x, 229), (x+28, 229)], MUTED, 3)
    points = [(x, 267 - 76 * (1 + math.tanh((x-400)/86)) / 2) for x in range(108, 695)]
    d.arrow(points[-22], points[-1])
    d.line(points, MINT, 5)
    d.arrow((400, 257), (400, 179), GOLD)
    d.text(400, 342, "Lateral acceleration changes during the maneuver", 24, MUTED)


def ramp(d):
    d.line([(142, 138), (142, 313), (694, 313)], GRID, 3)
    d.line([(164, 282), (307, 282), (543, 166), (675, 166)], MINT, 5)
    d.line([(307, 282), (543, 282), (543, 166)], GOLD, 2)
    d.text(432, 248, "Slope = jerk", 28, GOLD)
    d.text(142, 107, "Planned vertical acceleration", 24, MUTED, "lm")
    d.text(690, 343, "Time", 22, MUTED, "rm")


def rutford(d):
    # Fit one harmonic. Use a centered y axis because the mean flow is outside the benchmark.
    waveform(d, "14.77", "days", "harmonic")
    d.text(400, 107, "Variation in downstream ice velocity", 25, MUTED)
    d.text(704, 294, "Time", 21, MUTED, "rm")


def laser(d):
    d.box(75, 166, 234, 119)
    d.text(184, 206, "He-Ne", 40, GOLD)
    d.text(184, 253, "0.8 mW output", 23)
    d.line([(308, 222), (713, 222)], PINK, 6)
    for x in (365, 446, 527, 608, 689):
        d.dot(x, 222, 7, WHITE)
    d.text(520, 176, "632.8 nm", 32, PINK)
    d.text(520, 280, "Continuous output", 25, MUTED)


def ethernet(d):
    d.arrow((105, 231), (695, 231), MINT, 6)
    for x, digit in zip(range(145, 682, 71), "10110010", strict=True):
        d.box(x-23, 206, 46, 50)
        d.text(x, 230, digit, 33)
    d.text(400, 152, "One direction at the MAC interface", 28)
    d.text(400, 304, "Illustrative bit stream", 25, MUTED)


def teraflop(d):
    d.line([(102, 263), (698, 263)], GRID, 3)
    for x, label in [(102, "0"), (599, "1 TFLOP/s")]:
        d.line([(x, 253), (x, 273)], MUTED, 3)
        d.text(x, 303, label, 29)
    d.box(102, 166, 530, 58, "#306058", MINT)
    d.line([(599, 145), (599, 250)], GOLD, 3)
    d.text(599, 119, "Teraflop threshold", 26, GOLD)
    d.text(122, 195, "June 1997 Linpack", 30, WHITE, "lm")


def sampling(d):
    waveform(d, "20.8", "µs per sample", "samples")


# Titles are shortened for the artwork. The dictionary keys are the exact displayed names.
ART = {
    "absorbed-dose": {
        "REFLECT research flight silicon dose": (
            "REFLECT flight", "≈2.7 µGy", "Estimated dose in the Airdos T4 silicon detector",
            expression, "1.8 µGy/h", "≈1.5 h", "×", "Measured cruise rate", "Time at cruise",
        ),
        "Rice-seed irradiation experiment": (
            "Rice-seed irradiation", "389 Gy", "Verified dose for the highest-dose group",
            expression, "Gamma rays", "Dried seeds", "→", "Experimental exposure", "Nipponbare rice",
        ),
    },
    "agricultural-density": {
        "Ecuador": ("Ecuador", "299 workers/km²", "2024 ratio per square kilometer of arable land",
                    expression, "2.782 million", "9,294 km²", "÷", "Agricultural-sector workers", "Arable land"),
        "Singapore": ("Singapore", "607 workers/km²", "2024 ratio per square kilometer of arable land",
                      expression, "3,397", "5.60 km²", "÷", "Agricultural-sector workers", "Arable land"),
    },
    "angle": {
        "Annual aberration of starlight": (
            "Annual aberration", "≈20.5 arcsec", "Reference amplitude. Angle exaggerated.",
            directions, "aberration",
        ),
        "Due west bearing": ("Due west bearing", "270°", "Clockwise from true north", directions, "west"),
        "Golden angle": ("Golden angle", "≈137.5°", "Successive points follow the same angular step",
                         directions, "golden"),
        "Moon horizontal parallax": (
            "Moon horizontal parallax", "≈0.95°", "At the mean orbital distance. Angle exaggerated.",
            directions, "moon",
        ),
        "Proxima Centauri annual parallax": (
            "Proxima Centauri parallax", "0.7687 arcsec", "One-AU baseline. Angle exaggerated.",
            directions, "proxima",
        ),
    },
    "charge": {
        "Laser printer toner grain charge": (
            "Laser printer toner", "−2.22 fC", "Mean signed particle charge in Sample A", charge, "toner",
        ),
        "Thunderstorm raindrop charge": (
            "Thunderstorm raindrop", "≈10 pC", "Typical charge magnitude in the storm-flight sample",
            charge, "raindrop",
        ),
        "Uranium nucleus charge": ("Bare uranium nucleus", "+1.474 × 10⁻¹⁷ C", "Charge is 92 times +e",
                                   charge, "uranium"),
    },
    "correlation": {
        "Anscombe’s quartet": ("Anscombe’s quartet", "r ≈ +0.816", "Common axes and almost identical Pearson r",
                               anscombe),
        "Celsius and Fahrenheit readings": (
            "Celsius and Fahrenheit", "r = +1", "Exact conversion preserves a straight line",
            series, (-40, 0, 40), (-40, 32, 104), "°C", "Fahrenheit (°F)",
        ),
    },
    "disease-rarity": {
        "Idiopathic pulmonary arterial hypertension, Scotland (2005)": (
            "Idiopathic pulmonary arterial hypertension", "9 per million", "Prevalence in Scotland at end of 2005",
            expression, "9 living cases", "1 million", "÷", "Rate numerator", "Residents",
        ),
        "Sickle cell disease at birth, 11 U.S. states (2016–2020)": (
            "Sickle cell disease at birth", "4.83 per 10,000", "11 U.S. states, 2016–2020",
            expression, "3,305", "6,846,827", "÷", "Newborn cases", "Live births",
        ),
    },
    "event-rate": {
        "800-gigabit Ethernet bits": ("800-gigabit Ethernet", "800 billion bits/s", "Rated MAC throughput",
                                      ethernet),
        "Broadcast audio samples": (
            "Broadcast audio sampling", "48,000 samples/s", "Rate for one channel. Example waveform.",
            sampling,
        ),
        "Photons from a red helium-neon laser": (
            "Red helium-neon laser", "≈2.55 × 10¹⁵ photons/s", "Nominal power divided by energy per photon",
            laser,
        ),
        "Principal lunar tide": (
            "Principal lunar tide", "12 h 25 min per cycle", "M₂ harmonic alone. Local tides combine many components.",
            waveform, "12.42", "hours", "harmonic",
        ),
    },
    "flops": {
        "ASCI Red": ("ASCI Red", "1.068 TFLOP/s", "First Linpack result above a trillion operations per second",
                     teraflop),
    },
    "historical-time": {
        "Fire at Wonderwerk Cave": (
            "Fire at Wonderwerk Cave", "≈1 million years ago", "Traces preserved within Acheulean sediments",
            ice_history, "wonderwerk",
        ),
        "Messinian salinity crisis begins": (
            "Messinian salinity crisis", "≈5.96 million years ago", "Onset of evaporite deposition. Schematic section.",
            ice_history, "messinian",
        ),
        "One year ago": ("One year ago", "365.25 days", "Nominal Julian year, about one seasonal cycle",
                          orbit, "one-year"),
        "Sturtian Snowball Earth": (
            "Sturtian Snowball Earth", "≈716.5 million years ago", "Age of an ash layer within glacial deposits",
            ice_history, "sturtian",
        ),
    },
    "jerk": {
        "Apollo 11 first-stage cutoff": (
            "Apollo 11 first-stage cutoff", "≈80 m/s³", "Mean longitudinal jerk magnitude across half a second",
            series, (161.75, 162.25), (3.7, -0.2), "s", "Approx. command module readings (g)",
        ),
        "AtmosFear drop-tower release": (
            "AtmosFear drop-tower release", "≈30 m/s³", "Mean vertical jerk magnitude during release",
            series, (117.8, 118.1), (1.0, 0.1), "s", "Approx. gondola readings (g)",
        ),
        "Car crossing a pothole": (
            "Car crossing a pothole", "≈24 m/s³", "Mean jerk magnitude on the rising edge",
            series, (0.95, 1.15), (4.5, 9.3), "s", "Approx. phone Z-axis readings (m/s²)",
        ),
        "Car lane change on a test track": (
            "Test-track lane change", "40 m/s³", "Mean peak lateral jerk at 50 km/h",
            lane_change,
        ),
        "Drone climb jerk limit": (
            "Drone climb jerk limit", "8 m/s³", "PX4 v1.15 default for the jerk-limited manual position mode",
            ramp,
        ),
        "Earth rotation at the equator": (
            "Earth rotation at the equator", "≈2.47 × 10⁻⁶ m/s³", "Direction changes in a nonrotating frame",
            orbit, "earth",
        ),
        "Hospital bed backrest lifting": (
            "Hospital bed backrest lifting", "≈0.0003 m/s³", "Jerk estimate at the tip from a 16-second window",
            series, (16, 24, 32), (2.7, 3.1, 4.5), "s", "Approx. backrest angular speed (°/s)",
        ),
        "Manual wheelchair braking test": (
            "Manual wheelchair braking", "≈11 m/s³", "Jerk magnitude from changes in velocity slope",
            series, (0.25, 0.50, 0.75), (2.03, 1.86, 0.98), "s", "Approx. horizontal velocity (m/s)",
            ("0.25", "0.50", "0.75"),
        ),
        "Rutford Ice Stream tidal jerk": (
            "Rutford Ice Stream tidal jerk", "≈1.59 × 10⁻¹⁷ m/s³", "Jerk amplitude for the fortnightly harmonic alone",
            rutford,
        ),
        "Shadowboxing wrist jerk": (
            "Shadowboxing wrist jerk", "≈700 m/s³", "Mean jerk magnitude over the start of one noncontact trial",
            series, (0.100, 0.160), (1.585, 5.8), "s", "Approx. wrist accelerometer readings (g)",
            ("0.100", "0.160"),
        ),
    },
    "odor-concentration": {
        "Ethanol": ("Ethanol vapor", "0.52 ppm", "Detection threshold in the triangle odor bag study", odor, 0.52),
        "Propane": ("Propane gas", "1,500 ppm", "Detection threshold for the tested sample", odor, 1500),
    },
    "specific-heat": {
        "Deuterium": ("Molecular deuterium", "≈7,250 J/(kg K)", "Heat per kilogram per degree near 25 °C, at 1 atm",
                      heat, "D₂"),
        "Xenon": ("Xenon gas", "≈160 J/(kg K)", "Heat per kilogram per degree near 25 °C, at 1 atm",
                  heat, "Xe"),
    },
}


def digest(data):
    return sha256(data).hexdigest()


def jpeg(image, quality, subsampling):
    buffer = BytesIO()
    image.save(buffer, "JPEG", quality=quality, optimize=True, subsampling=subsampling)
    return buffer.getvalue()


def encode_pair(image, subsampling=0):
    thumb = image.resize(THUMB, Image.Resampling.LANCZOS)
    return jpeg(image, 87, subsampling), jpeg(thumb, 82, subsampling)


def read_photo(entry, cache):
    path = cache / entry["input_sha256"]
    if path.exists():
        data = path.read_bytes()
    else:
        request = Request(entry["download_url"], headers={"User-Agent": "UniverseScales/1.0 (catalog images)"})
        with urlopen(request, timeout=45) as response:
            data = response.read()
    if digest(data) != entry["input_sha256"]:
        raise ValueError(f"Unexpected source hash for {entry['file']}")
    if not path.exists():
        path.write_bytes(data)
    with Image.open(BytesIO(data)) as image:
        image = ImageOps.exif_transpose(image).convert("RGB")
        if "crop" in entry:
            image = image.crop(tuple(round(n * length) for n, length in zip(
                entry["crop"], image.size * 2, strict=True
            )))
        if entry.get("contain"):
            image = ImageOps.pad(image, SIZE, Image.Resampling.LANCZOS, color=entry.get("matte", PAPER))
        else:
            image = ImageOps.fit(image, SIZE, Image.Resampling.LANCZOS,
                                 centering=tuple(entry.get("centering", (0.5, 0.5))))
    if "credit_overlay" in entry:
        ImageDraw.Draw(image).text(
            (780, 480), entry["credit_overlay"], font=font(25), anchor="rs",
            fill=WHITE, stroke_width=2, stroke_fill="#121212",
        )
    return image


def read_catalog(dimension):
    document = yaml.safe_load((ROOT / "data" / f"{dimension}.yaml").read_text())
    return {
        entry["name"]: entry for entry in document["items"]
        if entry["display_status"] == "display"
    }


def sync_file(path, data, check):
    if check:
        if path.read_bytes() != data:
            raise ValueError(f"Stale file: {path.relative_to(ROOT)}")
    else:
        path.write_bytes(data)


def build_dimension(dimension, cache, check):
    catalog = read_catalog(dimension)
    credit_path = ROOT / "images" / "credits" / f"{dimension}.json"
    credit_by_file = {}
    if credit_path.exists():
        entries = json.loads(credit_path.read_text())["images"]
        credit_by_file = {entry["file"]: entry for entry in entries if "input_sha256" in entry}
        if len(credit_by_file) != sum("input_sha256" in entry for entry in entries):
            raise ValueError(f"Duplicate imported image credit in {credit_path}")

    for name, (title, value, caption, draw, *args) in ART.get(dimension, {}).items():
        file = f"images/{image_stem(dimension, name)}.jpg"
        if file in credit_by_file:
            raise ValueError(f"Both photo and diagram defined for {name}")
        credit_by_file[file] = {
            "file": file,
            "item": name,
            "source": catalog[name]["facts"]["source_trace"]["source_url"],
            "title": f"{title} diagram",
            "author": "Universe Scales",
            "license": "CC0-1.0",
            "license_url": CC0,
            "changes": "Original illustration of the catalog observation.",
        }

    if len(credit_by_file) != PAIR_COUNTS[dimension]:
        raise ValueError(f"Expected {PAIR_COUNTS[dimension]} image pairs for {dimension}")

    for file, entry in sorted(credit_by_file.items()):
        name = entry["item"]
        if name not in catalog or file != f"images/{image_stem(dimension, name)}.jpg":
            raise ValueError(f"Image does not resolve to a displayed item: {file}")
        full = ROOT / file
        thumb = ROOT / "images" / "thumbs" / full.name

        if "input_sha256" in entry:
            if check:
                original, thumbnail = full.read_bytes(), thumb.read_bytes()
                if (digest(original), digest(thumbnail)) != (entry["sha256"], entry["thumbnail_sha256"]):
                    raise ValueError(f"Stale imported image: {file}")
            else:
                original, thumbnail = encode_pair(read_photo(entry, cache), subsampling=2)
        else:
            title, value, caption, draw, *args = ART[dimension][name]
            diagram = Diagram(title, value, caption)
            draw(diagram, *args)
            original, thumbnail = encode_pair(diagram.image)

        sync_file(full, original, check)
        sync_file(thumb, thumbnail, check)
        entry["sha256"] = digest(original)
        entry["thumbnail_sha256"] = digest(thumbnail)

    manifest = {
        "note": "Image and thumbnail credits for the November 30 catalog additions.",
        "images": [entry for _, entry in sorted(credit_by_file.items())],
    }
    sync_file(credit_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode(), check)
    return len(credit_by_file)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--cache", type=Path, default=Path("/tmp/universe-scales-new-item-inputs"))
    args = parser.parse_args()
    if not args.check:
        args.cache.mkdir(parents=True, exist_ok=True)
    count = sum(build_dimension(dimension, args.cache, args.check) for dimension in PAIR_COUNTS)
    print(f"{'Checked' if args.check else 'Built'} {count} catalog image pairs.")


if __name__ == "__main__":
    main()
