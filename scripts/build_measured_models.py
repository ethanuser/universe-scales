#!/usr/bin/env python3
"""Build Length models that have no public 3D source, from published measurements.

    ./venv/bin/python scripts/build_measured_models.py OUT_DIR [name ...]

Each model's geometry is set by cited numbers (see SOURCES and the matching
content/visualizations/models/sources/*.md); nothing is scaled by eye.

- great-pyramid: original Khufu pyramid, base 230.33 m, height 146.6 m (Petrie 1883;
  Lehner & Hawass 2017). Smooth Tura-limestone casing as built.
- inner-core: Earth's inner core, radius 1221.5 km (PREM, Dziewonski & Anderson 1981),
  cut open to the innermost inner core, radius ~650 km (Stephenson, Tkalcic & Sambridge 2021).
- kola-borehole: SG-3 rock column, 12,262 m, with the Proterozoic Pechenga complex over the
  Archean basement at 6,842 m (Kozlovsky 1984) and the bottom-hole temperature of ~180 C.
- dvd-tracks / bluray-tracks: three tracks of pits at the format track pitch, channel bit
  length and run-length limits (ECMA-267 DVD; Blu-ray Disc Association white paper 2018).
- ton618-horizon: Schwarzschild horizon for 4.07e10 solar masses (Ge et al. 2019), with
  Neptune's orbit and the heliopause where Voyager 1 crossed it, to the same scale.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geo_glb_common import GLB  # noqa: E402


def flat(triangles):
    """Triangles (n, 3, 3) -> positions, indices, flat normals (one normal per face)."""
    tri = np.asarray(triangles, dtype=np.float64).reshape(-1, 3, 3)
    normal = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-12)
    return tri.reshape(-1, 3), np.arange(len(tri) * 3), np.repeat(normal, 3, axis=0)


def box(x0, x1, y0, y1, z0, z1):
    """Twelve outward-facing triangles of an axis-aligned box."""
    p = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    quads = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return [tri for a, b, c, d in quads for tri in ((p[a], p[b], p[c]), (p[a], p[c], p[d]))]


def sphere(radius, rings=48, segments=96, keep=lambda theta, phi: True):
    """Smooth UV sphere; `keep(theta, phi)` drops quads (theta polar, phi azimuth) for cutaways."""
    positions, normals, indices = [], [], []
    for i in range(rings + 1):
        theta = math.pi * i / rings
        for j in range(segments + 1):
            phi = 2 * math.pi * j / segments
            n = (math.sin(theta) * math.cos(phi), math.cos(theta), math.sin(theta) * math.sin(phi))
            normals.append(n)
            positions.append(tuple(radius * c for c in n))
    for i in range(rings):
        for j in range(segments):
            if not keep(math.pi * (i + 0.5) / rings, 2 * math.pi * (j + 0.5) / segments):
                continue
            a = i * (segments + 1) + j
            b, c, d = a + 1, a + segments + 1, a + segments + 2
            indices += [a, c, b, b, c, d]
    return np.array(positions), np.array(indices), np.array(normals)


def ring(radius, width, z, segments=256):
    """A flat annulus in the xy plane at depth z, facing +z."""
    positions, indices = [], []
    for j in range(segments + 1):
        a = 2 * math.pi * j / segments
        for r in (radius - width / 2, radius + width / 2):
            positions.append((r * math.cos(a), r * math.sin(a), z))
    for j in range(segments):
        a = 2 * j
        indices += [a, a + 1, a + 2, a + 1, a + 3, a + 2]
    return np.array(positions), np.array(indices), np.tile([0.0, 0.0, 1.0], (len(positions), 1))


def great_pyramid(path):
    import io
    from PIL import Image, ImageDraw
    half, height, courses = 230.33 / 2, 146.6, 210
    apex = (0, height, 0)
    corners = [(-half, 0, -half), (half, 0, -half), (half, 0, half), (-half, 0, half)]
    faces = [(corners[(k + 1) % 4], corners[k], apex) for k in range(4)]
    faces += [(corners[0], corners[1], corners[2]), (corners[0], corners[2], corners[3])]
    # About 210 stone courses (Lehner & Hawass); drawn evenly spaced as faint joints. The real
    # courses thin from ~1.5 m near the base to ~0.6 m higher up.
    image = Image.new("RGB", (8, 2048), (205, 186, 150))
    draw = ImageDraw.Draw(image)
    for k in range(1, courses):
        y = round(2048 * (1 - k / courses))
        draw.line([(0, y), (8, y)], fill=(178, 158, 124))
    buffer = io.BytesIO(); image.save(buffer, "PNG")
    glb = GLB("Universe Scales measured-model builder")
    casing = glb.material("Tura limestone casing", color=(0.92, 0.88, 0.80, 1), rough=0.9,
                          texture=glb.texture(buffer.getvalue(), "image/png"))
    pos, idx, nrm = flat(faces)
    uvs = np.stack([np.full(len(pos), 0.5), 1 - pos[:, 1] / height], axis=1)
    glb.mesh_node("pyramid", [glb.primitive(pos, idx, casing, normals=nrm, uvs=uvs)])
    glb.label_node("height", (0, height * 1.06, 0), "146.6 m as built", labelRole="dimension")
    return glb.write(path), {"reference_size": height, "measure_axis": "y"}


def inner_core(path):
    radius, innermost = 1221.5, 650.0
    glb = GLB("Universe Scales measured-model builder")
    shell = glb.material("inner core (solid iron-nickel)", color=(0.86, 0.55, 0.26, 1), rough=0.55, metal=0.35,
                         emissive=(0.35, 0.12, 0.02))
    inner = glb.material("innermost inner core", color=(1.0, 0.82, 0.45, 1), rough=0.5, metal=0.3,
                         emissive=(0.55, 0.32, 0.08))
    cut = glb.material("cut face", color=(0.93, 0.62, 0.30, 1), rough=0.7, emissive=(0.30, 0.10, 0.02))
    # Remove the quarter facing the default camera (x > 0, z > 0) to show the inside.
    open_quarter = lambda theta, phi: not (math.cos(phi) > 0 and math.sin(phi) > 0)
    pos, idx, nrm = sphere(radius, keep=open_quarter)
    glb.mesh_node("inner core", [glb.primitive(pos, idx, shell, normals=nrm)])
    pos, idx, nrm = sphere(innermost, rings=32, segments=64, keep=open_quarter)
    glb.mesh_node("innermost inner core", [glb.primitive(pos, idx, inner, normals=nrm)])
    # The two cut faces: half-disks in the x=0 plane (z > 0) and z=0 plane (x > 0), with the
    # innermost core drawn as a lighter disk on each.
    for name, axis in (("cut face x", 0), ("cut face z", 2)):
        for r0, r1, material in ((innermost, radius, cut), (0.0, innermost, inner)):
            positions, indices = [], []
            steps = 96
            for k in range(steps + 1):
                t = math.pi * k / steps - math.pi / 2
                for r in (r0, r1):
                    u, y = r * math.cos(t), r * math.sin(t)
                    positions.append((0.0, y, u) if axis == 0 else (u, y, 0.0))
            for k in range(steps):
                a = 2 * k
                indices += [a, a + 2, a + 1, a + 1, a + 2, a + 3]
            normal = (-1.0, 0.0, 0.0) if axis == 0 else (0.0, 0.0, -1.0)
            positions = np.array(positions)
            # Offset the innermost disk a hair forward of the outer face to avoid z-fighting.
            if r0 == 0.0:
                positions += np.array(normal) * -0.5
            glb.mesh_node(name, [glb.primitive(positions, np.array(indices), material,
                                               normals=np.tile(normal, (len(positions), 1)))])
    glb.label_node("innermost", (innermost * 0.5, innermost * 0.15, innermost * 0.5), "innermost inner core ~650 km")
    glb.label_node("radius", (0, radius * 1.08, 0), "1,221.5 km radius", labelRole="dimension")
    return glb.write(path), {"reference_size": 2 * radius, "measure_axis": "y"}


def kola_borehole(path):
    depth, boundary, width, thick = 12262.0, 6842.0, 1800.0, 700.0
    glb = GLB("Universe Scales measured-model builder")
    proterozoic = glb.material("Proterozoic Pechenga volcanic and sedimentary rocks", color=(0.33, 0.40, 0.33, 1), rough=0.95)
    archean = glb.material("Archean gneiss and granite", color=(0.66, 0.55, 0.52, 1), rough=0.95)
    hole = glb.material("borehole", color=(0.05, 0.05, 0.05, 1), rough=0.6, emissive=(0.02, 0.02, 0.02))
    surface = glb.material("surface", color=(0.80, 0.82, 0.78, 1), rough=0.9)
    for name, top, bottom, material in (("Proterozoic", 0.0, -boundary, proterozoic),
                                        ("Archean", -boundary, -depth, archean)):
        pos, idx, nrm = flat(box(-width / 2, width / 2, bottom, top, -thick / 2, thick / 2))
        glb.mesh_node(name, [glb.primitive(pos, idx, material, normals=nrm)])
    pos, idx, nrm = flat(box(-width / 2, width / 2, 0, 12, -thick / 2, thick / 2))
    glb.mesh_node("ground surface", [glb.primitive(pos, idx, surface, normals=nrm)])
    # The real hole is 0.2 m wide; drawn 40 m wide on the front face so it can be seen.
    pos, idx, nrm = flat(box(-20, 20, -depth, 14, thick / 2, thick / 2 + 6))
    glb.mesh_node("borehole", [glb.primitive(pos, idx, hole, normals=nrm)])
    glb.label_node("top", (0, 400, thick / 2), "Proterozoic volcanic and sedimentary rocks")
    glb.label_node("boundary", (0, -boundary - 350, thick / 2), "Archean gneiss and granite below 6,842 m")
    glb.label_node("bottom", (0, -depth - 450, thick / 2), "12,262 m deep, about 180 °C", labelRole="dimension")
    return glb.write(path), {"reference_size": depth, "measure_axis": "y"}


def disc_tracks(path, pitch, bit, runs, width, depth, tracks=3, length=None, seed=7, label="", metal=(0.78, 0.80, 0.84)):
    """Pits (dark recesses) in a reflective layer: `tracks` tracks at `pitch`, pit and land lengths
    drawn from the format's run-length limits (multiples of the channel bit), deterministically."""
    rng = np.random.default_rng(seed)
    length = length or 4 * pitch
    across = tracks * pitch
    glb = GLB("Universe Scales measured-model builder")
    layer = glb.material("reflective layer", color=(*metal, 1), rough=0.35, metal=0.15)
    pit = glb.material("pit", color=(0.16, 0.20, 0.34, 1), rough=0.7)
    pos, idx, nrm = flat(box(-across / 2, across / 2, -depth * 1.5, 0, -length / 2, length / 2))
    glb.mesh_node("reflective layer", [glb.primitive(pos, idx, layer, normals=nrm)])
    weights = np.array([1 / n for n in runs], dtype=float)
    weights /= weights.sum()
    triangles = []
    for t in range(tracks):
        x = -across / 2 + pitch * (t + 0.5)
        z = -length / 2 - rng.uniform(0, 3) * bit
        on = bool(t % 2)
        while z < length / 2:
            run = rng.choice(runs, p=weights) * bit
            z0, z1 = max(z, -length / 2), min(z + run, length / 2)
            if on and z1 - z0 > bit * 0.5:
                # A pit: rounded ends approximated by a beveled box, recessed below the layer top.
                triangles += box(x - width / 2, x + width / 2, -depth, 0.001 * pitch, z0, z1)
            z += run
            on = not on
    pos, idx, nrm = flat(triangles)
    glb.mesh_node("pits", [glb.primitive(pos, idx, pit, normals=nrm)])
    glb.label_node("pitch", (-across / 2 + pitch, depth * 0.5, length / 2 + pitch * 0.15), label, labelRole="dimension")
    return glb.write(path), {"reference_size": pitch, "measure_axis": "x"}


