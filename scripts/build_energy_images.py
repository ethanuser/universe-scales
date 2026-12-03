#!/usr/bin/env python3
"""Build the Energy chart's illustrations and 300 px thumbnails."""

from __future__ import annotations

import argparse
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import re
import subprocess
import tarfile
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SIZE = (768, 432)
NASA_MEDIA = "https://www.nasa.gov/nasa-brand-center/images-and-media/"
LUCIDE = "https://registry.npmjs.org/lucide-static/-/lucide-static-0.468.0.tgz"
LUCIDE_SHA = "d87c47325f0b2ac3ad2d6f056889da32b8f1216eafe4ed6534bc02786effe8cc"
LUCIDE_SOURCE = "https://github.com/lucide-icons/lucide/tree/0.468.0"
FEATHER_LICENSE = "https://raw.githubusercontent.com/feathericons/feather/v4.29.2/LICENSE"
FEATHER_LICENSE_SHA = "308028e93fcf84972523cdf6e616f73168546b4953895f516d01287f16fe7bee"
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"

# Each pair depicts a mechanism or identifies the inputs represented by the energy value.
DIAGRAMS = {
    "atp_hydrolysis": ("ATP + H2O", "ADP + phosphate", "ATP hydrolysis"),
    "glucose_oxidation": ("C6H12O6 + 6 O2", "6 CO2 + 6 H2O", "Complete oxidation"),
    "hydrogen_ionization": ("H", "H+ + e-", "Ground-state ionization threshold"),
    "chemical_bond": ("CH3-H", "CH3 + H", "Methane bond dissociation"),
    "photon_radio": ("wave", "about 3 km", "100 kHz radio photon"),
    "photon_visible": ("wave", "550 nm", "Green-light photon"),
    "x_ray_photon": ("wave", "about 0.124 nm", "10 keV X-ray photon"),
    "aa_battery": ("aa-discharge", (("Lithium", 20), ("NiMH", 10), ("Alkaline", 9)),
                   "250 mW draw at 21 °C, to 1.0 V"),
    "apple_drop": ("apple", "arrow-down-to-line", "100 g dropped 1 m"),
    "boil_a_mug_of_water": ("cup-soda", "thermometer-sun", "250 mL  /  20 to 100 °C"),
    "boiling_kettle_1_liter": ("droplets", "thermometer-sun", "1 L  /  20 to 100 °C"),
    "bread_baking_1_loaf": ("baking-oven", "0.8 MJ", "Baking and reheating, per 500 g of dough"),
    "bus_stop_recovery": ("bus-front", "1.93 MJ", "Kinetic energy before braking"),
    "car_at_60_mph": ("car-front", "gauge", "1,500 kg at 60 mph"),
    "car_battery": ("battery-full", "car-front", "12 V  /  40 Ah"),
    "data_center_rack_hour": ("server", "timer", "6.8 kW for one hour"),
    "elevator_ride_10_floors": ("person-standing", "arrow-up-from-line", "One passenger rises 30 m"),
    "ev_battery_pack": ("battery-charging", "car-front", "75 kWh pack capacity"),
    "fastball_pitch": ("baseball", "gauge", "Regulation baseball at 95 mph"),
    "football_kick": ("soccer", "gauge", "Regulation soccer ball at 32.1 m/s"),
    "gasoline_1_liter": ("fuel", "flame", "1 L of gasoline / E10"),
    "global_datacenter_electricity_1_year": ("earth", "server", "Worldwide data-center use in 2024"),
    "heartbeat": ("pressure-volume", "Stroke work", "Left ventricle, schematic"),
    "household_daily": ("utility-pole", "house", "U.S. grid purchases per day, 2022"),
    "human_daily": ("utensils", "calendar-days", "Food-label reference for one day"),
    "human_lifetime_food": ("utensils", "hourglass", "80 years at the food-label reference"),
    "jet_flight_per_passenger": ("plane", "user-round", "Fuel share over 4,000 km"),
    "laptop_charge": ("battery-charging", "laptop", "ThinkPad battery rated at 57 Wh"),
    "lift_bag_of_rice": ("weight", "arrow-up-from-line", "A 10 kg bag raised 1 m"),
    "light_bulb_1_hour": ("lightbulb", "timer", "100 W for one hour"),
    "marathon_effort": ("footprints", "flag", "60 kg runner over 42.195 km"),
    "nuclear_bomb_1_kt": ("1 kt", "1,000 t", "Conventional TNT energy equivalent"),
    "one_chatgpt_style_response": ("messages-square", "0.24 Wh", "Median Gemini Apps text prompt, May 2025"),
    "one_h100_gpu_hour": ("cpu", "timer", "700 W for one hour"),
    "one_kilogram_lifted_one_meter": ("weight", "arrow-up-from-line", "1 kg raised 1 m"),
    "one_kilogram_of_uranium_fissioned": ("atom", "thermometer-sun", "Reactor heat from uranium-235 fission"),
    "one_step_up_a_stair": ("footprints", "arrow-up-right", "A 70 kg person ascends 18 cm"),
    "one_ton_of_tnt": ("1 tonne", "4.184 GJ", "Conventional TNT energy equivalent"),
    "planck_energy": ("Planck mass", "1.96 GJ", "Rest-energy equivalent"),
    "refrigerator_annual": ("refrigerator", "367 kWh", "Annual electricity rating from a lab test"),
    "rifle_cartridge": ("move-right", "gauge", "Projectile kinetic energy at the muzzle"),
    "smartphone_battery": ("battery-full", "smartphone", "Fairphone 5, approximately 16 Wh"),
    "tnt_1_kg": ("1 kg", "4.184 MJ", "Conventional TNT energy equivalent"),
    "transportation_energy_use_1_year": ("earth", "train-front", "Worldwide final transport energy in 2023"),
    "tsar_bomba": ("50 Mt TNT", "209 PJ", "Yield estimate for the Novaya Zemlya test"),
    "warm_room_air_1_m3_plus_10_c": ("wind", "thermometer-sun", "One cubic meter of dry air warmed by 10 °C"),
    "workday_computing": ("monitor", "timer", "Short-idle desktop and lit display"),
    "world_electricity_use_1_year": ("earth", "utility-pole", "Worldwide final electricity use in 2023"),
    "earthquake_magnitude_7": ("activity", "waves", "Energy radiated as seismic waves"),
    # Moore, Chamberlin & Hock (2014), Table 1, TSI-Imp divided by TSI-Tot.
    "solar_flare": ("flare-phases", 87 / 626, "Radiant energy, 28 October 2003"),
}

