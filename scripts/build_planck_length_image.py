"""Draw the Planck length item image: four glass spheres, each a close-up of a point in the last.

The Planck length is a scale built from constants, not an object, so the picture shows the way
down to it: an atom's electron cloud, a carbon-12 nucleus, a proton with its three quarks, and,
twenty powers of ten further in, empty space holding one short span. Soft cones join each marked
point to the sphere that enlarges it. No text: the item's own panel names and sizes everything.
Original CC0 artwork; credits in images/credits/length.json.

    ./venv/bin/python scripts/build_planck_length_image.py

Writes images/length_planck_length.jpg (1600 x 760) and images/thumbs/length_planck_length.jpg.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
W, H, SS = 1600, 760, 2
FLOOR = 640                                    # where the spheres rest (output pixels)
LIGHT = np.array([-0.5, -0.62, 0.6])           # studio key light, upper left, towards the viewer
LIGHT = LIGHT / np.linalg.norm(LIGHT)

# Spheres: centre x and radius; each rests on the floor.
SPHERES = [(265, 215), (700, 180), (1065, 158), (1385, 142)]
# The point in each sphere that the next one enlarges (offset in units of the sphere's radius).
SPOTS = [((0.0, 0.0), 0.05), ((0.0, 0.0), 0.14), ((0.0, 0.0), 0.035)]


def s(v):
    return v * SS


def grid(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return x, y


def over(base, color, alpha):
    a = np.clip(alpha, 0, 1)[..., None]
    return base * (1 - a) + np.asarray(color, np.float32) * a


def blur(alpha, radius):
    img = Image.fromarray(np.clip(alpha * 255, 0, 255).astype(np.uint8))
    return np.asarray(img.filter(ImageFilter.GaussianBlur(radius)), np.float32) / 255


def studio(w, h):
    """A seamless paper sweep: a soft wall that curves into the floor, lit from the upper left."""
    x, y = grid(w, h)
    t = np.clip((y - s(FLOOR - 260)) / s(360), 0, 1)
    wall = np.array([226, 224, 221], np.float32)
    floor = np.array([241, 239, 236], np.float32)
    base = wall * (1 - t[..., None] ** 1.5) + floor * (t[..., None] ** 1.5)
    glow = np.exp(-(((x - w * 0.28) / (w * 0.55)) ** 2 + ((y - h * 0.15) / (h * 0.9)) ** 2))
    base = base * (0.9 + 0.12 * glow[..., None])
    vignette = np.hypot((x - w / 2) / w, (y - h / 2) / h)
    return base * (1 - 0.16 * vignette[..., None] ** 2)


# --- What each sphere holds, drawn into a flat layer clipped to the sphere -------------------

def sphere_shade(layer, cx, cy, rad, color, spec=0.35):
    """A small lit sphere (a nucleon or quark) on a layer."""
    h, w = layer.shape[:2]
    x0, x1 = max(0, int(cx - rad - 2)), min(w, int(cx + rad + 3))
    y0, y1 = max(0, int(cy - rad - 2)), min(h, int(cy + rad + 3))
    y, x = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    nx, ny = (x - cx) / rad, (y - cy) / rad
    d2 = nx ** 2 + ny ** 2
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    lam = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1)
    shade = np.asarray(color, np.float32) * (0.32 + 0.72 * lam)[..., None] + 255 * (spec * lam ** 30)[..., None]
    edge = np.clip((1 - np.sqrt(d2)) * rad / 1.3, 0, 1)
    region = layer[y0:y1, x0:x1]
    region[:] = region * (1 - edge[..., None]) + np.clip(shade, 0, 255) * edge[..., None]


def atom(layer, alpha, cx, cy, r):
    x, y = grid(layer.shape[1], layer.shape[0])
    dx, dy = (x - cx) / r, (y - cy) / r
    rho = np.hypot(dx, dy)
    cloud = np.exp(-rho / 0.2) + (dx ** 2) * np.exp(-rho / 0.17) * 30 + (dy ** 2) * np.exp(-rho / 0.17) * 12
    density = np.clip(cloud, 0, 1) ** 0.8
    layer[:] = over(layer, (66, 108, 168), density * 0.85)
    alpha[:] = np.maximum(alpha, density * 0.85)
    core = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s(1.8) ** 2))
    layer[:] = over(layer, (160, 56, 46), core * 1.5)


def nucleus(layer, alpha, cx, cy, r):
    rng = np.random.default_rng(12)
    rad = r * 0.2
    points = []
    while len(points) < 12:
        v = rng.normal(size=3)
        v = v / np.linalg.norm(v) * rng.uniform(0, 1) ** (1 / 3) * r * 0.46
        if all(np.linalg.norm(v - u) > rad * 1.6 for u in points):
            points.append(v)
    mean = np.mean(points, axis=0)
    points = sorted((v - mean for v in points), key=lambda v: v[2])
    for i, v in enumerate(points):
        color = (176, 70, 58) if i % 2 == 0 else (112, 130, 152)
        sphere_shade(layer, cx + v[0], cy + v[1], rad, color)


def proton(layer, alpha, cx, cy, r):
    x, y = grid(layer.shape[1], layer.shape[0])
    rho = np.hypot(x - cx, y - cy) / r
    density = np.exp(-rho * 3.0) * (1 + rho * 3.0)
    layer[:] = over(layer, (184, 82, 66), density * 0.6)
    quarks = [(-0.3, -0.2), (0.31, -0.12), (0.02, 0.33)]
    strands = Image.new('L', (layer.shape[1], layer.shape[0]), 0)
    draw = ImageDraw.Draw(strands)
    for i in range(3):
        (ax, ay), (bx, by) = quarks[i], quarks[(i + 1) % 3]
        nx, ny = -(by - ay), bx - ax
        n = np.hypot(nx, ny)
        pts = []
        for t in np.linspace(0, 1, 120):
            wave = np.sin(t * np.pi * 10) * r * 0.028 * np.sin(t * np.pi)
            pts.append((cx + r * (ax + (bx - ax) * t) + nx / n * wave, cy + r * (ay + (by - ay) * t) + ny / n * wave))
        draw.line(pts, fill=255, width=int(s(2.4)))
    glow = np.asarray(strands.filter(ImageFilter.GaussianBlur(s(1.2))), np.float32) / 255
    layer[:] = over(layer, (200, 96, 74), np.clip(glow * 1.4, 0, 1) * 0.9)
    for (qx, qy), color in zip(quarks, [(168, 50, 40), (168, 50, 40), (62, 86, 134)]):
        sphere_shade(layer, cx + qx * r, cy + qy * r, r * 0.075, color, spec=0.5)


def planck(layer, alpha, cx, cy, r):
    """Empty space and one short, faintly glowing span with end caps."""
    half, cap = r * 0.38, r * 0.07
    lines = Image.new('L', (layer.shape[1], layer.shape[0]), 0)
    draw = ImageDraw.Draw(lines)
    width = int(s(2.6))
    draw.line([(cx - half, cy), (cx + half, cy)], fill=255, width=width)
    for ex in (cx - half, cx + half):
        draw.line([(ex, cy - cap), (ex, cy + cap)], fill=255, width=width)
    ink = np.asarray(lines, np.float32) / 255
    halo = np.asarray(lines.filter(ImageFilter.GaussianBlur(s(9))), np.float32) / 255
    layer[:] = over(layer, (96, 140, 214), np.clip(halo * 3.2, 0, 1) * 0.75)
    layer[:] = over(layer, (34, 40, 52), ink)


# --- Glass ----------------------------------------------------------------------------------

def glass(canvas, cx, cy, r, fill):
    """A clear glass sphere holding what fill() draws: rim, inner shade, highlights."""
    h, w = canvas.shape[:2]
    x, y = grid(w, h)
    nx, ny = (x - cx) / r, (y - cy) / r
    rho = np.hypot(nx, ny)
    edge = np.clip((1 - rho) * r / 1.5, 0, 1)

    # Inside: the backdrop seen through the glass, a touch lighter, darker low down.
    inner = canvas * 0.92 + np.array([252, 252, 252], np.float32) * 0.08
    inner = inner * (1 - 0.07 * np.clip(ny + 0.2, 0, 1.2)[..., None])
    layer, alpha = inner.copy(), np.zeros((h, w), np.float32)
    fill(layer, alpha, cx, cy, r * 0.82)
    # Contents dim slightly towards the rim, as if seen through more glass.
    layer = inner + (layer - inner) * np.clip(1.15 - rho ** 3, 0, 1)[..., None]

    # Fresnel rim: the edge reflects more of the bright room.
    fres = np.clip(rho, 0, 1) ** 5
    layer = over(layer, (255, 255, 255), fres * 0.55)
    layer = over(layer, (70, 74, 82), np.clip((rho - 0.965) / 0.035, 0, 1) * 0.55)
    # Key-light highlight, upper left, and a softer bounce from the floor, lower right.
    hx, hy = nx + 0.42, ny + 0.5
    spot = np.exp(-((hx / 0.2) ** 2 + (hy / 0.12) ** 2))
    layer = over(layer, (255, 255, 255), spot * 0.85)
    bounce = np.exp(-(((nx - 0.35) / 0.42) ** 2 + ((ny - 0.78) / 0.12) ** 2)) * (rho < 0.98)
    layer = over(layer, (255, 255, 255), bounce * 0.35)
    canvas[:] = canvas * (1 - edge[..., None]) + layer * edge[..., None]


def shadow(canvas, cx, r):
    """A soft contact shadow and a longer cast shadow away from the light."""
    h, w = canvas.shape[:2]
    x, y = grid(w, h)
    fy = s(FLOOR)
    contact = np.exp(-(((x - cx) / (r * 0.62)) ** 2 + ((y - fy) / (r * 0.07)) ** 2))
    cast = np.exp(-(((x - cx - r * 0.55) / (r * 1.15)) ** 2 + ((y - fy - r * 0.05) / (r * 0.16)) ** 2))
    canvas[:] = canvas * (1 - (0.42 * contact + 0.16 * cast))[..., None]


def cone(canvas, p, pr, q, qr):
    """A faint wedge from a marked point to the sphere that enlarges it."""
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    d = np.hypot(dx, dy)
    a = np.arctan2(dy, dx)
    b = np.arccos(np.clip((pr - qr) / d, -1, 1))
    pts = []
    for sign in (1, -1):
        t = a + sign * b
        pts += [(x1 + pr * np.cos(t), y1 + pr * np.sin(t)), (x2 + qr * np.cos(t), y2 + qr * np.sin(t))]
    poly = [pts[0], pts[1], pts[3], pts[2]]
    h, w = canvas.shape[:2]
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    m = blur(np.asarray(mask, np.float32) / 255, s(1.5))
    canvas[:] = over(canvas, (120, 140, 170), m * 0.1)
    edges = Image.new('L', (w, h), 0)
    draw = ImageDraw.Draw(edges)
    draw.line([pts[0], pts[1]], fill=255, width=int(s(1)))
    draw.line([pts[2], pts[3]], fill=255, width=int(s(1)))
    canvas[:] = over(canvas, (110, 118, 132), np.asarray(edges, np.float32) / 255 * 0.35)


def ring(canvas, cx, cy, rad):
    h, w = canvas.shape[:2]
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=255, width=int(s(1.6)))
    canvas[:] = over(canvas, (40, 46, 58), np.asarray(mask, np.float32) / 255 * 0.8)


def main():
    w, h = int(s(W)), int(s(H))
    canvas = studio(w, h)
    centres = [(s(cx), s(FLOOR - r), s(r)) for cx, r in SPHERES]
    for cx, _, r in centres:
        shadow(canvas, cx, r)
    # Cones run behind the spheres, from each marked point to the next sphere.
    spots = []
    for (cx, cy, r), ((ox, oy), size) in zip(centres, SPOTS):
        spots.append((cx + ox * r * 0.82, cy + oy * r * 0.82, max(s(3), size * r * 0.82)))
    for (px, py, pr), (qx, qy, qr) in zip(spots, centres[1:]):
        cone(canvas, (px, py), pr, (qx, qy), qr)
    for (cx, cy, r), fill in zip(centres, [atom, nucleus, proton, planck]):
        glass(canvas, cx, cy, r, fill)
    for px, py, pr in spots:
        ring(canvas, px, py, pr)

    out = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    out.save(ROOT / 'images/length_planck_length.jpg', quality=88, optimize=True)
    out.resize((300, round(300 * H / W)), Image.LANCZOS).save(
        ROOT / 'images/thumbs/length_planck_length.jpg', quality=84, optimize=True)
    print('wrote', out.size)


if __name__ == '__main__':
    main()
