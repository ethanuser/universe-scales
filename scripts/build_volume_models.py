#!/usr/bin/env python3
"""Build and register Volume models whose listed quantity is set by stated dimensions.

    ./venv/bin/python scripts/build_volume_models.py OUT_DIR [name ...]     # build only
    ./venv/bin/python scripts/build_volume_models.py --register [name ...]  # build, note and register

Every model is built in real units, and the volume it shows (room air, pool water, the crystal or
drop itself) equals the listed Volume value exactly, so `reference_size` is the cube root of that
volume in model units. Furniture, walls and decks are context drawn outside or around that volume.
Representative rooms have no single true size: the dimensions below are one plain choice that
gives the catalog value, and each note says so.
"""
import io
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_measured_models import box, flat, sphere  # noqa: E402
from geo_glb_common import GLB  # noqa: E402

AIR = (0.55, 0.75, 1.0, 0.16)
EDGE = (0.20, 0.42, 0.78, 1)
WALL = (0.93, 0.92, 0.89, 1)
FLOOR = (0.72, 0.58, 0.42, 1)
WOOD = (0.55, 0.38, 0.24, 1)
WATER = (0.22, 0.62, 0.86, 0.55)
TILE = (0.86, 0.93, 0.96, 1)


def mesh_volume(positions, indices):
    """Enclosed volume of a closed, outward-wound triangle mesh (divergence theorem)."""
    tri = np.asarray(positions, dtype=np.float64)[np.asarray(indices).reshape(-1, 3)]
    return float(np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6)


class Model:
    """Collects triangles per material, then writes one node per material."""

    def __init__(self, name):
        self.glb = GLB("Universe Scales volume-model builder")
        self.name = name
        self.parts = {}
        self.materials = {}

    def material(self, key, color, rough=0.85, metal=0.0, texture=None):
        if key not in self.materials:
            self.materials[key] = self.glb.material(key, color=color, rough=rough, metal=metal,
                                                    blend=color[3] < 1, texture=texture)
        return key

    def add(self, key, triangles):
        self.parts.setdefault(key, []).extend(triangles)

    def block(self, key, x0, x1, y0, y1, z0, z1):
        self.add(key, box(x0, x1, y0, y1, z0, z1))

    def outline(self, w, d, h, y0=0.0, t=0.03):
        """Thin bars along the twelve edges of a w x d x h volume, so its boundary reads."""
        x, z = w / 2, d / 2
        for sx in (-x, x):
            for sz in (-z, z):
                self.block("edge", sx - t, sx + t, y0, y0 + h, sz - t, sz + t)
        for y in (y0, y0 + h):
            for sz in (-z, z):
                self.block("edge", -x, x, y - t, y + t, sz - t, sz + t)
            for sx in (-x, x):
                self.block("edge", sx - t, sx + t, y - t, y + t, -z, z)

    def write(self, path, labels=()):
        for key, triangles in self.parts.items():
            pos, idx, nrm = flat(triangles)
            self.glb.mesh_node(key, [self.glb.primitive(pos, idx, self.materials[key], normals=nrm)])
        for name, position, text in labels:
            self.glb.label_node(name, position, text, labelRole="dimension")
        return self.glb.write(path)


def room_shell(model, w, d, h, wall_t=0.12, floor_t=0.15, air=True):
    """Floor, a back wall and a left wall (the other two are cut away), and the air volume."""
    model.material("wall", WALL)
    model.material("floor", FLOOR, rough=0.7)
    model.material("edge", EDGE, rough=0.6)
    x, z = w / 2, d / 2
    model.block("floor", -x - wall_t, x, -floor_t, 0, -z - wall_t, z)
    model.block("wall", -x - wall_t, x, 0, h, -z - wall_t, -z)
    model.block("wall", -x - wall_t, -x, 0, h, -z, z)
    if air:
        model.material("air", AIR, rough=0.2)
        model.block("air", -x, x, 0, h, -z, z)
        model.outline(w, d, h)


def dims(w, d, h, y=0.0):
    return [("width", (0, y - 0.2, d / 2 + 0.4), f"{w:g} m"),
            ("depth", (w / 2 + 0.4, y - 0.2, 0), f"{d:g} m"),
            ("height", (w / 2 + 0.3, y + h / 2, d / 2 + 0.3), f"{h:g} m")]