# Only the unit illustrations already in the image library are replaced.
UNIT_DIAGRAMS = {
    "joules": ("1 W for 1 s", "1 J", "Power sustained over time transfers energy"),
    "kilojoules": ("1 kJ", "1,000 J", "SI energy conversion"),
    "megajoules": ("1 MJ", "1,000,000 J", "SI energy conversion"),
    "kilowatt_hours": ("1 kW for 1 h", "3.6 MJ", "One kilowatt-hour"),
    "calories": ("1 cal", "4.184 J", "Thermochemical calorie"),
    "electronvolts": ("e across 1 V", "1 eV", "Energy gained by one elementary charge"),
    "planck_energies": ("m(P)", "E(P)", "Rest-energy equivalent of the Planck mass"),
}

UNIT_SOURCES = {
    "calories": "https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8",
    "electronvolts": "https://www.bipm.org/en/measurement-units/si-defining-constants",
    "planck_energies": "https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf",
}

PHOTOS = {
    "sun_1_second": (
        "https://science.nasa.gov/photojournal/image-of-sun-from-nasas-solar-dynamics-observatory/",
        "https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia26/pia26681/PIA26681.jpg",
        "8b829280455d14fa7bbeac4d5ebe18fabacb74221344634947359ed0efd28a82",
        "NASA/GSFC/Solar Dynamics Observatory", "NASA media usage terms", NASA_MEDIA,
        "Solar Dynamics Observatory  /  PIA26681",
    ),
    "supernova": (
        "https://esawebb.org/images/SN1987a-1/",
        "https://cdn.esawebb.org/archives/images/large/SN1987a-1.jpg",
        "8f3f9eafedaf2f453d9e358b515207f855551c81505ec79b577dcee31f509984",
        "NASA, ESA, CSA, M. Matsuura, R. Arendt, C. Fransson, J. Larsson, A. Pagan",
        "CC BY 4.0", "https://esawebb.org/copyright/",
        "SN 1987A remnant in near-infrared light",
    ),
    "gamma_ray_burst": (
        "https://svs.gsfc.nasa.gov/14227/",
        "https://svs.gsfc.nasa.gov/vis/a010000/a014200/a014227/XRT_image_crop.jpg",
        "2b1814aa810a372f87d92f602c59fa29a335b99f43ad7132b1748cdd8784783e",
        "NASA/Swift/A. Beardmore (University of Leicester)", "NASA media usage terms", NASA_MEDIA,
        "GRB 221009A X-ray afterglow, about an hour later",
    ),
    "chicxulub_impact": (
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC7251121/#Fig2",
        "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/359c/7251121/ea8772c9be3d/41467_2020_15269_Fig2_HTML.jpg",
        "7a6589282c1879069fada14cfd33a329aa188114224b9578ebcbfea06d6e64c2",
        "Collins et al. (2020), Fig. 2b", "CC BY 4.0",
        "https://creativecommons.org/licenses/by/4.0/",
        "Modeled crater in km, 20 seconds after impact",
    ),
    "hiroshima_bomb": (
        "https://commons.wikimedia.org/wiki/File:Atomic_cloud_over_Hiroshima_-_NARA_542192_-_Edit.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/2/2f/Atomic_cloud_over_Hiroshima_-_NARA_542192_-_Edit.jpg",
        "9f3d3623e0b76b8965e62334e6f3e0df5125f0e060938b44f6ce2b2ec98025db",
        "George R. Caron / U.S. National Archives, 542192", "U.S. public domain",
        "https://www.archives.gov/research/still-pictures/permissions",
        "Hiroshima, 6 August 1945",
    ),
    "lightning_bolt": (
        "https://www.weather.gov/ffc/ltg7504",
        "https://www.weather.gov/images/ffc/ltg7504.jpg",
        "9fc9e4034b8ec570836a6dead0decc06a0eb31fecc1587e65cd98c59ca59b0d4",
        "Brandon McGahee and Dana Barker", "Reuse permitted with attribution",
        "https://www.weather.gov/ffc/gallery",
        "Example flash photographed near Columbus, Georgia",
    ),
}