def dvd_tracks(path):
    # ECMA-267: track pitch 0.74 um, channel bit 0.133 um, EFMPlus run lengths 3T-11T and 14T.
    return disc_tracks(path, 0.74, 0.1333, [3, 4, 5, 6, 7, 8, 9, 10, 11, 14], width=0.32, depth=0.105,
                       length=3.2, label="0.74 µm track pitch")


def bluray_tracks(path):
    # Blu-ray (25 GB layer): track pitch 0.32 um, channel bit 74.5 nm, 1-7PP run lengths 2T-8T.
    return disc_tracks(path, 0.32, 0.0745, [2, 3, 4, 5, 6, 7, 8], width=0.14, depth=0.065,
                       length=1.4, label="0.32 µm track pitch", metal=(0.82, 0.82, 0.86))


def ton618_horizon(path):
    # Schwarzschild radius r_s = 2GM/c^2 for M = 4.07e10 solar masses; units of r_s.
    G, c, msun = 6.67430e-11, 299792458.0, 1.98847e30
    rs = 2 * G * 4.07e10 * msun / c ** 2
    au = 1.495978707e11
    neptune = 30.07 * au / rs          # Neptune's mean orbital radius
    heliopause = 121.6 * au / rs       # where Voyager 1 crossed the heliopause (2012)
    glb = GLB("Universe Scales measured-model builder")
    horizon = glb.material("event horizon", color=(0.02, 0.02, 0.025, 1), rough=0.35, metal=0.0)
    orbit = glb.material("Neptune's orbit", color=(0.55, 0.75, 1.0, 1), rough=1.0, emissive=(0.45, 0.65, 1.0))
    edge = glb.material("heliopause", color=(1.0, 0.75, 0.45, 1), rough=1.0, emissive=(0.9, 0.6, 0.3))
    pos, idx, nrm = sphere(1.0, rings=64, segments=128)
    glb.mesh_node("event horizon", [glb.primitive(pos, idx, horizon, normals=nrm)])
    pos, idx, nrm = ring(neptune, 0.006, 1.02)
    glb.mesh_node("Neptune's orbit", [glb.primitive(pos, idx, orbit, normals=nrm)])
    pos, idx, nrm = ring(heliopause, 0.008, 1.02)
    glb.mesh_node("heliopause", [glb.primitive(pos, idx, edge, normals=nrm)])
    glb.label_node("neptune", (0, -neptune - 0.03, 1.03), "Neptune's orbit")
    glb.label_node("heliopause", (0, heliopause + 0.04, 1.03), "Voyager 1 at the heliopause")
    return glb.write(path), {"reference_size": 2.0, "measure_axis": "y", "rs_m": rs,
                             "neptune_rs": neptune, "heliopause_rs": heliopause}