def room(path):
    w, d, h = 4.0, 3.0, 2.5
    m = Model("room")
    room_shell(m, w, d, h)
    m.material("wood", WOOD)
    m.material("glass", (0.70, 0.86, 0.98, 1), rough=0.1)
    m.material("bed", (0.88, 0.89, 0.93, 1))
    m.block("glass", -0.7, 0.7, 1.0, 2.1, -1.5, -1.47)                # window in the back wall
    m.block("wood", -1.97, -2.0 + 0.03, 0, 2.05, 0.3, 1.2)           # door in the left wall
    m.block("bed", 0.0, 2.0, 0, 0.5, -1.5, 0.0)                       # 1.4 m x 2.0 m bed
    m.block("wood", -1.9, -0.9, 0, 0.75, -1.5, -0.9)                  # desk
    return m.write(path, dims(w, d, h)), w * d * h


def classroom(path):
    w, d, h = 10.0, 6.0, 2.5
    m = Model("classroom")
    room_shell(m, w, d, h)
    m.material("wood", WOOD)
    m.material("board", (0.96, 0.97, 0.98, 1), rough=0.3)
    m.material("chair", (0.25, 0.45, 0.70, 1))
    m.block("board", -2.5, 2.5, 0.9, 2.1, -3.0, -2.97)                # whiteboard
    m.block("wood", -1.0, 1.0, 0, 0.75, -2.3, -1.6)                    # teacher's desk
    for row in range(4):
        for col in range(5):
            cx, cz = -3.6 + 1.8 * col, -0.6 + 1.0 * row
            m.block("wood", cx - 0.35, cx + 0.35, 0.68, 0.74, cz - 0.25, cz + 0.25)
            for lx in (cx - 0.3, cx + 0.3):
                m.block("wood", lx - 0.02, lx + 0.02, 0, 0.68, cz - 0.02, cz + 0.02)
            m.block("chair", cx - 0.2, cx + 0.2, 0, 0.45, cz + 0.3, cz + 0.65)
    return m.write(path, dims(w, d, h)), w * d * h


def apartment_plan(m, w, d, h, bedrooms):
    """Partitions: a back strip of bedrooms, bathroom and kitchen, an open living room in front.
    Each partition leaves a 0.9 m doorway."""
    m.material("partition", (0.97, 0.96, 0.93, 1))
    m.material("tile", TILE, rough=0.4)
    t, back, door = 0.08, 2.8, 0.9
    x, z = w / 2, d / 2
    zb = -z + back
    m.block("partition", -x, x, 0, h, zb - t / 2, zb + t / 2)
    # Bedrooms, then a 2 m bathroom, then the kitchen, from the left along the back strip.
    edges = [-x + 3.2 * (k + 1) for k in range(bedrooms)] + [-x + 3.2 * bedrooms + 2.0]
    for xe in edges:
        m.block("partition", xe - t / 2, xe + t / 2, 0, h, -z, zb)
    bath = (edges[-2] if bedrooms else -x, edges[-1])
    m.block("tile", bath[0], bath[1], 0, 0.01, -z, zb)
    m.block("tile", bath[0] + 0.1, bath[0] + 0.8, 0, 0.5, -z, -z + 1.7)          # bathtub
    m.material("wood", WOOD)
    m.block("wood", edges[-1] + 0.1, x, 0, 0.9, -z, -z + 0.6)                     # kitchen counter
    m.material("sofa", (0.40, 0.48, 0.58, 1))
    m.block("sofa", -1.1, 1.1, 0, 0.8, z - 0.95, z - 0.1)
    m.material("bed", (0.88, 0.89, 0.93, 1))
    for k in range(bedrooms):
        cx = -x + 3.2 * k + 1.6
        m.block("bed", cx - 0.7, cx + 0.7, 0, 0.5, -z, -z + 2.0)


def apartment(path):
    w, d, h = 8.0, 6.0, 2.5
    m = Model("apartment")
    room_shell(m, w, d, h)
    apartment_plan(m, w, d, h, bedrooms=1)
    return m.write(path, dims(w, d, h)), w * d * h


def apartment_large(path):
    w, d, h = 10.0, 8.0, 2.5
    m = Model("apartment-large")
    room_shell(m, w, d, h)
    apartment_plan(m, w, d, h, bedrooms=2)
    return m.write(path, dims(w, d, h)), w * d * h