# Keep the entire second panel, including its original distance scales.
PHOTO_CROPS = {"chicxulub_impact": (0, 288, 678, 577)}

PALETTE = {
    "astronomy": ("#f4ba7a", "#35243c"),
    "biology": ("#f8a6a0", "#472b3a"),
    "chemistry": ("#f5c987", "#402d38"),
    "computing": ("#a1bef9", "#283051"),
    "everyday": ("#f6c488", "#40313c"),
    "geophysics": ("#a8d8ca", "#254044"),
    "history": ("#d7b9a1", "#40353b"),
    "infrastructure": ("#a1d8bf", "#254044"),
    "physics": ("#9ecefc", "#253549"),
    "sports": ("#b8df9e", "#2c4038"),
    "transport": ("#9fdce2", "#243c50"),
}


def filename(name: str) -> str:
    """Mirror the chart's ASCII image naming."""
    return re.sub(r"[-\s]+", "_", re.sub(r"[^\w\s-]", "", name, flags=re.ASCII)).lower()


def pinned_input(url: str, expected_hash: str, cache: Path) -> bytes:
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / expected_hash
    if path.exists():
        data = path.read_bytes()
    else:
        request = Request(url, headers={"User-Agent": "Universe Scales energy image builder"})
        with urlopen(request, timeout=40) as response:
            data = response.read()
    if sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"Input hash mismatch for {url}")
    if not path.exists():
        path.write_bytes(data)
    return data


