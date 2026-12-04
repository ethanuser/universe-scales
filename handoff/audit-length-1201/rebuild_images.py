#!/usr/bin/env python3
"""Reproduce this audit's credited Length images and thumbnails."""
import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
import json
from math import pi
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = spec_from_file_location("length_image_helpers", HERE.parent / "audit-length-1123" / "rebuild_images.py")
helpers = module_from_spec(spec)
spec.loader.exec_module(helpers)
from preview_bio3d_cpu import render as render_bio3d
AQUA, BG, GOLD = helpers.AQUA, helpers.BG, helpers.GOLD
GRID, MUTED, PANEL = helpers.GRID, helpers.MUTED, helpers.PANEL
CC_BY = "https://creativecommons.org/licenses/by/4.0/"
panel, put, span = helpers.panel, helpers.put, helpers.span
IMAGES = ROOT / "images"
REGISTER = IMAGES / "credits" / "length.json"


def a4_paper():
    image, draw = panel("A4 paper", "Nominal trimmed sheet", "Half a sheet keeps almost the same proportions.")
    x, y, width = 355, 260, 460
    height = round(width * 210 / 297)
    draw.rectangle((x, y, x + width, y + height), fill="#f1f4f8")
    draw.line((x + width / 2, y, x + width / 2, y + height), fill="#8da4b4", width=3)
    span(draw, x, x + width, y + height + 23, "297 mm")
    return image


def optical_fiber():
    image, draw = panel("Optical fiber cladding", "End view of the bare glass", "The core is drawn for orientation. The outer coating is omitted.")
    x, y, radius = 600, 389, 138
    helpers.dot(draw, (x, y), radius, PANEL, AQUA)
    helpers.dot(draw, (x, y), 10, GOLD)
    draw.line((x + 12, y, x + 190, y), fill=GOLD, width=3)
    put(draw, (x + 205, y), "Core", 37, GOLD, "lm")
    span(draw, x - radius, x + radius, y + radius + 29, "125 micrometers")
    return image


def mycoplasma():
    image, draw = panel("Mycoplasma cell", "Width of a Mycoplasma mobile cell", "Overall outline is schematic. The marker measures the transverse body width.")
    left, right, y, half_width = 265, 935, 407, 84
    draw.rounded_rectangle((left, y - half_width, right - 60, y + half_width), radius=84,
                           fill=PANEL, outline=AQUA, width=4)
    draw.polygon([(right - 115, y - 57), (right, y - 31), (right, y + 31), (right - 115, y + 57)],
                 fill=PANEL)
    for edge in [-1, 1]:
        draw.line((right - 120, y + edge * 58, right, y + edge * 31), fill=AQUA, width=4)
    draw.arc((right - 32, y - 31, right + 31, y + 31), -90, 90, fill=AQUA, width=4)
    x = 520
    for edge in [-1, 1]:
        yy = y + edge * half_width
        draw.line((x - 14, yy, x + 14, yy), fill=GOLD, width=4)
    draw.line((x, y - half_width, x, y + half_width), fill=GOLD, width=4)
    put(draw, (x + 21, y), "200 nm", 51, GOLD, "lm")
    return image


def cone_cell():
    image, draw = panel("Human foveal cone", "The light-sensitive outer segment", "The rest of the cell is shown schematically.")
    x, center_y = 525, 402
    top, end = 289, 551
    draw.rounded_rectangle((x, top, x + 48, end), radius=19, fill=GOLD)
    for y in range(top + 15, end - 8, 12):
        draw.line((x + 5, y, x + 43, y), fill="#a16832", width=2)
    draw.polygon([(x - 41, top - 40), (x + 89, top - 40), (x + 44, top - 5),
                  (x + 4, top - 5)], fill="#5a8eb0")
    for y in (top, end):
        draw.line((x + 70, y, x + 90, y), fill=AQUA, width=4)
    draw.line((x + 80, top, x + 80, end), fill=AQUA, width=4)
    put(draw, (x + 103, center_y), "35 micrometers", 55, AQUA, "lm")
    return image