def house(path):
    w, d, h, slab = 10.0, 8.0, 2.5, 0.25
    m = Model("house")
    room_shell(m, w, d, h, air=False)
    x, z = w / 2, d / 2
    top = 2 * h + slab
    m.material("air", AIR, rough=0.2)
    m.block("air", -x, x, 0, h, -z, z)
    m.block("air", -x, x, h + slab, top, -z, z)
    m.outline(w, d, h)
    m.outline(w, d, h, y0=h + slab)
    m.block("floor", -x, x, h, h + slab, -z, -z + 3.0)                 # upper floor, cut open in front
    m.block("wall", -x - 0.12, x, h, top, -z - 0.12, -z)
    m.block("wall", -x - 0.12, -x, h, top, -z, z)
    m.material("wood", WOOD)
    for k in range(14):                                                  # straight stair, 14 risers
        y = h * (k + 1) / 14
        m.block("wood", x - 1.0, x, 0, y, z - 0.6 - 0.25 * (k + 1), z - 0.6 - 0.25 * k)
    # Gable roof over an unheated attic, which is not counted.
    m.material("roof", (0.62, 0.30, 0.24, 0.35), rough=0.8)
    ridge = top + 2.2
    a, b, c, e = (-x, top, -z), (x, top, -z), (x, ridge, 0), (-x, ridge, 0)
    a2, b2 = (-x, top, z), (x, top, z)
    m.add("roof", [(a, e, c), (a, c, b), (a2, b2, c), (a2, c, e)])
    labels = dims(w, d, h) + [("upper", (x + 0.3, h + slab + h / 2, z + 0.3), f"{h:g} m")]
    return m.write(path, labels), 2 * w * d * h


def pool(m, w, d, depth, deck=0.6, rim=0.12):
    """A pool basin full to the brim: the water is the volume. Walls and deck sit outside it."""
    m.material("water", WATER, rough=0.08)
    m.material("tile", TILE, rough=0.4)
    m.material("deck", (0.80, 0.78, 0.72, 1), rough=0.9)
    x, z, t = w / 2, d / 2, 0.2
    m.block("water", -x, x, -depth, 0, -z, z)
    m.block("tile", -x - t, x + t, -depth - t, -depth, -z - t, z + t)
    m.block("tile", -x - t, -x, -depth, rim, -z - t, z + t)
    m.block("tile", x, x + t, -depth, rim, -z - t, z + t)
    m.block("tile", -x, x, -depth, rim, -z - t, -z)
    m.block("tile", -x, x, -depth, rim, z, z + t)
    m.block("deck", -x - t - deck, x + t + deck, rim - 0.05, rim, -z - t - deck, -z - t)
    m.block("deck", -x - t - deck, x + t + deck, rim - 0.05, rim, z + t, z + t + deck)
    m.block("deck", -x - t - deck, -x - t, rim - 0.05, rim, -z - t, z + t)
    m.block("deck", x + t, x + t + deck, rim - 0.05, rim, -z - t, z + t)


def swimming_pool(path):
    w, d, depth = 8.0, 4.0, 1.25
    m = Model("swimming-pool")
    pool(m, w, d, depth)
    m.material("steel", (0.85, 0.86, 0.88, 1), rough=0.25, metal=0.9)
    for dz in (-0.25, 0.25):                                             # ladder rails
        m.block("steel", w / 2 - 0.35, w / 2 - 0.3, -depth + 0.2, 0.9, dz - 0.025, dz + 0.025)
    for k in range(3):
        y = -0.25 - 0.3 * k
        m.block("steel", w / 2 - 0.35, w / 2 - 0.2, y - 0.02, y + 0.02, -0.25, 0.25)
    labels = [("length", (0, 0.3, d / 2 + 1.0), f"{w:g} m"), ("width", (w / 2 + 1.0, 0.3, 0), f"{d:g} m"),
              ("depth", (-w / 2 - 0.9, -depth / 2, d / 2 + 0.6), f"{depth:g} m deep on average")]
    return m.write(path, labels), w * d * depth