def icon_shape(name: str, archive: tarfile.TarFile) -> str | None:
    original_shapes = {
        "baseball": '<circle cx="12" cy="12" r="9"/><path d="M7 4.5c4 5 4 10 0 15M17 4.5c-4 5-4 10 0 15"/>',
        "soccer": '<circle cx="12" cy="12" r="9"/><path d="m12 8 4 3-1.5 4.5h-5L8 11zM12 8V3M16 11l4.5-1.5m-6 6 3 4m-8-4-3 4M8 11 3.5 9.5"/>',
        "baking-oven": ('<rect x="3" y="4" width="18" height="17" rx="2"/>'
                        '<rect x="6" y="10" width="12" height="8" rx="1"/>'
                        '<path d="M6 7h5m4 0h.1m2.9 0h.1M8 15h8m-7 0a3 2 0 0 1 6 0"/>'),
    }
    if name in original_shapes:
        return original_shapes[name]
    if not re.fullmatch(r"[a-z][a-z-]*", name):
        return None
    with archive.extractfile(f"package/icons/{name}.svg") as source:
        outer = source.read().decode()
    return re.search(r"<svg[^>]*>(.*)</svg>", outer, re.S).group(1)


def raster_icon(name: str, archive: tarfile.TarFile, color: str) -> Image.Image | None:
    shapes = icon_shape(name, archive)
    if shapes is None:
        return None
    drawing = ["scale 6,6", "fill none", f"stroke '{color}'",
               "stroke-width 1.35", "stroke-linecap round", "stroke-linejoin round"]
    for node in ElementTree.fromstring(f"<shapes>{shapes}</shapes>"):
        drawing.append(icon_primitive(node))
    png = subprocess.check_output(["magick", "-size", "144x144", "xc:none",
                                   "-draw", "\n".join(drawing), "png32:-"])
    icon = Image.open(BytesIO(png)).convert("RGBA")
    if not icon.getbbox():
        raise ValueError(f"Empty glyph: {name}")
    return icon


def icon_primitive(node: ElementTree.Element) -> str:
    """Translate the simple SVG shapes used by the pinned Lucide glyphs."""
    attributes = node.attrib
    match node.tag:
        case "path":
            return f"path '{attributes['d']}'"
        case "circle":
            cx, cy, radius = (float(attributes[key]) for key in ("cx", "cy", "r"))
            return f"circle {cx},{cy} {cx + radius},{cy}"
        case "ellipse":
            return f"ellipse {attributes['cx']},{attributes['cy']} {attributes['rx']},{attributes['ry']} 0,360"
        case "line":
            return f"line {attributes['x1']},{attributes['y1']} {attributes['x2']},{attributes['y2']}"
        case "polyline" | "polygon":
            return f"{node.tag} {attributes['points']}"
        case "rect":
            x, y = float(attributes.get("x", 0)), float(attributes.get("y", 0))
            corner = f"{attributes.get('rx', 0)},{attributes.get('ry', attributes.get('rx', 0))}"
            return f"roundrectangle {x},{y} {x + float(attributes['width'])},{y + float(attributes['height'])} {corner}"
        case _:
            raise ValueError(f"Unsupported Lucide SVG shape: {node.tag}")


def draw_aa_discharge(draw: ImageDraw.ImageDraw, color: str, runtimes: tuple) -> None:
    font = ImageFont.load_default(28)
    for index, (chemistry, hours) in enumerate(runtimes):
        y = 104 + index * 76
        draw.text((83, y), chemistry, font=font, fill="#eef3fa", anchor="lm")
        end = 230 + 18 * hours
        draw.rounded_rectangle((230, y - 13, end, y + 13), radius=5,
                               fill=color if index == 0 else "#94a4ba")
        draw.text((end + 15, y), f"~{hours} h", font=font, fill="#eef3fa", anchor="lm")


def draw_pressure_volume(draw: ImageDraw.ImageDraw, color: str, label: str) -> None:
    axis_color = "#b0bccd"
    draw.line(((150, 62), (150, 260), (669, 260)), fill=axis_color, width=2)
    draw.text((135, 62), "Pressure", font=ImageFont.load_default(24), fill=axis_color, anchor="rt")
    draw.text((669, 274), "Volume", font=ImageFont.load_default(24), fill=axis_color, anchor="rt")
    # Filling runs rightward at low pressure. Ejection runs leftward near the top.
    loop = [(302, 234), (376, 232), (446, 228), (514, 219), (560, 208),
            (560, 136), (542, 113), (508, 96), (467, 87), (421, 87),
            (373, 92), (332, 107), (302, 126)]
    draw.polygon(loop, fill="#653e50")
    draw.line(loop + [loop[0]], fill=color, width=5, joint="curve")
    draw.line(((454, 78), (441, 87), (454, 96)), fill=color, width=4)
    draw.line(((402, 222), (415, 231), (402, 240)), fill=color, width=4)
    draw.text((431, 154), label, font=ImageFont.load_default(31), fill="#fff0ec", anchor="mm")