def collider():
    image, draw = panel("Large Hadron Collider", "One circuit of the particle beam", "Circular schematic. The machine alternates curves and straight sections.")
    x, y, r = 600, 368, 112
    draw.ellipse((x - r, y - r, x + r, y + r), outline=AQUA, width=6)
    for dx, dy, label, anchor in ((0, -r, "ATLAS", "mb"), (-79, -79, "ALICE", "rm"),
                                 (0, r, "CMS", "mt"), (79, -79, "LHCb", "lm")):
        helpers.dot(draw, (x + dx, y + dy), 9, GOLD)
        put(draw, (x + dx + (-21 if dx < 0 else 21 if dx > 0 else 0),
                   y + dy + (-15 if anchor == "mb" else 14 if anchor == "mt" else 0)),
            label, 30, MUTED, anchor)
    # The strip uses the same approximate scale as the ring's diameter.
    half_width = round(pi * r)
    span(draw, x - half_width, x + half_width, 556, "26.66 km unrolled")
    return image


def event_horizon(title, diameter, ring_to_horizon=None):
    footer = "Diagram of a nonrotating black hole."
    if ring_to_horizon:
        footer += " The two diameters are drawn to scale."
    image, draw = panel(title, "Diameter inferred from the fitted mass", footer)
    x, y = 600, 408
    radius = 67 if ring_to_horizon else 144
    if ring_to_horizon:
        outer = round(radius * ring_to_horizon)
        draw.ellipse((x - outer, y - outer, x + outer, y + outer), outline=GOLD, width=4)
        draw.line((x + 153, y - 78, 855, y - 78), fill=GOLD, width=3)
        put(draw, (869, y - 79), "Radio ring", 34, GOLD, "lm")
    helpers.dot(draw, (x, y), radius, "#050b16", AQUA)
    draw.line((x - radius, y, x + radius, y), fill=AQUA, width=4)
    for xx in (x - radius, x + radius):
        draw.line((xx, y - 10, xx, y + 10), fill=AQUA, width=4)
    put(draw, (x, 600), diameter, 52, AQUA, "mt")
    return image


def sound_horizon():
    image, draw = panel("Baryon acoustic oscillations", "A favored separation in galaxy surveys",
                        "One separation is illustrated. The galaxies are symbolic.")
    for x in (220, 980):
        draw.ellipse((x - 54, 380, x + 54, 428), outline=GRID, width=6)
        draw.arc((x - 29, 388, x + 38, 419), 45, 310, fill=AQUA, width=4)
        helpers.dot(draw, (x, 404), 10, GOLD)
    span(draw, 220, 980, 484, "147.09 Mpc")
    put(draw, (600, 580), "About 480 million light-years today", 35, MUTED, "mt")
    return image


def nuclear_pore():
    entry = json.loads((ROOT / "handoff/bio3d/pdb-7r5k-nuclear-pore.entry.json").read_text())
    if sha256((ROOT / entry["src"]).read_bytes()).hexdigest() != "676f890087bf4c514f1aee4988916df37b58871f595f3dfde1db1c69bb97e12c":
        raise ValueError("The pinned PDB 7R5K model changed.")
    entry["presentation"].update(pitch=0, yaw=0)
    image, _ = panel("Nuclear pore complex", "Human scaffold about 120 nanometers across",
                     "Model based on PDB 7R5K. Colors distinguish protein groups.")
    with TemporaryDirectory() as directory:
        preview = Path(directory) / "nuclear-pore.png"
        render_bio3d(entry, preview, width=670, height=600)
        with Image.open(preview) as view:
            image.paste(view.crop((0, 68, 670, 500)), (265, 224))
    return image


