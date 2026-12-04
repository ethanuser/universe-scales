#!/usr/bin/env python3
"""Render Information Rate illustrations and verify image pairs and provenance."""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont, ImageOps

from check_images import expected_basename

ROOT = Path(__file__).resolve().parents[1]
SLUG = "information-rate"
CREDITS = ROOT / "images/credits/information-rate.json"
SIZE = (800, 500)
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"

# Each specification names the graphic, its caption and the labels drawn inside it.
# Repeated paths show parallel lanes only where the diagram explicitly labels them.
ART = {
    "gps-ca-navigation-message": ("radio", "Legacy navigation data", "GPS satellite", "L1 C/A", "Receiver"),
    "bell-103-modem": ("phone", "Full duplex over a phone line", "Binary tone pairs", "Separate bands"),
    "nanopore-sequencing-pore": ("pore", "Two-bit sequence equivalent", "One active pore"),
    "bell-212a-modem": ("phone", "Fast mode per direction", "1,200 bit/s mode", "300 bit/s fallback"),
    "dna-replication-fork": ("fork", "Two-bit sequence equivalent", "One copying fork"),
    "v22bis-modem": ("phone", "Full duplex over a phone line", "600 symbols/s", "4 bits per symbol"),
    "group-3-fax-modem": ("paper", "V.29 page-image data", "Page", "Compressed image"),
    "gsm-full-rate-codec": ("media", "Voice encoder output", "20 ms of speech", "260 bits"),
    "midi-din-link": ("frame", "Serial wire rate", "One MIDI byte", (("Start", 1), ("Data", 8), ("Stop", 1))),
    "v34-modem": ("phone", "Optional maximum per direction", "Line probe", "Voice band"),
    "v90-modem": ("link", "Maximum downstream rate", "Digital network", "56 kbit/s down", "Modem", 1),
    "isdn-b-channel": ("frame", "One bearer channel", "Basic-rate ISDN channels", (("B1", 4), ("B2", 4), ("D", 1))),
    "bluetooth-1-2-payload": ("bluetooth", "Asymmetric forward payload"),
    "compact-disc-audio": ("disc", "Uncompressed stereo", "CD audio", "16 bits x 2 channels", "44.1 kHz"),
    "usb-low-speed": ("link", "Wire rate", "Host", "Low-speed bus", "Mouse", 1),
    "t1-line": ("frame", "Framed DS1 line rate", "One 193-bit frame", (("", 1), ("24 x 8-bit channels", 192)),
                ((0, "1 framing bit"),)),
    "e1-line": ("frame", "Framed E1 line rate", "32 slots in one telephone frame",
                (("", 1), ("15 voice slots", 15), ("", 1), ("15 voice slots", 15)),
                ((0, "Slot 0: frame alignment"), (2, "Slot 16: call signaling"))),
    "adsl-connection": ("phone", "SureConnect 9001 downstream", "Voice band", "Data at higher frequencies"),
    "dvd-video-stream": ("disc", "Combined playback ceiling", "DVD-Video", "Picture, audio", "and subtitles"),
    "80211b-wifi": ("radio", "Peak radio data rate", "Access point", "2.4 GHz", "Wi-Fi device"),
    "usb-full-speed": ("link", "Wire rate", "Host", "1 ms frames", "Audio device", 1),
    "blu-ray-disc": ("disc", "Reference transfer speed", "Blu-ray", "BD-R and BD-RE", "1x data transfer"),
    "fast-ethernet": ("ethernet", "Ethernet MAC rate per direction", "100BASE-TX", 1),
    "usb-high-speed": ("link", "Wire rate", "Host", "High-speed bus", "Drive", 1),
    "gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "1000BASE-T", 4),
    "sata-i": ("link", "Coded wire rate per direction", "Host", "SATA 1.5G", "Drive", 1),
    "2-5-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "2.5GBASE-T", 4),
    "sata-ii": ("link", "Coded wire rate per direction", "Host", "SATA 3G", "Drive", 1),
    "hdmi-1-0": ("display", "Coded link rate", "3 x 1.65 Gbit/s", "Display", 3),
    "5-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "5GBASE-T", 4),
    "usb-3-0-superspeed": ("link", "Coded wire rate per direction", "Host", "1 SuperSpeed lane", "Device", 1),
    "sata-iii": ("link", "Coded wire rate per direction", "Host", "SATA 6G", "Drive", 1),
    "80211ac-wifi": ("radio", "Single-link peak radio rate", "8 streams", "160 MHz", "Wi-Fi 5"),
    "10-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "10GBASE-SR", 1),
    "usb-3-1-gen-2": ("link", "Coded wire rate per direction", "Host", "1 x 10 Gbit/s", "Device", 1),
    "hdmi-2-0": ("display", "Coded link rate", "3 x 6 Gbit/s", "Display", 3),
    "usb-3-2-gen-2x2": ("link", "Coded wire rate per direction", "Host", "2 x 10 Gbit/s", "Device", 2),
    "displayport-1-2": ("display", "Coded link rate", "4 x 5.4 Gbit/s", "Display", 4),
    "25-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "25GBASE-SR", 1),
    "40-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "40GBASE-SR4", 4),
    "thunderbolt-3": ("link", "Bonded rate per direction", "Computer", "2 x 20 Gbit/s", "Dock", 2),
    "wifi-7": ("radio", "Single-link peak radio rate", "8 streams", "320 MHz", "Wi-Fi 7"),
    "hdmi-2-1": ("display", "Coded link rate", "4 x 12 Gbit/s", "Display", 4),
    "50-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "50GBASE-SR", 1),
    "displayport-2-1": ("display", "Coded link rate", "4 x 20 Gbit/s", "Display", 4),
    "100-gigabit-ethernet": ("wavelengths", "Ethernet MAC rate per direction"),
    "ddr4-3200-memory-channel": ("memory", "Peak DDR4 bandwidth", "DDR4 DIMM", "64 data bits", 1),
    "200-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "200GBASE-DR4", 4),
    "400-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "400GBASE-DR4", 4),
    "ddr5-6400-memory-channel": ("memory", "Peak across one DIMM", "DDR5 DIMM", "2 x 32 data bits", 2),
    "pcie-5-x16": ("link", "One way after block coding", "Host", "16 PCIe lanes", "Card", 16),
    "800-gigabit-ethernet": ("ethernet", "Ethernet MAC rate per direction", "800GBASE-DR8", 8),
    "pcie-6-x16": ("frame", "Transaction packet space", "One 256-byte flit",
                    (("236 bytes for packets", 236), ("", 6), ("", 8), ("", 6)),
                    ((1, "6 B link control"), (2, "8 B error check"), (3, "6 B error correction"))),
    "hbm2-memory-stack": ("stack", "Peak for one Flarebolt stack", "HBM2", "1,024-bit data interface"),
    "hbm3-memory-stack": ("stack", "Peak for one Samsung stack", "HBM3", "6.4 Gbit/s per data pin"),
    "opus-stereo-music": ("media", "Example stereo audio setting", "Stereo audio", "Opus packets"),
}