def ball(center, radius, rings=6, segments=10):
    """A small low-polygon sphere at `center`, for atoms."""
    pos, idx, nrm = sphere(radius, rings=rings, segments=segments)
    return pos + np.asarray(center), idx, nrm


def rod(p0, p1, radius, segments=8):
    """An open cylinder from p0 to p1 (for bonds and fibrils)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    axis = p1 - p0
    axis_n = axis / np.linalg.norm(axis)
    helper = np.array([0, 1.0, 0]) if abs(axis_n[1]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(axis_n, helper); u /= np.linalg.norm(u)
    v = np.cross(axis_n, u)
    positions, normals, indices = [], [], []
    for j in range(segments + 1):
        a = 2 * math.pi * j / segments
        n = math.cos(a) * u + math.sin(a) * v
        for end in (p0, p1):
            positions.append(end + radius * n)
            normals.append(n)
    for j in range(segments):
        a = 2 * j
        indices += [a, a + 2, a + 1, a + 1, a + 2, a + 3]
    return np.array(positions), np.array(indices), np.array(normals)


def merge(parts):
    """Concatenate (positions, indices, normals) triples into one primitive."""
    positions, indices, normals, offset = [], [], [], 0
    for pos, idx, nrm in parts:
        positions.append(pos); normals.append(nrm); indices.append(np.asarray(idx) + offset)
        offset += len(pos)
    return np.concatenate(positions), np.concatenate(indices), np.concatenate(normals)


def flat_annulus(radius, width, y, segments=512):
    """A flat ring in the xz plane, facing up."""
    positions, indices = [], []
    for j in range(segments + 1):
        a = 2 * math.pi * j / segments
        for r in (radius - width / 2, radius + width / 2):
            positions.append((r * math.cos(a), y, r * math.sin(a)))
    for j in range(segments):
        a = 2 * j
        indices += [a, a + 2, a + 1, a + 1, a + 2, a + 3]
    return np.array(positions), np.array(indices), np.tile([0.0, 1.0, 0.0], (len(positions), 1))


def lhc_ring(path):
    # Evans & Bryant (2008), JINST 3 S08001: circumference 26,658.883 m, eight arcs and eight
    # straight sections; ATLAS at Point 1, ALICE at 2, CMS at 5, LHCb at 8. Meters, flat in xz.
    circumference = 26658.883
    radius = circumference / (2 * math.pi)
    glb = GLB("Universe Scales measured-model builder")
    beam = glb.material("LHC tunnel", color=(0.20, 0.45, 0.85, 1), rough=0.5, emissive=(0.05, 0.12, 0.25))
    ground = glb.material("ground", color=(0.62, 0.72, 0.55, 1), rough=0.95)
    pos, idx, nrm = flat_annulus(radius, 240, 0)
    glb.mesh_node("ring", [glb.primitive(pos, idx, beam, normals=nrm)])
    # The same length unrolled into a straight line in front, so the listed length is visible.
    front = radius + 2600
    pos, idx, nrm = flat(box(-circumference / 2, circumference / 2, 0, 40, front - 70, front + 70))
    glb.mesh_node("unrolled", [glb.primitive(pos, idx, beam, normals=nrm)])
    pos, idx, nrm = flat(box(-circumference / 2, circumference / 2, -60, -20, -radius - 900, front + 900))
    glb.mesh_node("ground", [glb.primitive(pos, idx, ground, normals=nrm)])
    colors = {"ATLAS": (0.95, 0.55, 0.15), "ALICE": (0.80, 0.25, 0.35), "CMS": (0.30, 0.70, 0.35),
              "LHCb": (0.55, 0.40, 0.85)}
    for name, point in (("ATLAS", 1), ("ALICE", 2), ("CMS", 5), ("LHCb", 8)):
        angle = math.pi / 2 + (point - 1) * math.pi / 4
        x, z = radius * math.cos(angle), radius * math.sin(angle)
        mat = glb.material(name, color=(*colors[name], 1), rough=0.6)
        pos, idx, nrm = ball((x, 0, z), 480, rings=10, segments=20)
        glb.mesh_node(name, [glb.primitive(pos, idx, mat, normals=nrm)])
        glb.label_node(f"label-{name}", (x * 1.13, 300, z * 1.13), name)
    glb.label_node("across", (0, 300, 0), "8.49 km across")
    glb.label_node("unrolled", (0, 300, front + 900), "26.66 km around, unrolled", labelRole="dimension")
    return glb.write(path), {"reference_size": round(circumference), "measure_axis": "x"}


def spider_silk(path):
    """A 3 um dragline fiber segment in micrometers, cut to show its core of aligned protein fibrils
    inside thin skin layers (Sponner et al. 2007). Fibril count and width are illustrative."""
    radius, half, skin = 1.5, 1.1, 0.11
    glb = GLB("Universe Scales measured-model builder")
    coat = glb.material("lipid and glycoprotein skin", color=(0.93, 0.89, 0.78, 1), rough=0.35)
    core = glb.material("fibril core", color=(0.86, 0.80, 0.66, 1), rough=0.6)
    fibril = glb.material("protein fibrils", color=(0.97, 0.93, 0.82, 1), rough=0.5)
    # Outer skin: a cylinder along x, open at the cut (+x) end, capped at the far end.
    segments, positions, normals, indices = 96, [], [], []
    for j in range(segments + 1):
        a = 2 * math.pi * j / segments
        n = (0, math.cos(a), math.sin(a))
        for x in (-half, half):
            positions.append((x, radius * n[1], radius * n[2])); normals.append(n)
    for j in range(segments):
        a = 2 * j
        indices += [a, a + 2, a + 1, a + 1, a + 2, a + 3]
    glb.mesh_node("skin", [glb.primitive(np.array(positions), np.array(indices), coat, normals=np.array(normals))])
    # Cut face: the skin as an annulus, the core as a disc slightly recessed.
    def disc(r0, r1, x, n=96):
        p, i = [], []
        for j in range(n + 1):
            a = 2 * math.pi * j / n
            for r in (r0, r1):
                p.append((x, r * math.cos(a), r * math.sin(a)))
        for j in range(n):
            a = 2 * j
            i += [a, a + 1, a + 2, a + 1, a + 3, a + 2]
        return np.array(p), np.array(i), np.tile([1.0, 0, 0], (len(p), 1))
    pos, idx, nrm = disc(radius - skin, radius, half)
    glb.mesh_node("skin cut", [glb.primitive(pos, idx, coat, normals=nrm)])
    pos, idx, nrm = disc(0.0, radius - skin, half - 0.04)
    glb.mesh_node("core cut", [glb.primitive(pos, idx, core, normals=nrm)])
    pos, idx, nrm = disc(0.0, radius, -half)
    glb.mesh_node("far end", [glb.primitive(pos, idx, coat, normals=-nrm)])
    # Fibril ends standing slightly proud of the cut, on a jittered hexagonal packing.
    rng = np.random.default_rng(11)
    step, r_f, parts = 0.13, 0.05, []
    for row in range(-12, 13):
        for col in range(-12, 13):
            y = row * step * math.sqrt(3) / 2
            z = (col + 0.5 * (row % 2)) * step
            y, z = y + rng.normal(0, 0.01), z + rng.normal(0, 0.01)
            if math.hypot(y, z) < radius - skin - r_f:
                stick = rng.uniform(0.03, 0.12)
                parts.append(rod((half - 0.3, y, z), (half - 0.04 + stick, y, z), r_f, segments=6))
                pos, idx, nrm = disc(0.0, r_f, half - 0.04 + stick, n=6)
                parts.append((pos + np.array([0, y, z]), idx, nrm))
    pos, idx, nrm = merge(parts)
    glb.mesh_node("fibrils", [glb.primitive(pos, idx, fibril, normals=nrm)])
    glb.label_node("diameter", (-half, -radius - 0.35, 0), "3 µm across", labelRole="dimension")
    return glb.write(path), {"reference_size": 2 * radius, "measure_axis": "y"}


def vivian_hailstone(path):
    """NWS Aberdeen: 8.0 in across, 18.625 in around, 1.9375 lb. In centimeters.

    The weight gives about 977 cm^3 of ice (0.9 g/cm^3). A body 17 x 12.4 x 8 cm with knobs encloses that
    and has about an 18.3-inch girth around its longest and widest axes (18.625 in measured); knobs on the rim reach the
    8.0-inch (20.32 cm) measured diameter. The knob layout is illustrative, not a scan."""
    a, b, c, span = 8.5, 4.0, 6.2, 20.32
    pos, idx, _ = sphere(1.0, rings=72, segments=144)
    rng = np.random.default_rng(23)
    lobes = [np.array([1.0, 0, 0]), np.array([-1.0, 0, 0])]
    for k in range(14):
        t = 2 * math.pi * k / 14 + rng.uniform(-0.15, 0.15)
        lobes.append(np.array([math.cos(t), rng.uniform(-0.35, 0.35), math.sin(t)]))
    lobes = [l / np.linalg.norm(l) for l in lobes]
    bump = np.zeros(len(pos))
    for k, l in enumerate(lobes):
        height = 0.24 if k < 2 else rng.uniform(0.10, 0.22)
        bump += height * np.exp(-((pos @ l - 1) ** 2) / 0.0035)
    bump += 0.025 * np.sin(9 * pos[:, 0]) * np.cos(7 * pos[:, 2]) * np.cos(5 * pos[:, 1])
    shaped = pos * np.array([a, b, c]) * (1 + bump)[:, None]
    shaped[:, 0] *= span / (shaped[:, 0].max() - shaped[:, 0].min())   # knob tips set the 8.0 in
    tri = shaped[idx.reshape(-1, 3)]
    face = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    if np.einsum("ij,ij->i", tri[:, 0], face).sum() < 0:
        idx = idx.reshape(-1, 3)[:, ::-1].reshape(-1)
        face = -face
    normals = np.zeros_like(shaped)
    for k in range(3):
        np.add.at(normals, idx.reshape(-1, 3)[:, k], face)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    # Growth layers: clear and milky ice alternate with depth below the surface.
    milky = 0.5 + 0.5 * np.cos(np.linalg.norm(shaped, axis=1) * 1.6)
    colors = np.stack([0.62 + 0.30 * milky, 0.72 + 0.24 * milky, 0.82 + 0.16 * milky], 1)
    glb = GLB("Universe Scales measured-model builder")
    ice = glb.material("hail ice", color=(1, 1, 1, 1), rough=0.18)
    glb.mesh_node("hailstone", [glb.primitive(shaped, idx, ice, normals=normals, colors=colors)])
    glb.label_node("diameter", (0, shaped[:, 1].min() - 2.5, 0), "8.0 in (20.3 cm) across", labelRole="dimension")
    volume = float(np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6)
    return glb.write(path), {"reference_size": span, "measure_axis": "x", "volume_cm3": abs(volume)}


def nanotube_gate(path):
    """The (13,0) carbon nanotube, 1.02 nm across, that formed the 1 nm gate of Desai et al. (2016),
    in nanometers. Carbon-carbon bonds 0.142 nm. The MoS2 channel and ZrO2 dielectric are not shown."""
    n, acc = 13, 0.142
    radius = n * 0.246 / (2 * math.pi)
    atoms = []
    # Zigzag rings: per 0.426 nm axial period, four rings at 0, acc/2, 1.5 acc, 2 acc; alternate
    # rings are rotated by half an atom spacing.
    offsets = [(0.0, 0.0), (acc / 2, 0.5), (1.5 * acc, 0.5), (2 * acc, 0.0)]
    period = 3 * acc
    for cell in range(2):
        for dz, shift in offsets:
            for j in range(n):
                t = 2 * math.pi * (j + shift) / n
                atoms.append((radius * math.cos(t), radius * math.sin(t), cell * period + dz))
    atoms = np.array(atoms)
    atoms[:, 2] -= atoms[:, 2].mean()
    parts = [ball(p, 0.055, rings=6, segments=10) for p in atoms]
    bonds = []
    for i in range(len(atoms)):
        d = np.linalg.norm(atoms - atoms[i], axis=1)
        for j in np.where((d > 0.1) & (d < 0.16))[0]:
            if j > i:
                bonds.append(rod(atoms[i], atoms[j], 0.018, segments=6))
    glb = GLB("Universe Scales measured-model builder")
    carbon = glb.material("carbon", color=(0.22, 0.24, 0.28, 1), rough=0.45)
    bond = glb.material("bond", color=(0.55, 0.58, 0.62, 1), rough=0.5)
    pos, idx, nrm = merge(parts)
    glb.mesh_node("carbon atoms", [glb.primitive(pos, idx, carbon, normals=nrm)])
    pos, idx, nrm = merge(bonds)
    glb.mesh_node("bonds", [glb.primitive(pos, idx, bond, normals=nrm)])
    glb.label_node("gate", (0, -radius - 0.25, atoms[:, 2].max()), "1 nm gate: one carbon nanotube", labelRole="dimension")
    return glb.write(path), {"reference_size": 1.0, "measure_axis": "x", "diameter_nm": 2 * radius}


def shaded_box(glb, name, material, x0, x1, y0, y1, z0, z1):
    pos, idx, nrm = flat(box(x0, x1, y0, y1, z0, z1))
    glb.mesh_node(name, [glb.primitive(pos, idx, material, normals=nrm)])


def water_ribbon(points, widths, depth_dir=(0, 0, 1)):
    """A ribbon through `points` (top to bottom) with a width per point, facing +z."""
    positions, indices = [], []
    for (x, y, z), w in zip(points, widths):
        positions += [(x - w / 2, y, z), (x + w / 2, y, z)]
    for k in range(len(points) - 1):
        a = 2 * k
        indices += [a, a + 1, a + 2, a + 1, a + 3, a + 2]
    pos = np.array(positions, float)
    return pos, np.array(indices), np.tile(np.array(depth_dir, float), (len(pos), 1))


def distance_ruler(glb, length, ticks, label, start, end, color=(0.45, 0.80, 0.95)):
    """A straight ruler from the origin along +x with end markers, tick marks and labels."""
    line = glb.material("ruler", color=(*color, 1), rough=1.0, emissive=tuple(0.8 * c for c in color))
    dot = glb.material("endpoint", color=(1.0, 0.85, 0.55, 1), rough=1.0, emissive=(0.9, 0.75, 0.45))
    w = length * 0.0035
    parts = box(0, length, -w, w, -w, w)
    for k in range(ticks + 1):
        x = length * k / ticks
        parts += box(x - w, x + w, -length * 0.03, w, -w, w)
    pos, idx, nrm = flat(parts)
    glb.mesh_node("ruler", [glb.primitive(pos, idx, line, normals=nrm)])
    for name, x in ((start, 0.0), (end, length)):
        pos, idx, nrm = ball((x, 0, 0), length * 0.012, rings=10, segments=20)
        glb.mesh_node(name, [glb.primitive(pos, idx, dot, normals=nrm)])
        glb.label_node(f"label-{name}", (x, length * 0.05, 0), name)
    glb.label_node("distance", (length / 2, -length * 0.09, 0), label, labelRole="dimension")


def virgo_distance(path):
    # Mei et al. (2007), ApJ 655, 144: Virgo Cluster at 16.5 Mpc (surface-brightness fluctuations
    # of 84 early-type galaxies, HST ACS Virgo Cluster Survey). Millions of light-years.
    mly = 16.5e6 * 3.0856775814913673e16 / 9.4607304725808e21
    glb = GLB("Universe Scales measured-model builder")
    distance_ruler(glb, mly, 10, f"16.5 Mpc, {mly:.1f} million light-years", "Milky Way", "Virgo Cluster (M87)")
    return glb.write(path), {"reference_size": mly, "measure_axis": "x"}


def hubble_radius(path):
    # c / H0 in billions of light-years for H0 = 68 km/s/Mpc, the value the catalog's 1.36e26 m
    # implies; a quarter of the Hubble sphere is drawn so the radius is the full extent.
    c, h0, mpc, gly = 299792.458, 68.0, 3.0856775814913673e22, 9.4607304725808e24
    radius = c / h0 * mpc / gly
    glb = GLB("Universe Scales measured-model builder")
    distance_ruler(glb, radius, 7, f"c / H0 = {radius:.1f} billion light-years", "Observer", "Hubble radius")
    arc = glb.material("Hubble sphere", color=(0.60, 0.55, 0.95, 1), rough=1.0, emissive=(0.45, 0.40, 0.75))
    pts = [(radius * math.cos(t), radius * math.sin(t), 0) for t in np.linspace(0, math.pi / 2, 64)]
    parts = [rod(a, b, radius * 0.003, segments=6) for a, b in zip(pts[:-1], pts[1:])]
    pos, idx, nrm = merge(parts)
    glb.mesh_node("Hubble sphere", [glb.primitive(pos, idx, arc, normals=nrm)])
    glb.label_node("sphere", (radius * 0.75, radius * 0.75, 0), "Hubble sphere: recession at the speed of light")
    return glb.write(path), {"reference_size": radius, "measure_axis": "x"}


def lituya_runup(path):
    """The spur opposite Gilbert Inlet, Lituya Bay, seen from the water, in meters: forest above the
    524 m (1,720 ft) trimline the 9 July 1958 wave left, bare ground below it (Miller 1960). The slope
    angle, relief and crest height are illustrative; the trimline is drawn level at its maximum."""
    runup, crest, angle = 524.0, 590.0, math.radians(38)
    cols, rows, half = 96, 64, 300.0
    length = crest / math.sin(angle)
    rng = np.random.default_rng(1958)
    # Gullies run down the slope: relief varies across it, slowly along it.
    waves = [(rng.uniform(25, 90), rng.uniform(0, 6.3), rng.uniform(3, 9)) for _ in range(7)]
    def relief(x, s):
        return sum(a * math.sin(x / w + p + s / 400) for w, p, a in waves) * min(1.0, s / 60)
    positions, colors = [], []
    for r in range(rows + 1):
        s_ = length * r / rows
        for c in range(cols + 1):
            x = -half + 2 * half * c / cols
            d = relief(x, s_)
            y = s_ * math.sin(angle)
            z = -s_ * math.cos(angle) + d
            positions.append((x, y, z))
            edge = runup + 5 * math.sin(x / 31) + 3 * math.sin(x / 11)
            tone = 0.9 + 0.1 * math.tanh(d / 6)
            if y > edge + 3:
                colors.append((0.12 * tone, 0.26 * tone, 0.14 * tone))
            elif y > edge - 3:
                colors.append((0.80, 0.75, 0.58))          # the sharp trimline
            else:
                colors.append((0.40 * tone, 0.36 * tone, 0.31 * tone))
    indices = []
    for r in range(rows):
        for c in range(cols):
            a = r * (cols + 1) + c
            indices += [a, a + 1, a + cols + 1, a + 1, a + cols + 2, a + cols + 1]
    pos, idx = np.array(positions), np.array(indices)
    tri = pos[idx.reshape(-1, 3)]
    face = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    normals = np.zeros_like(pos)
    for k in range(3):
        np.add.at(normals, idx.reshape(-1, 3)[:, k], face)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    if normals[:, 2].mean() < 0:
        idx = idx.reshape(-1, 3)[:, ::-1].reshape(-1)
        normals = -normals
    # The hill beneath the slope: side walls down to sea level and a back wall, so it is solid.
    back = -length * math.cos(angle) - 40
    sides = []
    for x0 in (-half, half):
        for r in range(rows):
            p0, p1 = positions[r * (cols + 1) + (0 if x0 < 0 else cols)], positions[(r + 1) * (cols + 1) + (0 if x0 < 0 else cols)]
            sides += [(p0, p1, (x0, 0, p1[2])), (p0, (x0, 0, p1[2]), (x0, 0, p0[2]))]
        top = positions[rows * (cols + 1) + (0 if x0 < 0 else cols)]
        sides += [(top, (x0, top[1], back), (x0, 0, back)), (top, (x0, 0, back), (x0, 0, top[2]))]
    sides += box(-half, half, 0, crest, back - 1, back)
    sides += [((-half, crest, back), (half, crest, back), positions[rows * (cols + 1) + cols]),
              ((-half, crest, back), positions[rows * (cols + 1) + cols], positions[rows * (cols + 1)])]
    glb = GLB("Universe Scales measured-model builder")
    ground = glb.material("slope", color=(1, 1, 1, 1), rough=0.95)
    glb.mesh_node("spur", [glb.primitive(pos, idx, ground, normals=normals, colors=np.array(colors))])
    hill = glb.material("hill", color=(0.36, 0.33, 0.29, 1), rough=0.95)
    p2, i2, n2 = flat(sides)
    glb.mesh_node("hill", [glb.primitive(p2, i2, hill, normals=n2)])
    sea = glb.material("Lituya Bay", color=(0.20, 0.36, 0.42, 1), rough=0.2)
    shaded_box(glb, "bay", sea, -half, half, -4, 0, 0, 220)
    glb.label_node("runup", (0, runup + 30, -runup / math.tan(angle) + 25), "524 m: highest wave run-up", labelRole="dimension")
    glb.label_node("sea", (0, -40, 120), "sea level")
    return glb.write(path), {"reference_size": runup, "measure_axis": "y"}


def fermi_bubbles(path):
    """The Fermi bubbles in thousands of light-years: two lobes reaching 25,000 ly north and south of
    the galactic center (NASA, Su et al. 2010), each about 20,000 ly wide (about 40 degrees of
    longitude at 8.2 kpc). Seen from inside the Galaxy, their depth is assumed equal to their width.
    The galactic disk is drawn only out to 25,000 ly, half its true radius, to keep the scale."""
    height, width = 25.0, 20.0
    glb = GLB("Universe Scales measured-model builder")
    lobe = glb.material("gamma-ray bubble", color=(0.62, 0.45, 0.95, 0.28), rough=1.0, blend=True,
                        emissive=(0.35, 0.22, 0.6))
    disk = glb.material("galactic disk", color=(0.95, 0.85, 0.65, 0.55), rough=1.0, blend=True,
                        emissive=(0.5, 0.42, 0.3))
    core = glb.material("galactic center", color=(1, 0.9, 0.7, 1), rough=1.0, emissive=(1, 0.85, 0.6))
    pos, idx, nrm = sphere(1.0, rings=40, segments=80)
    for sign, name in ((1, "north bubble"), (-1, "south bubble")):
        # A teardrop: narrow where it leaves the center, widest about two-thirds of the way out.
        t = (pos[:, 1] + 1) / 2 if sign > 0 else (1 - pos[:, 1]) / 2
        squeeze = np.sqrt(np.clip(t, 0, 1)) ** 0.6
        p = np.stack([pos[:, 0] * width / 2 * squeeze, sign * (pos[:, 1] * sign + 1) * height / 2,
                      pos[:, 2] * width / 2 * squeeze], 1)
        glb.mesh_node(name, [glb.primitive(p, idx, lobe, normals=nrm * [1, sign, 1])])
    p2, i2, n2 = flat_annulus(height / 2, height, 0, segments=128)
    glb.mesh_node("galactic disk", [glb.primitive(p2, i2, disk, normals=n2)])
    p3, i3, n3 = ball((0, 0, 0), 0.8, rings=12, segments=24)
    glb.mesh_node("galactic center", [glb.primitive(p3, i3, core, normals=n3)])
    glb.label_node("north", (width * 0.45, height * 0.85, 0), "25,000 light-years north")
    glb.label_node("south", (width * 0.45, -height * 0.85, 0), "25,000 light-years south")
    glb.label_node("plane", (height * 0.82, 1.2, 0), "galactic disk (cut at 25,000 ly)")
    return glb.write(path), {"reference_size": 2 * height, "measure_axis": "y"}


def jades_distance(path):
    # Comoving distance to z = 14.32 (Carniani et al. 2024) in a Planck 2018 cosmology: 10.36 Gpc,
    # 33.8 billion light-years, the catalog's 3.20e26 m. Billions of light-years.
    gly = 3.2018896211402456e26 / 9.4607304725808e24
    glb = GLB("Universe Scales measured-model builder")
    distance_ruler(glb, gly, 6, f"{gly:.1f} billion light-years today", "Observer", "JADES-GS-z14-0",
                   color=(0.95, 0.70, 0.45))
    return glb.write(path), {"reference_size": gly, "measure_axis": "x"}


def porphyrion(path):
    """Porphyrion's two radio jets, about 7 Mpc end to end (Oei et al. 2024), in megaparsecs. The
    host galaxy sits between them. Jet bends, lobe shapes and widths are illustrative."""
    total = 7.0
    glb = GLB("Universe Scales measured-model builder")
    jet = glb.material("radio jet", color=(0.95, 0.55, 0.30, 1), rough=1.0, emissive=(0.85, 0.42, 0.2))
    lobe = glb.material("radio lobe", color=(0.95, 0.45, 0.35, 0.3), rough=1.0, blend=True, emissive=(0.55, 0.22, 0.15))
    host = glb.material("host galaxy", color=(1, 0.95, 0.8, 1), rough=1.0, emissive=(1, 0.9, 0.7))
    parts, lobes = [], []
    for sign in (1, -1):
        pts = [(sign * total / 2 * t, 0.12 * math.sin(3.2 * t) * sign, 0.05 * math.sin(5 * t)) for t in np.linspace(0, 0.9, 40)]
        parts += [rod(a, b, 0.018 + 0.02 * k / 40, segments=8) for k, (a, b) in enumerate(zip(pts[:-1], pts[1:]))]
        p_, i_, n_ = sphere(1.0, rings=16, segments=32)
        lobes.append((p_ * np.array([0.38, 0.28, 0.28]) + np.array([sign * (total / 2 - 0.38), 0.06 * sign, 0]), i_, n_))
    pos, idx, nrm = merge(parts)
    glb.mesh_node("jets", [glb.primitive(pos, idx, jet, normals=nrm)])
    pos, idx, nrm = merge(lobes)
    glb.mesh_node("lobes", [glb.primitive(pos, idx, lobe, normals=nrm)])
    pos, idx, nrm = ball((0, 0, 0), 0.06, rings=10, segments=20)
    glb.mesh_node("host galaxy", [glb.primitive(pos, idx, host, normals=nrm)])
    glb.label_node("host", (0, 0.35, 0), "host galaxy")
    glb.label_node("span", (0, -0.6, 0), "7 Mpc (23 million light-years)", labelRole="dimension")
    return glb.write(path), {"reference_size": total, "measure_axis": "x"}


def andromeda_halo(path):
    """Andromeda's gas halo, 1.3 million light-years in radius (Lehner et al. 2020, Project AMIGA), in
    thousands of light-years, with the galaxy's disk (the catalog's 151,858 ly) to scale inside."""
    radius, disk_d = 1300.0, 151.858
    glb = GLB("Universe Scales measured-model builder")
    rng = np.random.default_rng(31)
    # Diffuse gas thinning outward: points whose density falls off with radius, bounded at 1.3 Mly.
    n = 9000
    r = radius * rng.random(n) ** 0.55
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
    pts = d * r[:, None]
    gas = glb.material("halo gas", color=(0.45, 0.70, 1.0, 1), rough=1.0, emissive=(0.35, 0.55, 0.85))
    acc = glb._accessor(np.asarray(pts, np.float32), 5126, "VEC3", 34962, True)
    glb.doc["meshes"].append({"name": "halo gas", "primitives": [{"attributes": {"POSITION": acc}, "material": gas, "mode": 0}]})
    glb.doc["nodes"].append({"name": "halo gas", "mesh": len(glb.doc["meshes"]) - 1,
                             "extras": {"softPoints": True, "pointSize": {"max": 3, "perPixel": 1 / 260}}})
    glb.doc["scenes"][0]["nodes"].append(len(glb.doc["nodes"]) - 1)
    shell = glb.material("halo edge", color=(0.55, 0.75, 1.0, 0.08), rough=1.0, blend=True, emissive=(0.2, 0.3, 0.45))
    pos, idx, nrm = sphere(radius, rings=32, segments=64)
    glb.mesh_node("halo edge", [glb.primitive(pos, idx, shell, normals=nrm)])
    galaxy = glb.material("Andromeda's disk", color=(1.0, 0.92, 0.78, 1), rough=1.0, emissive=(0.9, 0.8, 0.6))
    p2, i2, n2 = flat_annulus(disk_d / 4, disk_d / 2, 0, segments=96)
    glb.mesh_node("Andromeda", [glb.primitive(p2, i2, galaxy, normals=n2)])
    glb.label_node("galaxy", (0, 70, 0), "Andromeda's stars")
    glb.label_node("halo", (0, -radius - 110, 0), "gas halo, 1.3 million light-years in radius", labelRole="dimension")
    return glb.write(path), {"reference_size": 2 * radius, "measure_axis": "x"}


def point_cloud(glb, name, points, colors, max_px, per_pixel):
    """A soft-sprite point cloud node (see the Length overlay conventions in AGENTS.md)."""
    mat = glb.material(name, color=(1, 1, 1, 1), rough=1.0, emissive=(0.8, 0.8, 0.8))
    attrs = {"POSITION": glb._accessor(np.asarray(points, np.float32), 5126, "VEC3", 34962, True),
             "COLOR_0": glb._accessor(np.asarray(colors, np.float32), 5126, "VEC3", 34962)}
    glb.doc["meshes"].append({"name": name, "primitives": [{"attributes": attrs, "material": mat, "mode": 0}]})
    glb.doc["nodes"].append({"name": name, "mesh": len(glb.doc["meshes"]) - 1,
                             "extras": {"softPoints": True, "pointSize": {"max": max_px, "perPixel": per_pixel}}})
    glb.doc["scenes"][0]["nodes"].append(len(glb.doc["nodes"]) - 1)


def milky_way_bar(path):
    """The Milky Way's bar seen from above, in kiloparsecs: a long, thin bar of half-length 5.0 kpc
    at 28 degrees to the Sun-center line, around a boxy/peanut bulge about 2 kpc in half-length
    (Wegg, Gerhard & Portail 2015). Star placement is a smooth model, not a star catalog; the disk
    is cut at the bar's ends."""
    rng = np.random.default_rng(28)
    half, angle = 5.0, math.radians(28)
    n = 9000
    # Long bar: uniform along most of its length, fading at the tips; thin and narrow.
    x = half * np.tanh(rng.normal(0, 1.1, n)) 
    y = rng.normal(0, 0.55, n) * (1 - 0.6 * (np.abs(x) / half))
    z = rng.normal(0, 0.18, n)
    bar = np.stack([x, z, y], 1)
    # Boxy/peanut bulge: thicker, shorter, with the X shape of stars on the bulge's orbits.
    m = 5000
    bx = rng.normal(0, 0.9, m)
    bz = rng.normal(0, 0.35, m) + np.sign(rng.normal(size=m)) * 0.35 * np.abs(bx)
    by = rng.normal(0, 0.6, m)
    bulge = np.stack([bx, bz, by], 1)
    rot = np.array([[math.cos(angle), 0, -math.sin(angle)], [0, 1, 0], [math.sin(angle), 0, math.cos(angle)]])
    stars = np.concatenate([bar, bulge]) @ rot.T
    keep = np.linalg.norm(stars[:, [0, 2]], axis=1) <= half
    stars = stars[keep]
    warm = np.array([1.0, 0.82, 0.55]) * rng.uniform(0.7, 1.0, (len(stars), 1))
    # The inner disk around it, younger and bluer, cut at the bar's radius.
    k = 5000
    r = half * np.sqrt(rng.random(k)); t = rng.random(k) * 2 * math.pi
    disk = np.stack([r * np.cos(t), rng.normal(0, 0.08, k), r * np.sin(t)], 1)
    cool = np.array([0.65, 0.75, 1.0]) * rng.uniform(0.35, 0.6, (k, 1))
    glb = GLB("Universe Scales measured-model builder")
    point_cloud(glb, "inner disk", disk, cool, 2.5, 1 / 260)
    point_cloud(glb, "bar and bulge", stars, warm, 3.5, 1 / 180)
    line = glb.material("toward the Sun", color=(0.6, 0.8, 1.0, 1), rough=1.0, emissive=(0.5, 0.7, 0.9))
    pos, idx, nrm = rod((0, 0, 0), (0, 0, half), 0.03, segments=6)
    glb.mesh_node("toward the Sun", [glb.primitive(pos, idx, line, normals=nrm)])
    glb.label_node("sun", (0, 0.3, half * 1.02), "toward the Sun, 8.2 kpc away")
    glb.label_node("bar", (half * math.cos(angle) * 0.7, 0.4, -half * math.sin(angle) * 0.7), "bar, about 10 kpc end to end", labelRole="dimension")
    return glb.write(path), {"reference_size": 2 * half, "measure_axis": "x"}