def diagrams():
    yield "a4_paper", a4_paper(), "https://www.iso.org/standard/36631.html", "A4 nominal trimmed dimensions"
    yield "optical_fiber_cladding", optical_fiber(), "https://www.itu.int/epublications/publication/itu-t-g-652-2024-08-characteristics-of-a-single-mode-optical-fibre-and-cable", "Cross-section of a 125 µm bare optical fiber"
    yield "mycoplasma_cell", mycoplasma(), "https://www.sciencedirect.com/science/article/abs/pii/S0006291X11023205", "Schematic of the transverse width of Mycoplasma mobile"
    yield "human_cone_cell", cone_cell(), "https://ao.ukbonn.de/pdfs/Domdei%20et%20al._2023_OuterSegmentLength-ConeDesnity.pdf", "Reported human foveolar cone outer-segment length"
    yield "large_hadron_collider_ring", collider(), "https://cds.cern.ch/record/787922/files/CERN-2004-007.pdf#page=12", "Design circumference of CERN's LHC"
    yield "sagittarius_a_event_horizon", event_horizon("Sagittarius A* event horizon", "24.52 million km", ring_to_horizon=63.4 / 24.52), "https://arxiv.org/html/1904.05721v1#S3.T1", "Calculated horizon diameter and EHT apparent ring diameter"
    yield "ton_618_event_horizon", event_horizon("TON 618 event horizon", "About 1,600 au"), "https://doi.org/10.3847/1538-3881/ab0956", "Calculated nonrotating horizon diameter for TON 618"
    yield "baryon_acoustic_oscillation_scale", sound_horizon(), "https://doi.org/10.1051/0004-6361/201833910", "Planck base ΛCDM comoving baryon drag sound horizon"


def build(cache):
    for key, image, url, title in diagrams():
        changes = "Original explanatory diagram with a matching 300 px-wide thumbnail."
        if key == "sagittarius_a_event_horizon":
            changes += " The apparent radio ring converts 51.8 µas at 8,178 pc to about 63.4 million km. See EHT, https://doi.org/10.3847/2041-8213/ac6674."
        yield key, image, dict(source=url, title=title, author="Universe Scales contributors",
                              license="CC0", license_url=helpers.CC0, changes=changes)
    yield "nuclear_pore_complex", nuclear_pore(), dict(
        source="https://www.rcsb.org/structure/7R5K",
        title="Human nuclear pore scaffold, rendered from its deposited structure",
        author="Mosalaganti et al. (PDB 7R5K); render by Universe Scales contributors",
        license="CC0", license_url=helpers.CC0,
        changes="Rendered the repository’s coarse scaffold assembly with its assigned protein-group colors and added labels.",
    )
    for item in json.loads((HERE / "image_inputs.json").read_text()):
        with Image.open(BytesIO(helpers.input_bytes(item, cache))) as source:
            image = ImageOps.exif_transpose(source).convert("RGB")
        if "crop" in item:
            image = image.crop(tuple(item["crop"]))
        credit = {key: item[key] for key in ("source", "title", "author", "changes")}
        credit.update(license=item.get("license", "CC BY 4.0"), license_url=item.get("license_url", CC_BY))
        yield item["key"], image, credit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("/tmp/us-length-1201-images"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    register = json.loads(REGISTER.read_text())
    credits = {item["file"]: item for item in register["images"]}
    changed = []
    for key, image, credit in build(args.cache):
        filename = f"length_{key}.jpg"
        for path, limit, quality in ((IMAGES / filename, (1200, 1200), 91),
                                     (IMAGES / "thumbs" / filename, (300, 500), 86)):
            data = helpers.export(image, limit, quality)
            if args.check:
                if path.read_bytes() != data:
                    changed.append(str(path.relative_to(ROOT)))
            else:
                path.write_bytes(data)
        file = f"images/{filename}"
        entry = dict(file=file, **credit)
        if args.check and credits.get(file) != entry:
            changed.append(f"credit for {file}")
        credits[file] = entry
    if changed:
        raise SystemExit("Rebuild needed for " + ", ".join(changed))
    if not args.check:
        register["images"] = list(credits.values())
        REGISTER.write_text(json.dumps(register, indent=1) + "\n")


if __name__ == "__main__":
    main()