# External photos are cropped and resized from the hash-pinned originals.
PHOTOS = {
    "teletype-model-33": {
        "source": "https://commons.wikimedia.org/wiki/File:Teletypewriter_(_dev_tty)_(15272291367).jpg",
        "download_url": "https://upload.wikimedia.org/wikipedia/commons/0/07/Teletypewriter_%28_dev_tty%29_%2815272291367%29.jpg",
        "input_sha256": "fe3d53a07d8befea1605fc32888a9b8bf35e6fe06d253e0fb0c150cc5845a3e2",
        "title": "Teletypewriter (/dev/tty)",
        "author": "Wolfgang Stief",
        "license": "CC0-1.0",
        "license_url": CC0,
        "changes": "Cropped to 8:5 and resized. Photo of a Teletype Model 33 ASR.",
    },
    "psyche-laser-video-downlink": {
        "source": "https://www.jpl.nasa.gov/images/pia26145-dsoc-team-members-react-to-the-first-hd-streaming-video-from-deep-space/",
        "download_url": "https://d2pn8kiwq2w21t.cloudfront.net/original_images/PIA26145.jpg",
        "input_sha256": "d3e5944b2e152fab159abf4b543930d15ea7d156d46cffb491d7c6e72b1c7175",
        "title": "PIA26145, DSOC team at the first HD streaming video demonstration",
        "author": "Courtesy NASA/JPL-Caltech",
        "license": "NASA/JPL image use with credit",
        "license_url": "https://www.jpl.nasa.gov/jpl-image-use-policy/",
        "changes": "Cropped to 8:5, resized and credited in the image.",
    },
}