def ic1101(path):
    """IC 1101 in kiloparsecs: stars concentrated to the center and thinning out to the 260 kpc
    outer stellar edge deep imaging places (diameter 520 kpc), elongated about 2:1 like the galaxy's
    projected shape, with the Milky Way's disk (the catalog's 30.7 kpc) drawn to scale beside it."""
    rng = np.random.default_rng(1101)
    n = 14000
    r = 260 * rng.random(n) ** 2.6
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
    stars = d * r[:, None] * np.array([1.0, 0.55, 0.6])
    stars[:, 0] *= 260 / max(1e-9, np.abs(stars[:, 0]).max())
    glow = np.clip(1.15 - r / 260, 0.25, 1.0)[:, None] * np.array([1.0, 0.86, 0.66])
    glb = GLB("Universe Scales measured-model builder")
    point_cloud(glb, "IC 1101 stars", stars, glow, 3.0, 1 / 220)
    mw = glb.material("Milky Way to scale", color=(0.7, 0.8, 1.0, 1), rough=1.0, emissive=(0.6, 0.7, 0.95))
    radius = 30.66 / 2
    p2, i2, n2 = flat_annulus(radius / 2, radius, 0, segments=64)
    p2 = p2 @ np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]).T + np.array([190, -105, 0])
    glb.mesh_node("Milky Way", [glb.primitive(p2, i2, mw, normals=np.tile([0, 0, 1.0], (len(p2), 1)))])
    glb.label_node("mw", (190, -78, 0), "Milky Way to scale")
    glb.label_node("edge", (0, -175, 0), "outer stellar edge, 520 kpc across", labelRole="dimension")
    return glb.write(path), {"reference_size": 520.0, "measure_axis": "x"}