def olympic_pool(path):
    w, d, depth = 50.0, 25.0, 2.0
    m = Model("olympic-pool")
    pool(m, w, d, depth, deck=3.0)
    m.material("line", (0.08, 0.12, 0.28, 1), rough=0.6)
    m.material("rope-red", (0.85, 0.20, 0.18, 1), rough=0.5)
    m.material("rope-blue", (0.15, 0.35, 0.80, 1), rough=0.5)
    m.material("block", (0.95, 0.95, 0.95, 1), rough=0.5)
    lanes, lane = 10, 2.5
    for k in range(lanes):
        cz = -d / 2 + lane * (k + 0.5)
        m.block("line", -w / 2 + 2.0, w / 2 - 2.0, -depth + 0.001, -depth + 0.02, cz - 0.125, cz + 0.125)
        for ex in (-w / 2 + 2.0, w / 2 - 2.0):                          # the T at each end
            m.block("line", ex - 0.5, ex + 0.5, -depth + 0.001, -depth + 0.02, cz - 0.5, cz + 0.5)
        m.block("block", w / 2 + 0.2, w / 2 + 0.9, 0.12, 0.75, cz - 0.25, cz + 0.25)
    for k in range(1, lanes):                                            # lane ropes between lanes
        z = -d / 2 + lane * k
        for s in range(10):
            x0 = -w / 2 + w * s / 10
            m.block("rope-red" if s in (0, 9) else "rope-blue", x0, x0 + w / 10, -0.05, 0.05, z - 0.05, z + 0.05)
    labels = [("length", (0, 0.5, d / 2 + 4.0), "50 m"), ("width", (w / 2 + 4.0, 0.5, 0), "25 m, 10 lanes"),
              ("depth", (-w / 2 - 3.5, -depth / 2, d / 2 + 2.0), "2 m deep")]
    return m.write(path, labels), w * d * depth


def salt_grain(path):
    """A halite cube of the listed volume, in micrometers, with hopper-growth terraces drawn on."""
    from PIL import Image, ImageDraw
    a = (math.pi / 6 * 0.5e-3 ** 3) ** (1 / 3) * 1e6
    image = Image.new("RGB", (256, 256), (238, 240, 242))
    draw = ImageDraw.Draw(image)
    for k in range(1, 7):
        inset = 18 * k
        draw.rectangle([inset, inset, 255 - inset, 255 - inset], outline=(214, 219, 224), width=3)
    buffer = io.BytesIO(); image.save(buffer, "PNG")
    glb = GLB("Universe Scales volume-model builder")
    crystal = glb.material("halite", color=(1, 1, 1, 1), rough=0.35,
                           texture=glb.texture(buffer.getvalue(), "image/png"))
    h = a / 2
    triangles = box(-h, h, -h, h, -h, h)
    pos, idx, nrm = flat(triangles)
    # Each face maps the full texture, centered on the face.
    axis = np.argmax(np.abs(nrm), axis=1)
    uv = np.empty((len(pos), 2))
    for k, (p, ax) in enumerate(zip(pos, axis)):
        u, v = [c for i, c in enumerate(p) if i != ax]
        uv[k] = (u / a + 0.5, v / a + 0.5)
    glb.mesh_node("halite", [glb.primitive(pos, idx, crystal, normals=nrm, uvs=uv)])
    glb.label_node("edge", (0, -h * 1.25, h), f"{a:.0f} um edge", labelRole="dimension")
    return glb.write(path), a ** 3 * 1e-18


def raindrop(path):
    """A 5 mm (equivalent-sphere diameter) drop in its falling shape, in millimeters.

    Pruppacher and Beard (1970) give the axis ratio b/a = 1.030 - 0.062 D for D in mm, so 0.72 at
    5 mm; aerodynamic pressure flattens the base more than the top. The shape is then scaled so it
    encloses exactly the volume of a 5 mm sphere."""
    ratio, flatten = 1.030 - 0.062 * 5.0, 0.82
    pos, idx, nrm = sphere(1.0, rings=64, segments=128)
    shaped = pos * np.array([1.0, ratio, 1.0])
    shaped[:, 1] = np.where(shaped[:, 1] < 0, shaped[:, 1] * flatten, shaped[:, 1])
    if mesh_volume(shaped, idx) < 0:                       # make the winding face outward
        idx = idx.reshape(-1, 3)[:, ::-1].reshape(-1)
    target = math.pi / 6 * 5.0 ** 3
    shaped *= (target / mesh_volume(shaped, idx)) ** (1 / 3)
    # Normals of the shaped surface: average of adjacent face normals.
    tri = shaped[idx.reshape(-1, 3)]
    face = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    normals = np.zeros_like(shaped)
    for k in range(3):
        np.add.at(normals, idx.reshape(-1, 3)[:, k], face)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    glb = GLB("Universe Scales volume-model builder")
    water = glb.material("rainwater", color=(0.62, 0.80, 0.95, 0.6), rough=0.05, blend=True)
    glb.mesh_node("raindrop", [glb.primitive(shaped, idx, water, normals=normals)])
    width = shaped[:, 0].max() - shaped[:, 0].min()
    glb.label_node("width", (0, shaped[:, 1].min() - 0.8, 0), f"{width:.1f} mm wide", labelRole="dimension")
    return glb.write(path), mesh_volume(shaped, idx) * 1e-9