PALETTES = {
    "link": ("#132b35", "#38dfc3", "#ffe2a3"),
    "ethernet": ("#102a33", "#70e1e5", "#e9f89b"),
    "wavelengths": ("#102a33", "#70e1e5", "#e9f89b"),
    "display": ("#25223d", "#c3a7fb", "#ffb5a5"),
    "radio": ("#142649", "#8cd9ff", "#a9f4d1"),
    "phone": ("#332630", "#ffb0a1", "#fbe998"),
    "frame": ("#152d38", "#ffda97", "#91e2f1"),
    "bluetooth": ("#152d38", "#ffda97", "#91e2f1"),
    "media": ("#302545", "#e4baff", "#ffb593"),
    "paper": ("#382b24", "#ffd0a6", "#f2eac3"),
    "disc": ("#29283f", "#c7cef8", "#f4cbc1"),
    "pore": ("#163937", "#a1edcb", "#ffc670"),
    "fork": ("#163937", "#a1edcb", "#ffc670"),
    "memory": ("#252646", "#bdb7ff", "#fff2b1"),
    "stack": ("#252646", "#abbbff", "#fdecba"),
}
WHITE = "#f6f5f1"
MUTED = "#b7cbd0"


@lru_cache
def font(size):
    return ImageFont.load_default(size=size)


def rate_text(value):
    for scale, unit in ((1e12, "Tbit/s"), (1e9, "Gbit/s"), (1e6, "Mbit/s"), (1e3, "kbit/s"), (1, "bit/s")):
        if value >= scale:
            return f"{value / scale:.5g} {unit}"
    raise ValueError(f"Expected a positive catalog rate, got {value}")