def typhoon_tip(path):
    """Typhoon Tip at its peak (12 October 1979) in kilometers: a storm disk 2,220 km across, the
    diameter of its gale-force wind field (JTWC). Its cloud tops near 15 km make it, to scale, a
    thin film. The spiral bands and eye size are illustrative."""
    radius, rings, segs = 1110.0, 56, 168
    positions, colors, indices = [], [], []
    rng = np.random.default_rng(1979)
    for i in range(rings + 1):
        r = radius * (i / rings) ** 1.4
        for j in range(segs + 1):
            t = 2 * math.pi * j / segs
            band = 0.5 + 0.5 * math.cos(3 * t + 5.5 * math.log(max(r, 12) / 40))
            fade = 1.0 if r < 700 else max(0.0, 1 - (r - 700) / 410)
            dense = (0.35 + 0.65 * band) * fade if r > 22 else 0.0
            dense = max(dense, 0.85 * fade if 22 < r < 140 else 0)
            h = 14.0 * dense
            positions.append((r * math.cos(t), h, r * math.sin(t)))
            # Clouds are white and opaque where dense; gaps between bands fade to clear.
            colors.append((0.97, 0.98, 1.0, min(1.0, 0.08 + dense ** 0.8)))
    for i in range(rings):
        for j in range(segs):
            a = i * (segs + 1) + j
            indices += [a, a + segs + 1, a + 1, a + 1, a + segs + 1, a + segs + 2]
    pos, idx = np.array(positions), np.array(indices)
    glb = GLB("Universe Scales measured-model builder")
    clouds = glb.material("clouds", color=(1, 1, 1, 1), rough=0.9, blend=True, emissive=(0.35, 0.36, 0.38))
    glb.mesh_node("storm", [glb.primitive(pos, idx, clouds, normals=np.tile([0, 1.0, 0], (len(pos), 1)), colors=np.array(colors))])
    glb.label_node("span", (0, 20, radius + 140), "2,220 km gale-force wind field", labelRole="dimension")
    return glb.write(path), {"reference_size": 2 * radius, "measure_axis": "x"}


BUILDERS = {"great-pyramid": great_pyramid, "inner-core": inner_core, "kola-borehole": kola_borehole,
            "dvd-tracks": dvd_tracks, "bluray-tracks": bluray_tracks, "ton618-horizon": ton618_horizon,
            "lhc-ring": lhc_ring, "spider-silk": spider_silk, "vivian-hailstone": vivian_hailstone,
            "nanotube-gate": nanotube_gate,
            "virgo-distance": virgo_distance, "hubble-radius": hubble_radius,
            "lituya-runup": lituya_runup, "fermi-bubbles": fermi_bubbles,
            "jades-distance": jades_distance, "porphyrion": porphyrion, "andromeda-halo": andromeda_halo,
            "milky-way-bar": milky_way_bar, "ic1101": ic1101, "typhoon-tip": typhoon_tip}


def main():
    out = Path(sys.argv[1])
    names = sys.argv[2:] or list(BUILDERS)
    for name in names:
        size, info = BUILDERS[name](out / f"measured-{name}.glb")
        print(json.dumps({"model": f"measured-{name}", "bytes": size, **info}))


if __name__ == "__main__":
    main()
