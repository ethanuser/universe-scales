"""Draw the Planck length item image: a zoom from an atom to the Planck length.

The Planck length is not an object, so the image shows where it sits: an atom, its nucleus, one
proton inside it, and then, twenty powers of ten further in, a bare span the size of the Planck
length. Each step is a circular close-up of a point in the one before, joined by zoom lines that
carry the magnification. Original CC0 artwork; credits in images/credits/length.json.

    ./venv/bin/python scripts/build_planck_length_image.py

Writes images/length_planck_length.jpg (1600 x 760) and images/thumbs/length_planck_length.jpg.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H, SS = 1600, 760, 2          # output size and supersampling factor
GROUND = (244, 242, 238)          # neutral paper
INK = (38, 42, 48)
DIM = (118, 122, 130)
LINE = (170, 172, 176)
FONT = '/System/Library/Fonts/Supplemental/Arial Unicode.ttf'

# Panels: centre x, centre y, radius (output pixels), label, size.
PANELS = [
    (250, 345, 205, 'atom', '10⁻¹⁰ m'),
    (668, 345, 170, 'nucleus', '10⁻¹⁴ m'),
    (1032, 345, 150, 'proton', '10⁻¹⁵ m'),
    (1380, 345, 150, 'Planck length', '1.6 × 10⁻³⁵ m'),
]
# Where each panel zooms in from the one before (offset from that panel's centre) and the
# radius of the marked spot, plus the magnification written over the zoom lines.
SPOTS = [((0, 0), 12, '× 10⁴'), ((26, -30), 22, '× 10'), ((0, 0), 6, '× 10²⁰')]


def s(v):
    return int(round(v * SS))


def disc_mask(cx, cy, r, size):
    y, x = np.mgrid[0:size[1], 0:size[0]]
    return ((x - cx) ** 2 + (y - cy) ** 2) <= r * r


def blend(base, color, alpha):
    a = alpha[..., None]
    return base * (1 - a) + np.array(color, float) * a


def atom(img, cx, cy, r):
    """A hydrogen-like electron cloud (1s density plus faint 2p lobes) round a point nucleus."""
    h, w = img.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = (x - cx) / r, (y - cy) / r
    rho = np.hypot(dx, dy)
    cloud = np.exp(-rho / 0.2)
    p = (dx ** 2) * np.exp(-rho / 0.17) * 30            # 2p_x lobes
    q = (dy ** 2) * np.exp(-rho / 0.17) * 12            # fainter 2p_y lobes
    density = np.clip(cloud + p + q, 0, 1) ** 0.8 * (rho <= 1)
    img[:] = blend(img, (72, 112, 166), density * 0.82)
    nucleus = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s(1.6) ** 2))
    img[:] = blend(img, (150, 58, 50), np.clip(nucleus * 1.4, 0, 1))


def sphere(img, cx, cy, rad, color, light=(-0.45, -0.6, 0.66)):
    h, w = img.shape[:2]
    x0, x1 = max(0, int(cx - rad - 2)), min(w, int(cx + rad + 3))
    y0, y1 = max(0, int(cy - rad - 2)), min(h, int(cy + rad + 3))
    y, x = np.mgrid[y0:y1, x0:x1].astype(float)
    nx, ny = (x - cx) / rad, (y - cy) / rad
    d2 = nx ** 2 + ny ** 2
    inside = d2 <= 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    lx, ly, lz = light
    norm = np.sqrt(lx * lx + ly * ly + lz * lz)
    lam = np.clip((nx * lx + ny * ly + nz * lz) / norm, 0, 1)
    spec = lam ** 28 * 0.35
    base = np.array(color, float)
    shade = base * (0.38 + 0.68 * lam)[..., None] + 255 * spec[..., None]
    edge = np.clip((1 - np.sqrt(d2)) * rad / 1.2, 0, 1) * inside       # anti-aliased rim
    region = img[y0:y1, x0:x1]
    region[:] = region * (1 - edge[..., None]) + np.clip(shade, 0, 255) * edge[..., None]


def nucleus(img, cx, cy, r):
    """A carbon-12 nucleus: six protons and six neutrons packed in a ball, drawn back to front."""
    rng = np.random.default_rng(12)
    rad = r * 0.2
    points = []
    while len(points) < 12:
        v = rng.normal(size=3)
        v = v / np.linalg.norm(v) * rng.uniform(0.0, 1.0) ** (1 / 3) * r * 0.46
        if all(np.linalg.norm(v - u) > rad * 1.6 for u in points):
            points.append(v)
    mean = np.mean(points, axis=0)
    points = [v - mean for v in points]
    points.sort(key=lambda v: v[2])
    kinds = [i % 2 for i in range(12)]
    for v, kind in zip(points, kinds):
        color = (178, 74, 64) if kind == 0 else (118, 134, 154)
        sphere(img, cx + v[0], cy + v[1], rad, color)
    return points[-1] if kinds[-1] == 0 else points[-2]


def proton(img, cx, cy, r):
    """A proton's charge cloud (dipole-like falloff) with three quarks joined by gluon strands."""
    h, w = img.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(float)
    rho = np.hypot(x - cx, y - cy) / r
    density = np.exp(-rho * 3.2) * (1 + rho * 3.2) * (rho <= 1)
    img[:] = blend(img, (176, 84, 70), np.clip(density, 0, 1) * 0.55)
    quarks = [(-0.28, -0.2), (0.3, -0.12), (0.02, 0.32)]
    layer = Image.new('L', (w, h), 0)
    draw = ImageDraw.Draw(layer)
    for i in range(3):
        (ax, ay), (bx, by) = quarks[i], quarks[(i + 1) % 3]
        pts = []
        for t in np.linspace(0, 1, 90):
            px = cx + r * (ax + (bx - ax) * t)
            py = cy + r * (ay + (by - ay) * t)
            nx, ny = -(by - ay), (bx - ax)
            n = np.hypot(nx, ny)
            wave = np.sin(t * np.pi * 9) * r * 0.025 * np.sin(t * np.pi)
            pts.append((px + nx / n * wave, py + ny / n * wave))
        draw.line(pts, fill=150, width=s(1.6))
    gl = np.asarray(layer.filter(ImageFilter.GaussianBlur(s(0.6))), float) / 255
    img[:] = blend(img, (120, 46, 40), gl * 0.8)
    for (qx, qy), color in zip(quarks, [(150, 52, 44), (150, 52, 44), (70, 90, 128)]):
        sphere(img, cx + qx * r, cy + qy * r, r * 0.07, color)


