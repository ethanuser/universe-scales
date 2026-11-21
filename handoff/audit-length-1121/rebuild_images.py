#!/usr/bin/env python3
"""Render original CC0 Length diagrams and their 300 px-wide thumbnails."""
import argparse
from io import BytesIO
from math import cos, pi, radians, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

IMAGES = Path(__file__).resolve().parents[2] / "images"
SIZE = (1200, 730)
BACKGROUND = "#0d192d"
TEXT = "#f2f6ff"
SECONDARY = "#b5c8df"
GRID = "#405879"
CYAN = "#7ce7ef"

WAVES = {
    "gamma_ray_wavelength": ("Gamma ray", "Cobalt-60 decay line", "1.057 pm", "#f4a1d9"),
    "1_mev_neutrino_wavelength": ("Neutrino", "Matter wave at 1 MeV", "1.240 pm", "#dec8ff"),
    "x_ray_wavelength": ("X-ray", "Copper K-alpha 1 line", "0.15406 nm", "#a9b4ff"),
    "uv_wavelength": ("Ultraviolet", "Low-pressure mercury line", "253.7 nm", "#b6a0ff"),
    "visible_light_wavelength": ("Visible light", "Green light in vacuum", "500 nm", "#99f4cb"),
    "infrared_wavelength": ("Infrared", "Thermal peak for a 310 K blackbody", "9.35 micrometers", "#ffb182"),
    "microwave_wavelength": ("Microwave", "2.45 GHz in free space", "12.24 cm", "#fecc80"),
    "radio_wavelength": ("Radio", "100 MHz in free space", "3.00 m", "#f6df8a"),
}


def label(draw, point, text, size, fill=TEXT, anchor="lt"):
    draw.text(point, text, font=ImageFont.load_default(size=size), fill=fill, anchor=anchor)


def panel(title, subtitle):
    image = Image.new("RGB", SIZE, BACKGROUND)
    draw = ImageDraw.Draw(image)
    label(draw, (74, 56), title, 66)
    label(draw, (76, 140), subtitle, 37, SECONDARY)
    return image, draw


def span(draw, left, right, y, caption, color=CYAN):
    draw.line((left, y, right, y), fill=color, width=4)
    for x in (left, right):
        draw.line((x, y - 17, x, y + 17), fill=color, width=4)
    label(draw, ((left + right) / 2, y + 27), caption, 51, color, "mt")


def wave(title, subtitle, measurement, color):
    image, draw = panel(title, subtitle)
    left, center_y, period = 105, 364, 490
    draw.line((left, center_y, SIZE[0] - left, center_y), fill=GRID, width=3)
    line = [(left + offset, center_y - 103 * sin(2 * pi * offset / period))
            for offset in range(SIZE[0] - 2 * left + 1)]
    draw.line(line, fill=color, width=8)
    first_peak = left + period / 4
    for x in (first_peak, first_peak + period):
        draw.line((x, center_y - 103, x, 547), fill=GRID, width=3)
        draw.circle((x, center_y - 103), 9, fill=color)
    span(draw, first_peak, first_peak + period, 547, measurement, color)
    return image


def stream():
    image, draw = panel("Magellanic Stream", "Trailing hydrogen stream")
    center_x, center_y, radius = 600, 490, 275
    start, end = 200, 340
    box = (center_x - radius, center_y - radius, center_x + radius, center_y + radius)
    draw.arc(box, start, end, fill=CYAN, width=13)
    for angle in (start, end):
        x = center_x + radius * cos(radians(angle))
        y = center_y + radius * sin(radians(angle))
        draw.line((center_x, center_y, x, y), fill=GRID, width=4)
        draw.circle((x, y), 9, fill=CYAN)
    label(draw, (600, 320), "140° on the sky", 42, TEXT, "mt")
    draw.circle((center_x, center_y), 10, fill=SECONDARY)
    label(draw, (600, 516), "55 kpc assumed distance", 34, SECONDARY, "mt")
    label(draw, (600, 581), "About 440,000 light-years along the arc", 37, CYAN, "mt")
    label(draw, (600, 646), "Illustrative geometry", 29, SECONDARY, "mt")
    return image


def astronomical_unit():
    image, draw = panel("Astronomical unit", "Close to the distance from the Sun to Earth")
    for x, name, color, radius in [(180, "Sun", "#ffd479", 43), (1020, "Earth", CYAN, 29)]:
        draw.circle((x, 354), radius, fill=color)
        label(draw, (x, 415), name, 39, TEXT, "mt")
    span(draw, 180, 1020, 516, "149,597,870,700 m")
    label(draw, (600, 648), "Center to center. Body sizes enlarged.", 29, SECONDARY, "mt")
    return image


def solar_system():
    image, draw = panel("Solar System", "Pluto's orbital span")
    origin_x, origin_y = 636, 375
    scale = 11.2  # pixels per astronomical unit along the major axis
    for semimajor, eccentricity, color, width in [(30.07, 0, "#6489b1", 4), (39.48, 0.249, CYAN, 6)]:
        a = semimajor * scale
        b = a * (1 - eccentricity**2)**0.5
        center_x = origin_x - a * eccentricity
        # Compress the vertical axis as in an oblique projected view.
        draw.ellipse((center_x - a, origin_y - b * 0.32, center_x + a, origin_y + b * 0.32),
                     outline=color, width=width)
    draw.circle((origin_x, origin_y), 12, fill="#ffd479")
    label(draw, (origin_x + 22, origin_y - 13), "Sun", 32)
    label(draw, (473, 427), "Neptune", 29, SECONDARY)
    span(draw, origin_x - 39.48 * 1.249 * scale, origin_x + 39.48 * 0.751 * scale, 543, "About 80 au")
    label(draw, (600, 661), "Schematic projected orbits", 29, SECONDARY, "mt")
    return image


def jpeg(image):
    output = BytesIO()
    image.save(output, "JPEG", quality=91, optimize=True, progressive=True)
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    images = {name: wave(*values) for name, values in WAVES.items()}
    images.update(magellanic_stream=stream(), astronomical_unit=astronomical_unit(), solar_system=solar_system())
    for name, image in images.items():
        full = IMAGES / f"length_{name}.jpg"
        thumbnail = image.resize((300, round(image.height / 4)), Image.Resampling.LANCZOS)
        for path, item in [(full, image), (IMAGES / "thumbs" / full.name, thumbnail)]:
            data = jpeg(item)
            if args.check:
                if path.read_bytes() != data:
                    raise SystemExit(f"Outdated image: {path}")
            else:
                path.write_bytes(data)


if __name__ == "__main__":
    main()