def diagram(row: tuple, category: str, archive: tarfile.TarFile, key: str) -> Image.Image:
    left, right, caption = row
    color, tint = PALETTE[category]
    canvas = Image.new("RGB", SIZE, "#131d2b")
    draw = ImageDraw.Draw(canvas)
    width, height = SIZE
    for y in range(height):
        blend = y / height
        start = tuple(int(tint[i:i+2], 16) for i in (1, 3, 5))
        rgb = tuple(round(a*(1-blend)+b*blend) for a, b in zip(start, (16, 27, 39)))
        draw.line((0, y, width, y), fill=rgb)
    draw.rounded_rectangle((33, 32, 735, 400), radius=32, outline="#435164", width=2)
    draw.line((60, 314, 708, 314), fill="#435164", width=2)
    draw.text((384, 355), caption, font=ImageFont.load_default(27), fill="#eef3fa", anchor="mm")

    if left == "aa-discharge":
        draw_aa_discharge(draw, color, right)
        return canvas

    if left == "pressure-volume":
        draw_pressure_volume(draw, color, right)
        return canvas

    if left == "wave":
        if key == "photon_visible":
            color = "#9bea9d"
        start_x, end_x = 120, 648
        draw.line((start_x, 164, end_x, 164), fill="#54657a", width=2)
        points = [(x, 164 - 54 * math.sin(math.tau * (x - start_x) / (end_x - start_x)))
                  for x in range(start_x, end_x + 1)]
        draw.line(points, fill=color, width=6)
        for x in (start_x, end_x):
            draw.line((x, 155, x, 253), fill="#748ba7", width=2)
        draw.line((start_x, 253, end_x, 253), fill="#748ba7", width=2)
        draw.text((384, 280), f"One wavelength spans {right}", font=ImageFont.load_default(29),
                  fill=color, anchor="mm")
        return canvas

    if left == "flare-phases":
        start_x, end_x = 82, 686
        split = round(start_x + right * (end_x - start_x))
        draw.rectangle((start_x, 157, end_x, 220), fill="#bcb0f3")
        draw.rectangle((start_x, 157, split - 1, 220), fill=color)
        label_font = ImageFont.load_default(30)
        draw.text((start_x, 258), f"Impulsive {right:.0%}", font=label_font, fill=color, anchor="lm")
        draw.text((end_x, 258), f"Gradual {1 - right:.0%}", font=label_font, fill="#d4cbff", anchor="rm")
        return canvas

    for x, element in ((218, left), (550, right)):
        glyph = raster_icon(element, archive, color)
        draw.rounded_rectangle((x-132, 82, x+132, 272), radius=26, fill="#1a2535", outline="#43566a", width=2)
        if glyph is None:
            font = ImageFont.load_default(36)
            while draw.textlength(element, font=font) > 238:
                font = ImageFont.load_default(font.size - 1)
            draw.text((x, 177), element, font=font, fill=color, anchor="mm")
        else:
            canvas.paste(glyph, (x-72, 105), glyph)
    draw.line((365, 177, 401, 177), fill="#a5b5c9", width=4)
    draw.line(((391, 167), (401, 177), (391, 187)), fill="#a5b5c9", width=4)
    return canvas