def planck(img, cx, cy, r, draw):
    """Empty space with one short span: the Planck length, at the scale of this close-up."""
    half = r * 0.42
    width = s(3)
    draw.line([(cx - half, cy), (cx + half, cy)], fill=INK, width=width)
    for ex in (cx - half, cx + half):
        draw.line([(ex, cy - s(11)), (ex, cy + s(11))], fill=INK, width=width)


def tangents(c1, r1, c2, r2):
    """The two outer tangent lines from a small circle to a larger one."""
    (x1, y1), (x2, y2) = c1, c2
    dx, dy = x2 - x1, y2 - y1
    d = np.hypot(dx, dy)
    a = np.arctan2(dy, dx)
    b = np.arccos(np.clip((r1 - r2) / d, -1, 1))
    lines = []
    for sign in (1, -1):
        t = a + sign * b
        lines.append(((x1 + r1 * np.cos(t), y1 + r1 * np.sin(t)), (x2 + r2 * np.cos(t), y2 + r2 * np.sin(t))))
    return lines


def main():
    size = (s(W), s(H))
    canvas = np.zeros((size[1], size[0], 3), float) + np.array(GROUND, float)
    # A soft vignette keeps the ground from looking flat.
    y, x = np.mgrid[0:size[1], 0:size[0]].astype(float)
    vig = np.hypot((x - size[0] / 2) / size[0], (y - size[1] / 2) / size[1])
    canvas *= (1 - 0.06 * vig ** 2)[..., None]

    # Panel faces, each a slightly lighter disc with a hairline rim.
    faces = []
    for cx, cy, r, *_ in PANELS:
        face = np.zeros_like(canvas) + np.array((251, 250, 247), float)
        faces.append((s(cx), s(cy), s(r), face))
    atom(faces[0][3], faces[0][0], faces[0][1], faces[0][2])
    spot2 = nucleus(faces[1][3], faces[1][0], faces[1][1], faces[1][2])
    proton(faces[2][3], faces[2][0], faces[2][1], faces[2][2])

    # Zoom lines go under the panels.
    img = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(img)
    font_small = ImageFont.truetype(FONT, s(19))
    spots = [(PANELS[0][0], PANELS[0][1]), (PANELS[1][0] + spot2[0] / SS, PANELS[1][1] + spot2[1] / SS),
             (PANELS[2][0], PANELS[2][1])]
    uppers = []
    for i, ((_, spot_r, factor), (sx, sy)) in enumerate(zip(SPOTS, spots)):
        nx, ny, nr = PANELS[i + 1][:3]
        lines = tangents((s(sx), s(sy)), s(spot_r), (s(nx), s(ny)), s(nr))
        uppers.append(min(lines, key=lambda l: l[1][1]))
        for a, b in lines:
            draw.line([a, b], fill=LINE, width=s(1.2))
        draw.ellipse([s(sx - spot_r), s(sy - spot_r), s(sx + spot_r), s(sy + spot_r)], outline=INK, width=s(1.6))

    base = np.asarray(img, float)
    for cx, cy, r, face in faces:
        mask = disc_mask(cx, cy, r, size).astype(float)
        mask = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), float) / 255
        base = base * (1 - mask[..., None]) + face * mask[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(img)
    for cx, cy, r, *_ in PANELS:
        draw.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], outline=(150, 152, 156), width=s(1.4))
    planck(None, s(PANELS[3][0]), s(PANELS[3][1]), s(PANELS[3][2]), draw)
    # The marked spots sit over the faces too.
    for (_, spot_r, factor), (sx, sy) in zip(SPOTS, spots):
        draw.ellipse([s(sx - spot_r), s(sy - spot_r), s(sx + spot_r), s(sy + spot_r)], outline=INK, width=s(1.6))

    # Magnifications over the zoom lines, names and sizes under the panels.
    font_label = ImageFont.truetype(FONT, s(27))
    font_size = ImageFont.truetype(FONT, s(21))
    # Each magnification sits over the open stretch of its upper zoom line, between the panels.
    for i, ((a, b), (_, _, factor)) in enumerate(zip(uppers, SPOTS)):
        (px, py, pr), (qx, qy, qr) = PANELS[i][:3], PANELS[i + 1][:3]
        open_part = [t for t in np.linspace(0, 1, 400)
                     if np.hypot((a[0] + (b[0] - a[0]) * t) / SS - px, (a[1] + (b[1] - a[1]) * t) / SS - py) > pr + 4
                     and np.hypot((a[0] + (b[0] - a[0]) * t) / SS - qx, (a[1] + (b[1] - a[1]) * t) / SS - qy) > qr + 4]
        t = (open_part[0] + open_part[-1]) / 2 if open_part else 0.5
        mx, my = (a[0] + (b[0] - a[0]) * t) / SS, (a[1] + (b[1] - a[1]) * t) / SS
        draw.text((s(mx), s(my - 14)), factor, font=font_small, fill=DIM, anchor='ms')
    for cx, cy, r, name, value in PANELS:
        draw.text((s(cx), s(cy + 205 + 52)), name, font=font_label, fill=INK, anchor='ms')
        draw.text((s(cx), s(cy + 205 + 84)), value, font=font_size, fill=DIM, anchor='ms')
    lx, ly = PANELS[3][0], PANELS[3][1] - 26
    draw.text((s(lx - 4), s(ly)), 'ℓ', font=ImageFont.truetype(FONT, s(28)), fill=INK, anchor='ms')
    draw.text((s(lx + 7), s(ly + 6)), 'P', font=ImageFont.truetype(FONT, s(17)), fill=INK, anchor='ms')

    out = img.resize((W, H), Image.LANCZOS)
    out.save(ROOT / 'images/length_planck_length.jpg', quality=88, optimize=True)
    thumb = out.resize((300, round(300 * H / W)), Image.LANCZOS)
    thumb.save(ROOT / 'images/thumbs/length_planck_length.jpg', quality=84, optimize=True)
    print('wrote', out.size, thumb.size)


if __name__ == '__main__':
    main()