def oceans(path):
    """All ocean water gathered into one sphere, radius 1 (the renderer sizes spheres by volume)."""
    pos, idx, nrm = sphere(1.0, rings=48, segments=96)
    shade = 0.5 + 0.5 * pos[:, 1:2]
    colors = np.hstack([0.05 + 0.08 * shade, 0.28 + 0.18 * shade, 0.55 + 0.25 * shade])
    glb = GLB("Universe Scales volume-model builder")
    sea = glb.material("ocean water", color=(1, 1, 1, 1), rough=0.25)
    glb.mesh_node("oceans", [glb.primitive(pos, idx, sea, normals=nrm, colors=colors)])
    return glb.write(path), None


def ecoli(path):
    """An E. coli cell as a spherocylinder in micrometers: 1.4 um wide, 3.0 um long overall (a 1.6 um
    cylinder between hemispherical caps), the dimensions the catalog records for strain BW25113 in
    M9 glucose. The body is the measured volume; there are no flagella or pili."""
    radius, cylinder = 0.7, 1.6
    pos, idx, nrm = sphere(1.0, rings=48, segments=96)
    # Split the sphere at its equator and pull the halves apart: the gap becomes the cylinder.
    shaped = pos * radius
    shaped[:, 1] += np.where(pos[:, 1] >= 0, cylinder / 2, -cylinder / 2)
    shaped = shaped[:, [1, 0, 2]]                         # long axis along x
    normals = nrm[:, [1, 0, 2]]
    if mesh_volume(shaped, idx) < 0:
        idx = idx.reshape(-1, 3)[:, ::-1].reshape(-1)
    glb = GLB("Universe Scales volume-model builder")
    shade = 0.5 + 0.5 * np.cos(9 * shaped[:, 0]) * np.cos(7 * shaped[:, 2])
    colors = np.stack([0.42 + 0.06 * shade, 0.70 + 0.05 * shade, 0.66 + 0.05 * shade], 1)
    wall = glb.material("cell envelope", color=(1, 1, 1, 1), rough=0.55)
    glb.mesh_node("E. coli", [glb.primitive(shaped, idx, wall, normals=normals, colors=colors)])
    glb.label_node("size", (0, -radius - 0.45, 0), "3.0 um long, 1.4 um wide", labelRole="dimension")
    return glb.write(path), mesh_volume(shaped, idx) * 1e-18


def hela_cell(path):
    """A HeLa cell as a sphere of the catalog's mean volume, 3,700 um^3 (19.2 um across), radius 1.
    The membrane is see-through; the nucleus and nucleolus inside are illustrative in size."""
    glb = GLB("Universe Scales volume-model builder")
    membrane = glb.material("cell membrane", color=(0.95, 0.72, 0.68, 0.32), rough=0.4, blend=True)
    nucleus = glb.material("nucleus", color=(0.55, 0.42, 0.72, 1), rough=0.6)
    nucleolus = glb.material("nucleolus", color=(0.35, 0.22, 0.52, 1), rough=0.6)
    pos, idx, nrm = sphere(1.0, rings=48, segments=96)
    glb.mesh_node("membrane", [glb.primitive(pos, idx, membrane, normals=nrm)])
    glb.mesh_node("nucleus", [glb.primitive(pos * 0.45 + [0.08, 0.02, 0], idx, nucleus, normals=nrm)])
    glb.mesh_node("nucleolus", [glb.primitive(pos * 0.13 + [0.17, 0.1, 0.18], idx, nucleolus, normals=nrm)])
    return glb.write(path), None


ROOMS = "Representative interiors have no single true size; these dimensions are one plain choice that gives the catalog value."
CC0 = {"author": "Universe Scales", "license": "CC0-1.0",
       "license_url": "https://creativecommons.org/publicdomain/zero/1.0/"}