def photo(row: tuple, cache: Path, crop: tuple[int, int, int, int] | None) -> Image.Image:
    _source, url, checksum, credit, _license, _license_url, caption = row
    with Image.open(BytesIO(pinned_input(url, checksum, cache))) as im:
        image = im.convert("RGB")
        if crop is not None:
            image = image.crop(crop)
    image.thumbnail((730, 339), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", SIZE, "#121821")
    canvas.paste(image, ((SIZE[0] - image.width) // 2, 9 + (339 - image.height) // 2))
    draw = ImageDraw.Draw(canvas)
    draw.text((384, 373), caption, font=ImageFont.load_default(24), fill="#f4f5f7", anchor="mm")
    draw.text((384, 403), credit, font=ImageFont.load_default(16), fill="#becadb", anchor="mm")
    return canvas


def jpeg(image: Image.Image, quality: int) -> bytes:
    stream = BytesIO()
    image.save(stream, "JPEG", quality=quality, optimize=True, progressive=True)
    return stream.getvalue()


def sync(relative: str, data: bytes, check: bool) -> None:
    path = ROOT / relative
    if check:
        if not path.exists() or path.read_bytes() != data:
            raise SystemExit(f"Stale Energy image artifact: {relative}")
    else:
        path.write_bytes(data)


def build(cache: Path, check: bool) -> None:
    curated = json.loads((ROOT / "dataset/raw/curated/energy.json").read_text())
    items = {filename(row["canonical_name"]): row for row in curated}
    if set(items) != DIAGRAMS.keys() | PHOTOS.keys():
        raise ValueError("Energy item and image names differ")
    sync("images/credits/energy-feather-LICENSE.txt",
         pinned_input(FEATHER_LICENSE, FEATHER_LICENSE_SHA, cache), check)
    credits = []
    with tarfile.open(fileobj=BytesIO(pinned_input(LUCIDE, LUCIDE_SHA, cache))) as archive:
        with archive.extractfile("package/LICENSE") as notice:
            sync("images/credits/energy-lucide-LICENSE.txt", notice.read(), check)
        for key, row in sorted((DIAGRAMS | UNIT_DIAGRAMS | PHOTOS).items()):
            file = f"images/energy_{key}.jpg"
            if key in PHOTOS:
                source, url, checksum, author, license_name, license_url, caption = row
                crop = PHOTO_CROPS.get(key)
                image = photo(row, cache, crop)
                changes = "Resized and framed with an explanatory caption and visible credit."
                provenance = {"download_url": url, "source_sha256": checksum}
                if crop is not None:
                    changes = f"Cropped to panel b. {changes}"
                    provenance["source_crop_px"] = crop
            else:
                item = items.get(key, {})
                source = item.get("source_url") or UNIT_SOURCES.get(
                    key, "https://www.bipm.org/en/publications/si-brochure"
                )
                category = item.get("category", "physics")
                image = diagram(row, category, archive, key)
                icon_names = [name for name in row[:2] if isinstance(name, str) and
                              f"package/icons/{name}.svg" in archive.getnames()]
                author = "Universe Scales"
                caption = row[2]
                license_name, license_url = "CC0 1.0 (original illustration)", CC0
                changes = "Original conceptual diagram. Schematic geometry and wave cycles are illustrative."
                if row[0] == "wave":
                    changes = "Original schematic of one wavelength. Each photon illustration has its own horizontal scale."
                if key == "solar_flare":
                    changes = "Original chart of the impulsive and gradual fractions of total radiant energy in Table 1."
                if key == "aa_battery":
                    changes = "Original bar chart of rounded times to 1.0 V, read from Energizer Figure 6."
                if key == "heartbeat":
                    changes = "Original pressure–volume schematic. The loop geometry is illustrative."
                provenance = {}
                if icon_names:
                    provenance["icons"] = {"names": icon_names, "source": LUCIDE_SOURCE,
                                           "license": "ISC (Feather portions MIT)"}
            sync(file, jpeg(image, 88), check)
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            sync(file.replace("images/", "images/thumbs/"), jpeg(image, 86), check)
            credits.append({"file": file, "title": caption, "author": author, "source": source,
                            "license": license_name, "license_url": license_url, "changes": changes, **provenance})
    manifest = {"note": "Image credits for the Energy scale. Rebuild with scripts/build_energy_images.py.",
                "icon_archive": {"url": LUCIDE, "sha256": LUCIDE_SHA,
                                 "notice": "images/credits/energy-lucide-LICENSE.txt"},
                "feather_license": {"url": FEATHER_LICENSE, "sha256": FEATHER_LICENSE_SHA,
                                    "notice": "images/credits/energy-feather-LICENSE.txt"},
                "images": credits}
    sync("images/credits/energy.json", (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode(), check)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True, help="Directory for SHA-256 pinned source bytes.")
    parser.add_argument("--check", action="store_true", help="Fail if committed assets differ from a fresh render.")
    options = parser.parse_args()
    build(options.cache_dir, options.check)