class Diagram:
    def __init__(self, kind):
        self.bg, self.ink, self.accent = PALETTES[kind]
        self.image = Image.new("RGB", SIZE, self.bg)
        self.pen = ImageDraw.Draw(self.image)
        self.grid = tuple(int(self.bg[i:i+2], 16) + 14 for i in (1, 3, 5))
        for x in range(40, 781, 30):
            for y in range(34, 357, 30):
                self.dot((x, y), 1, self.grid)

    def text(self, position, label, size=28, color=WHITE, anchor="mm"):
        self.pen.text(position, label, font=font(size), fill=color, anchor=anchor)

    def line(self, points, color=None, width=4):
        self.pen.line(points, fill=color or self.ink, width=width, joint="curve")

    def box(self, bounds, fill=None, outline=None, radius=16):
        self.pen.rounded_rectangle(bounds, radius, fill=fill, outline=outline, width=3)

    def dot(self, point, radius=6, color=None):
        x, y = point
        self.pen.ellipse((x-radius, y-radius, x+radius, y+radius), fill=color or self.ink)

    def arrow(self, x, y, end, color=None, width=4):
        step = math.copysign(11, end - x)
        self.line(((x, y), (end, y)), color, width)
        self.line(((end-step, y-7), (end, y), (end-step, y+7)), color, width)

    def lanes(self, count, label, start=235, end=570):
        label_y = 314 if count >= 8 else 288
        for i in range(count):
            y = 190 + (i - (count-1)/2)*min(36, 140/count)
            self.arrow(start, y, end, self.ink if i % 2 == 0 else self.accent, 3)
        self.text(((start+end)//2, label_y), label, 26, self.accent)

    def terminal(self, x, label):
        self.box((x-89, 138, x+89, 242), self.bg, self.ink)
        self.text((x, 190), label, 24)

    def link(self, sender, label, receiver, count):
        self.lanes(count, label)
        self.terminal(131, sender)
        self.terminal(669, receiver)

    def ethernet(self, label, count):
        self.lanes(count, label, 191, 612)
        copper = label.endswith(("-TX", "-T"))
        for x in (122, 681):
            self.box((x-53, 141, x+53, 239), self.bg, self.ink)
            if copper:
                self.box((x-31, 164, x+31, 206), self.grid, self.accent, 6)
                for dx in (-18, -6, 6, 18):
                    self.line(((x+dx, 169), (x+dx, 182)), self.ink, 3)
            else:
                self.box((x-37, 165, x+37, 212), self.grid, self.ink, 5)
                for dx in (-17, 17):
                    self.dot((x+dx, 189), 9, self.accent)

    def wavelengths(self):
        self.text((400, 104), "100GBASE-LR4", 29)
        self.line(((292, 186), (508, 186)), WHITE, 4)
        self.arrow(369, 186, 430, WHITE, 4)
        for y, color in zip((144, 172, 200, 228), (self.ink, self.accent, "#ffb0a1", "#c3a7fb"), strict=True):
            self.line(((102, y), (213, y), (292, 186)), color, 4)
            self.line(((508, 186), (587, y), (698, y)), color, 4)
        self.dot((292, 186), 6, WHITE)
        self.dot((508, 186), 6, WHITE)
        self.text((400, 288), "Four wavelengths on one fiber", 28, self.accent)

    def display(self, label, receiver, count):
        self.lanes(count, label, 192, 534)
        self.box((58, 151, 179, 229), self.bg, self.ink)
        self.text((118, 190), "Source", 25)
        self.box((549, 119, 739, 256), self.grid, self.ink)
        self.line(((645, 257), (645, 278)), self.ink)
        self.line(((609, 279), (682, 279)), self.ink)
        self.text((644, 186), receiver, 26)

    def phone(self, first, second):
        for y, cycles, color in ((127, 5, self.ink), (205, 9, self.accent)):
            points = [(94+t, y + 17*math.sin(2*math.pi*t*cycles/610)) for t in range(611)]
            self.line(points, color, 4)
        self.text((96, 278), first, 27, anchor="lm")
        self.text((704, 278), second, 27, self.accent, "rm")

    def frame(self, title, fields, legend=()):
        self.text((400, 109), title, 29)
        width = sum(w for _, w in fields)
        accents = (self.accent, "#ffc2b3", "#c2b6fa")
        legend_colors = {field: accents[i] for i, (field, _) in enumerate(legend)}
        x = 81
        for i, (label, share) in enumerate(fields):
            end = x + 638 * share / width
            if legend:
                color = legend_colors.get(i, self.ink)
                self.pen.rectangle((round(x), 157, round(end)-1, 223), fill=color)
            else:
                color = self.ink if i % 2 == 0 else self.accent
                self.box((x+2, 157, end-2, 223), color, radius=6)
            if label:
                self.text(((x+end)/2, 190), label, 23 if legend else 21, self.bg)
            x = end
        self.arrow(82, 252 if legend else 269, 714, MUTED, 3)
        column = 638 / len(legend) if legend else 0
        for i, (field, label) in enumerate(legend):
            x = 82 + column * i
            self.dot((x+6, 298), 6, legend_colors[field])
            self.text((x+19, 298), label, 21, anchor="lm")

    def bluetooth(self):
        self.text((400, 100), "Six slots in 3.75 ms", 29)
        for i in range(1, 6):
            x = 81 + 638 * i / 6
            self.line(((x, 130), (x, 139)), MUTED, 2)
        self.box((81, 144, 611, 208), self.ink, radius=6)
        self.box((615, 144, 719, 208), self.accent, radius=6)
        self.text((346, 176), "DH5 forward", 25, self.bg)
        self.text((667, 176), "DH1 back", 19, self.bg)
        self.arrow(88, 230, 604, self.ink, 3)
        self.arrow(714, 230, 620, self.accent, 3)
        self.text((89, 288), "339 user bytes forward", 25, self.ink, "lm")
        self.text((714, 288), "27 user bytes back", 25, self.accent, "rm")

    def radio(self, sender, label, receiver):
        for radius in (54, 87, 120):
            self.pen.arc((394-radius, 181-radius, 394+radius, 181+radius),
                         -46, 46, fill=self.ink, width=4)
            self.pen.arc((394-radius, 181-radius, 394+radius, 181+radius),
                         134, 226, fill=self.ink, width=4)
        self.dot((394, 181), 11, self.accent)
        self.text((172, 181), sender, 28)
        self.text((624, 181), receiver, 28)
        self.text((395, 290), label, 32, self.accent)

    def disc(self, title, label, detail):
        for radius, color in ((113, self.ink), (89, self.accent), (71, self.grid), (23, self.ink)):
            self.pen.ellipse((228-radius, 190-radius, 228+radius, 190+radius), outline=color, width=4)
        self.pen.arc((134, 96, 322, 284), 245, 312, fill=WHITE, width=9)
        self.text((396, 148), title, 36, WHITE, "lm")
        self.text((396, 202), label, 28, self.ink, "lm")
        self.text((396, 244), detail, 26, self.accent, "lm")

    def media(self, first, second):
        for i, h in enumerate((10, 36, 22, 56, 39, 52, 32, 52, 25, 34, 12)):
            x = 91 + 14*i
            self.line(((x, 182-h), (x, 182+h)), self.ink, 5)
        self.arrow(278, 182, 450, self.ink)
        for i in range(4):
            x = 487 + 59*i
            self.box((x, 149, x+49, 215), self.grid, self.accent, 7)
        self.text((168, 281), first, 28)
        self.text((598, 281), second, 28, self.accent)

    def paper(self, first, second):
        self.box((111, 93, 233, 242), self.grid, self.ink, 6)
        for y, length in ((119, 69), (139, 79), (159, 62), (199, 79), (219, 47)):
            self.line(((132, y), (132+length, y)), self.ink, 3)
        self.arrow(267, 178, 437, self.ink)
        for i, width in enumerate((75, 187, 112, 161, 82)):
            y = 124 + 24*i
            self.line(((479, y), (479+width, y)), self.accent, 10)
        self.text((171, 284), first, 28)
        self.text((585, 284), second, 28, self.accent)

    def pore(self, label):
        self.box((103, 155, 347, 203), self.grid, self.ink)
        self.box((453, 155, 697, 203), self.grid, self.ink)
        self.line(((347, 158), (377, 168), (377, 204), (367, 218)), self.accent, 8)
        self.line(((453, 158), (423, 168), (423, 204), (433, 218)), self.accent, 8)
        points = [(400+14*math.sin(i/8), 74+i) for i in range(186)]
        self.line(points, self.ink, 4)
        for point in points[::19]:
            self.dot(point)
        self.text((400, 300), label, 29)

    def fork(self, label):
        self.line(((102, 163), (363, 163), (525, 98), (689, 98)), self.ink, 5)
        self.line(((102, 203), (363, 203), (525, 268), (689, 268)), self.ink, 5)
        for x in range(120, 350, 19):
            self.line(((x, 163), (x, 203)), self.accent, 2)
        self.arrow(666, 185, 449, self.accent)
        self.text((568, 212), label, 27)

    def memory(self, label, bus, channels):
        self.box((120, 110, 680, 233), self.grid, self.ink, 12)
        for i in range(8):
            x = 144 + i*66
            self.box((x, 134, x+47, 193), self.bg, self.ink, 5)
        for i in range(32):
            x = 146 + i*16
            self.line(((x, 219), (x, 232)), self.accent, 3)
        if channels == 2:
            self.line(((400, 114), (400, 229)), self.accent, 3)
        self.text((148, 286), label, 30, anchor="lm")
        self.text((654, 286), bus, 30, self.accent, "rm")

    def stack(self, label, bus):
        for y in (226, 197, 168, 139, 110):
            self.box((148, y, 438, y+27), self.grid, self.ink, 4)
        for x in range(179, 426, 24):
            self.line(((x, 123), (x, 241)), self.accent, 2)
        self.text((480, 155), label, 38, anchor="lm")
        self.text((480, 217), bus, 23, self.accent, "lm")

    def finish(self, rate, caption):
        self.line(((42, 367), (758, 367)), self.grid, 3)
        self.text((43, 413), rate, 47, self.ink, "lm")
        self.text((44, 461), caption, 26, WHITE, "lm")
        return self.image


def digest(data):
    return sha256(data).hexdigest()


def jpeg(image, quality):
    buffer = BytesIO()
    image.save(buffer, format="JPEG", quality=quality, optimize=True, subsampling=0)
    return buffer.getvalue()


def get_photo(key, credit, inputs):
    path = inputs / f"{key}.jpg"
    if path.is_file():
        data = path.read_bytes()
    else:
        request = Request(credit["download_url"], headers={"User-Agent": "UniverseScales/1.0 (educational image audit)"})
        with urlopen(request, timeout=45) as response:
            data = response.read()
    if digest(data) != credit["input_sha256"]:
        raise ValueError(f"Unexpected photo hash for {key}")
    with Image.open(BytesIO(data)) as source:
        image = ImageOps.fit(ImageOps.exif_transpose(source).convert("RGB"), SIZE, Image.Resampling.LANCZOS)
    if key == "psyche-laser-video-downlink":
        pen = ImageDraw.Draw(image)
        pen.rectangle((0, 459, 800, 500), fill="#101820")
        pen.text((18, 480), credit["author"], font=font(22), fill=WHITE, anchor="lm")
    return image


def sync(path, data, check):
    if check:
        if path.read_bytes() != data:
            raise ValueError(f"Stale image or credit: {path.relative_to(ROOT)}")
    else:
        path.write_bytes(data)


def build(check, inputs):
    records = json.loads((ROOT / "dataset/raw/curated/information-rate.json").read_text())
    keys = [record["subject_key"].removeprefix("entity:") for record in records]
    if Counter(keys) != Counter(list(ART) + list(PHOTOS)):
        raise ValueError("The Information Rate chart and artwork have different items")
    filenames = [expected_basename(SLUG, record["canonical_name"]) + ".jpg" for record in records]
    if len(filenames) != len(set(filenames)):
        raise ValueError("Multiple Information Rate items resolve to the same image filename")
    prior = {}
    if check:
        prior = {entry["file"]: entry for entry in json.loads(CREDITS.read_text())["images"]}

    credits = []
    for key, record, filename in zip(keys, records, filenames, strict=True):
        name = record["canonical_name"]
        full = ROOT / "images" / filename
        thumb = ROOT / "images/thumbs" / filename
        relative = full.relative_to(ROOT).as_posix()

        if key in PHOTOS:
            credit = dict(PHOTOS[key])
            if check and not (inputs / f"{key}.jpg").is_file():
                # Offline checks use the pinned output hashes for imported photos.
                original, thumbnail = full.read_bytes(), thumb.read_bytes()
                if (digest(original), digest(thumbnail)) != (prior[relative]["sha256"], prior[relative]["thumbnail_sha256"]):
                    raise ValueError(f"Stale photo pair: {name}")
            else:
                art = get_photo(key, credit, inputs)
                original, thumbnail = encode_pair(art)
        else:
            kind, caption, *labels = ART[key]
            diagram = Diagram(kind)
            getattr(diagram, kind)(*labels)
            original, thumbnail = encode_pair(diagram.finish(rate_text(record["value_base"]), caption))
            credit = {
                "source": record["source_url"],
                "title": f"{name} diagram",
                "author": "Universe Scales",
                "license": "CC0-1.0",
                "license_url": CC0,
                "changes": "Original schematic illustration with the catalog rate. Geometry is illustrative.",
            }

        sync(full, original, check)
        sync(thumb, thumbnail, check)
        credits.append({"file": relative, **credit, "sha256": digest(original), "thumbnail_sha256": digest(thumbnail)})

    catalog = {"note": "Credits for Information Rate images and thumbnails.", "images": credits}
    sync(CREDITS, (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode(), check)
    print(f"{'Verified' if check else 'Rendered'} {len(credits)} Information Rate image pairs and credits.")


def encode_pair(image):
    thumb = image.resize((320, 200), Image.Resampling.LANCZOS)
    return jpeg(image, 90), jpeg(thumb, 84)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--inputs", type=Path, default=Path("/tmp/universe-scales-information-rate"),
                        help="Optional directory containing hash-pinned originals for the imported photos")
    args = parser.parse_args()
    build(args.check, args.inputs)


if __name__ == "__main__":
    main()