MODELS = {
    "room": dict(build=room, item="Room volume", volume=30.0, pitch=32, yaw=-28,
        source="https://www.census.gov/construction/chars/",
        basis_label="Dimensions chosen to give the listed 30 cubic meters",
        note="A 4 m by 3 m bedroom with a 2.5 m ceiling: 30 cubic meters of air, outlined in blue. Two walls are cut "
             "away to show the inside. The bed, desk, door and window are context; the listed figure is the empty "
             "room, so it does not subtract furniture. " + ROOMS,
        sources=["Interior volume = floor area x ceiling height: 4.0 m x 3.0 m x 2.5 m = 30 m^3.",
                 "A 2.4-2.7 m ceiling is typical of homes; 2.5 m is used throughout these models."]),
    "classroom": dict(build=classroom, item="Classroom volume", volume=150.0, pitch=34, yaw=-24,
        source="https://nces.ed.gov/pubs2003/2003359.pdf",
        basis_label="Dimensions chosen to give the listed 150 cubic meters",
        note="A 10 m by 6 m classroom (60 square meters) with a 2.5 m ceiling: 150 cubic meters of air, outlined in "
             "blue, set out with 20 desks facing a whiteboard. Two walls are cut away. Furniture is context and is "
             "not subtracted. " + ROOMS,
        sources=["Interior volume = 10.0 m x 6.0 m x 2.5 m = 150 m^3.",
                 "Desks are 0.7 m x 0.5 m at 0.72 m height, a common student-desk size."]),
    "apartment": dict(build=apartment, item="Apartment", volume=120.0, pitch=48, yaw=-20,
        source="https://www.census.gov/construction/chars/",
        basis_label="Dimensions chosen to give the listed 120 cubic meters",
        note="A one-bedroom apartment, 8 m by 6 m (48 square meters) under a 2.5 m ceiling: 120 cubic meters, "
             "outlined in blue. The volume is the floor area times the ceiling height, so thin interior partitions "
             "are not subtracted. Two outer walls are cut away. " + ROOMS,
        sources=["Interior volume = 8.0 m x 6.0 m x 2.5 m = 120 m^3."]),
    "apartment-large": dict(build=apartment_large, item="Apartment volume", volume=200.0, pitch=48, yaw=-20,
        source="https://www.census.gov/construction/chars/",
        basis_label="Dimensions chosen to give the listed 200 cubic meters",
        note="A two-bedroom apartment, 10 m by 8 m (80 square meters) under a 2.5 m ceiling: 200 cubic meters, "
             "outlined in blue. Interior partitions are not subtracted. Two outer walls are cut away. " + ROOMS,
        sources=["Interior volume = 10.0 m x 8.0 m x 2.5 m = 200 m^3."]),
    "house": dict(build=house, item="House interior volume", volume=400.0, pitch=26, yaw=-30,
        source="https://www.census.gov/construction/chars/",
        basis_label="Dimensions chosen to give the listed 400 cubic meters",
        note="A two-storey house on a 10 m by 8 m footprint, each storey 2.5 m high: two blocks of 200 cubic meters "
             "of air, 400 in all (160 square meters of floor). The floor between storeys, the walls and the "
             "unheated attic under the roof are not counted. Two walls are cut away. " + ROOMS,
        sources=["Interior volume = 2 storeys x 10.0 m x 8.0 m x 2.5 m = 400 m^3.",
                 "Recent new US single-family houses average about 200-230 m^2 of floor area (US Census, "
                 "Characteristics of New Housing), so this is a modest house."]),
    "swimming-pool": dict(build=swimming_pool, item="Swimming pool", volume=40.0, pitch=45, yaw=0,
        source="https://en.wikipedia.org/wiki/Swimming_pool",
        basis_label="Dimensions chosen to give the listed 40 cubic meters",
        note="A small backyard pool, 8 m by 4 m with an average depth of 1.25 m, filled to the top: 40 cubic "
             "meters (40,000 liters) of water. The water is the measured volume; the tiled walls and deck are "
             "context. Real pools slope from a shallow to a deep end. " + ROOMS,
        sources=["Water volume = 8.0 m x 4.0 m x 1.25 m = 40 m^3."]),
    "olympic-pool": dict(build=olympic_pool, item="Olympic swimming pool", volume=2500.0, pitch=60, yaw=0,
        source="https://www.worldaquatics.com/rules/competition-regulations",
        basis_label="World Aquatics facilities rules: 50 m x 25 m, 10 lanes",
        note="An Olympic pool, 50 m long and 25 m wide with ten 2.5 m lanes, filled to a uniform 2 m depth: 2,500 "
             "cubic meters (2.5 million liters). The water is the measured volume. 2 m is the minimum depth in the "
             "World Aquatics rules, and 3 m is recommended, which would hold 3,750 cubic meters.",
        sources=["World Aquatics Facilities Rules FR 2: length 50.0 m, width 25 m for 10 lanes of 2.5 m, minimum depth 2.0 m (3.0 m recommended).",
                 "Water volume = 50 m x 25 m x 2.0 m = 2,500 m^3."]),
    "salt-grain": dict(build=salt_grain, item="Grain of salt volume", volume=6.544984694978736e-11, pitch=24, yaw=-35,
        source="https://ucanr.edu/program/uc-master-food-preserver-program/article/salt-only-rock-we-eat-may-2025",
        basis_label="Listed volume: a 0.5 mm canning-salt grain as a sphere (UC Master Food Preserver Program)",
        note="A cube of rock salt (halite) 403 micrometers on an edge, which holds the listed 6.5e-11 cubic meters: "
             "the volume of a 0.5 mm sphere, the catalog's representative canning-salt grain. Salt crystals grow "
             "as cubes, often with stepped hopper faces, drawn here as faint terraces; real grains are rounded "
             "and vary in size.",
        sources=["Listed value: sphere of 0.5 mm diameter, pi/6 x (0.5 mm)^3 = 6.54e-11 m^3, for canning/pickling salt (UC ANR, 2025).",
                 "Edge = (6.54e-11 m^3)^(1/3) = 403 um.",
                 "Halite (NaCl) has a cubic crystal habit; hopper growth leaves stepped, hollowed faces."]),
    "raindrop": dict(build=raindrop, item="Raindrop volume", volume=6.5e-8, pitch=6, yaw=0,
        source="https://doi.org/10.1002/qj.49709640807",
        basis_label="Pruppacher & Beard (1970): shape of falling raindrops",
        note="A raindrop with the volume of a 5 mm sphere (65 cubic millimeters), drawn in the shape a drop that "
             "size actually takes while falling: not a teardrop, but a bun flattened underneath by air pressure, "
             "about 28% shorter than it is wide. Drops larger than about 5 mm usually break apart.",
        sources=["H. R. Pruppacher and K. V. Beard (1970), Q. J. R. Meteorol. Soc. 96, 247: axis ratio b/a = 1.030 - 0.062 D (D in mm), 0.72 at 5 mm.",
                 "The base is flattened further than the top (factor 0.82) and the shape scaled to enclose exactly pi/6 x (5 mm)^3."]),
    "ecoli": dict(build=ecoli, item="Escherichia coli cell volume", volume=3.89976368065613e-18, pitch=18, yaw=-20,
        source="https://en.wikipedia.org/wiki/Escherichia_coli",
        basis_label="Catalog dimensions: strain BW25113 in M9 glucose, 1.4 x 3.0 um spherocylinder",
        note="An Escherichia coli cell as the rod it is: a cylinder with rounded ends, 1.4 micrometers wide and "
             "3.0 long overall, the size the catalog records for the lab strain BW25113 growing on glucose at "
             "37 C. Its volume, 3.9 cubic micrometers (3.9 femtoliters), is the listed value. Cells grow longer "
             "and divide, and are smaller in poorer media; the flagella and pili are left off.",
        sources=["Volume = pi w^2 (L - w) / 4 + pi w^3 / 6 with width w = 1.4 um and length L = 3.0 um: 3.90 um^3 (catalog qualifiers, from the dataset's cited growth-condition source)."]),
    "hela": dict(build=hela_cell, item="Human cell volume", volume=3.7e-15, pitch=8, yaw=0,
        source="https://en.wikipedia.org/wiki/HeLa",
        basis_label="Catalog value: mean volume of cultured HeLa cells, 3,700 um^3",
        note="A human cell of the listed volume, 3,700 cubic micrometers, the mean for cultured HeLa cells: drawn "
             "as a sphere of that volume, 19.2 micrometers across, which is roughly how they look while "
             "suspended; on a dish they spread out flat. The nucleus and nucleolus inside are illustrative. "
             "Human cells range from about 100 cubic micrometers for a red blood cell to over a million for an egg.",
        sources=["Catalog value: mean HeLa cell volume 3.7e-15 m^3 (3,700 um^3); equal-volume sphere diameter (6V/pi)^(1/3) = 19.2 um."]),
    "oceans": dict(build=oceans, item="Earth's oceans", volume=1.332e18, pitch=0, yaw=0, geometry="sphere",
        source="https://www.usgs.gov/media/images/all-earths-water-a-single-sphere",
        basis_label="Charette & Smith (2010): ocean volume 1.332 billion cubic kilometers",
        note="All of Earth's ocean water, about 1.33 billion cubic kilometers, gathered into one ball 1,365 km "
             "across, the idea behind the USGS's well-known 'all Earth's water in a sphere' illustration. "
             "Earth's own volume is listed separately for comparison: it is about 800 times larger.",
        sources=["M. A. Charette and W. H. F. Smith (2010), Oceanography 23(2), 112: ocean volume 1.332e9 km^3.",
                 "Diameter of a sphere of that volume = (6V/pi)^(1/3) = 1,365 km."]),
}


def presentation(meta, size, path):
    """Reference size and layout from the built file: the cube root of the volume in model units."""
    if meta.get("geometry") == "sphere":
        return {"yaw": meta["yaw"]}
    import struct
    data = Path(path).read_bytes()
    length = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + length])
    lows = np.min([a["min"] for a in doc["accessors"] if "min" in a], axis=0)
    highs = np.max([a["max"] for a in doc["accessors"] if "max" in a], axis=0)
    # The HeLa sphere has radius 1 in model units: one unit is the radius of a sphere of its volume.
    unit = {"salt-grain": 1e-6, "raindrop": 1e-3, "ecoli": 1e-6,
            "hela": (3 * 3.7e-15 / (4 * math.pi)) ** (1 / 3)}.get(Path(path).stem.removeprefix("volume-"), 1.0)
    reference = (meta["volume"] ** (1 / 3)) / unit
    extent = round(float(max(highs - lows) / reference), 2)
    return {"reference_size": reference, "layout_width_factor": extent, "display_extent_factor": extent,
            "focus_scale_factor": round(extent * 1.1, 2), "pitch": meta["pitch"], "yaw": meta["yaw"]}


def register(names):
    for name in names or MODELS:
        meta = MODELS[name]
        model_id = f"volume-{name}"
        with tempfile.TemporaryDirectory() as tmp:
            glb = Path(tmp) / f"{model_id}.glb"
            size, volume = meta["build"](glb)
            if volume is not None and not math.isclose(volume, meta["volume"], rel_tol=1e-2):
                raise SystemExit(f"{name}: built volume {volume} does not match {meta['volume']}")
            notes = ROOT / "content/visualizations/models/sources" / f"{model_id}.md"
            notes.write_text(f"# {meta['item']} ({model_id})\n\n{meta['note']}\n\n## Basis\n\n" +
                             "".join(f"- {line}\n" for line in meta["sources"]) +
                             f"\nBuilt by `scripts/build_volume_models.py {name}` (CC0). The shown volume equals "
                             "the listed Volume value; nothing is scaled by eye.\n")
            entry = {"id": model_id, **CC0, "source": meta["source"], "basis_url": meta["source"],
                     "basis_label": meta["basis_label"], "link_label": "Model basis",
                     "license_files": ["licenses/CC0-1.0.txt", f"sources/{model_id}.md"],
                     "matches": {"volume": [meta["item"]]}, "geometry": meta.get("geometry", "mesh"),
                     "representation": "dimensioned_illustration",
                     "volume_semantics": "analytic_sphere" if meta.get("geometry") == "sphere"
                                         else "dimensioned_model_volume",
                     "closed_volume_checked": False,
                     "presentation": presentation(meta, size, glb), "note": meta["note"],
                     "processing": {"script": "scripts/build_volume_models.py", "model": name}}
            if meta.get("geometry") == "sphere":
                entry["normalized_radius"] = 1
            entry_path = Path(tmp) / "entry.json"
            entry_path.write_text(json.dumps(entry))
            out = subprocess.run([sys.executable, str(ROOT / "scripts/register_model.py"), str(entry_path), str(glb),
                                  "--dimension", "volume"], cwd=ROOT, capture_output=True, text=True)
            if out.returncode:
                raise SystemExit(out.stderr)
            print((out.stdout or out.stderr).strip().splitlines()[-1])


def main():
    if sys.argv[1:2] == ["--register"]:
        register(sys.argv[2:])
        return
    out = Path(sys.argv[1])
    for name in sys.argv[2:] or MODELS:
        size, volume = MODELS[name]["build"](out / f"volume-{name}.glb")
        print(json.dumps({"model": f"volume-{name}", "bytes": size, "volume_m3": volume}))


if __name__ == "__main__":
    main()
