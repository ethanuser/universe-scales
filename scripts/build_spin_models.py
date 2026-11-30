#!/usr/bin/env python3
"""Build dimensioned Spin GLBs offline from the facts in their source notes.

Pass --register to install via register_model.py, or --check to verify the
installed models and registry. The inputs are transcribed measurements.
"""
import argparse
import functools
import json
import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np

from build_measured_models import box, flat, merge, rod, sphere
from fetch_model_assets import inspect_glb
from geo_glb_common import GLB
from register_model import MODELS, REGISTRY, ROOT, register

LONDON = "https://www.londoneye.com/about-us/history/"
HDD_5400 = "https://www.seagate.com/www-content/product-content/seagate-laptop-fam/barracuda_25/en-us/docs/100807728h.pdf"
HDD_7200 = "https://www.seagate.com/files/www-content/product-content/momentus-fam/momentus-thin/en-us/docs/100737930h.pdf"
CENTRIFUGE = "https://www.beckman.com/centrifuges/rotors/fixed-angle"
DENTAL = "https://www.wh.com/en_global/dental-products/restoration-prosthetics/turbines/synea"
NICER = "https://arxiv.org/html/2407.06789#A1"
HESSELS = "https://arxiv.org/abs/astro-ph/0601337"
TIRE = "https://www.michelinman.com/auto/tires/michelin-crossclimate-2"

STEEL = (0.58, 0.65, 0.72, 1)
DARK = (0.08, 0.11, 0.15, 1)
GOLD = (0.94, 0.50, 0.13, 1)
CYAN = (0.19, 0.60, 0.77, 1)
WHITE = (0.83, 0.89, 0.92, 1)


class Scene(GLB):
    def __init__(self):
        super().__init__("Universe Scales dimensioned Spin models")
        self.palette = {}

    def paint(self, name, color, rough=0.55, **kwargs):
        if name not in self.palette:
            self.palette[name] = self.material(name, color, rough=rough, **kwargs)
        return self.palette[name]

    def surface(self, name, geometry, material):
        positions, indices, normals = geometry
        self.mesh_node(name, [self.primitive(positions, indices, material, normals=normals)])

    def group(self, name, children, position=None):
        scene = self.doc["scenes"][0]["nodes"]
        for index in children:
            scene.remove(index)
        node = {"name": name, "children": children}
        if position is not None:
            node["translation"] = list(position)
        scene.append(len(self.doc["nodes"]))
        self.doc["nodes"].append(node)

    def roots(self):
        return self.doc["scenes"][0]["nodes"][:]


def polar(radius, angle, z=0):
    return radius * math.cos(angle), radius * math.sin(angle), z


def turned(profile, segments=96, arc=(0, math.tau)):
    """Revolve a cross-section in radius and axial distance about Z."""
    angles = np.linspace(*arc, segments + 1)
    c, s = np.cos(angles), np.sin(angles)
    parts = []
    for (r0, z0), (r1, z1) in zip(profile, profile[1:]):
        n_r, n_z = np.array([z1 - z0, r0 - r1]) / math.hypot(z1 - z0, r1 - r0)
        normal = np.column_stack((n_r * c, n_r * s, np.full_like(c, n_z)))
        positions = np.vstack([np.column_stack((r * c, r * s, np.full_like(c, z)))
                               for r, z in ((r0, z0), (r1, z1))])
        a = np.arange(segments)
        b = a + segments + 1
        triangles = np.column_stack((a, a + 1, b, a + 1, b + 1, b)).reshape(-1, 2, 3)
        if not r0:
            triangles = triangles[:, 1:]
        if not r1:
            triangles = triangles[:, :1]
        parts.append((positions, triangles.ravel(), np.vstack((normal, normal))))
    return merge(parts)


def disc(inner, outer, low, high, **kwargs):
    profile = [(inner, low), (outer, low), (outer, high), (inner, high)]
    if inner:
        profile.append(profile[0])
    return turned(profile, **kwargs)


def ellipsoid(radii, segments=40, rings=20):
    p, i, n = sphere(1, segments=segments, rings=rings)
    radii = np.asarray(radii)
    normal = n / radii
    return p * radii, i, normal / np.linalg.norm(normal, axis=1)[:, None]


def axes_y(geometry):
    # Rotate Z to Y by -90 degrees about X, preserving mesh winding.
    p, i, n = geometry
    return p[:, [0, 2, 1]] * [1, 1, -1], i, n[:, [0, 2, 1]] * [1, 1, -1]


def london_eye(g):
    white = g.paint("Wheel steel", WHITE)
    cable = g.paint("Steel cables", (0.38, 0.46, 0.55, 1))
    glass = g.paint("Blue grey glazing", (0.26, 0.56, 0.66, 1), rough=0.23)
    ground = -69.2  # 135 m to the uppermost modeled capsule.
    g.surface("Fixed spindle", disc(0, 1.05, -19, 4), cable)
    g.surface("Cantilever and backstays", merge([
        rod((0, 0, -19), (x, ground + 1.5, -42), 2.05, 16) for x in (-21, 21)
    ] + [
        rod((0, 0, -19), (x, ground + 1.5, -88), .31, 8) for x in (-27, 27)
    ]), white)
    g.surface("Foundation pads", flat([
        triangle for x, z in [(-21, -42), (21, -42), (-27, -88), (27, -88)]
        for triangle in box(x - 3, x + 3, ground, ground + 2, z - 3, z + 3)
    ]), cable)
    g.group("Housing", g.roots())

    g.surface("120 m outer rim", disc(58.6, 60, -1.35, 1.35, segments=192), white)
    g.surface("Inner rim", disc(56.0, 56.75, -.60, .60, segments=192), white)
    g.surface("Rotating hub", disc(1.06, 2.0, -4.8, 4.8), white)
    g.surface("80 tension spokes", merge([
        rod(polar(1.9, a + offset, z), polar(56.5, a), .19)
        for z, offset in [(-4.5, .75), (4.5, -.75)]
        for a in np.arange(40) * math.tau / 40
    ]), cable)
    g.surface("Rim lattice and capsule mounts", merge([
        rod(polar(56.4, a - math.tau / 64), polar(59.0, a), .42)
        for a in np.arange(32) * math.tau / 32
    ] + [rod(polar(59.0, a), polar(63.2, a), .65) for a in np.arange(32) * math.tau / 32]), white)

    g.surface("Capsule shell", ellipsoid((2, 2, 4), segments=24, rings=12), glass)
    g.surface("Capsule floor band", axes_y(disc(0, 1, -.04, .04, segments=48)), white)
    shell, band = g.roots()[-2:]
    # Reuse the mesh buffers for all capsules. Each cabin has its own leveling pivot.
    g.doc["nodes"][band]["scale"] = [1.94, 1, 3.88]
    g.doc["nodes"][band]["translation"] = [0, -.4, 0]
    for index in range(32):
        children = [shell, band]
        if index:
            children = []
            for template in (shell, band):
                child = len(g.doc["nodes"])
                g.doc["nodes"].append(g.doc["nodes"][template].copy())
                g.doc["scenes"][0]["nodes"].append(child)
                children.append(child)
        g.group(f"Capsule{index + 1:02}", children, polar(63.8, index * math.tau / 32))
    g.group("Rotor", g.roots()[1:])


def drive(g, height):
    base = g.paint("Cast case", DARK)
    border = g.paint("Machined edge", STEEL)
    magnetic = g.paint("Magnetic disk", (0.63, 0.70, 0.77, 1), rough=.27, metal=.28)
    gold = g.paint("Flexible circuit", GOLD)
    label = g.paint("Animation fiducial", CYAN)
    w, length, r = 69.85 / 2, 100.35, 32.5
    front, back = -36, length - 36
    g.surface("Chassis floor", flat(box(-w, w, 0, 1.4, front, back)), base)
    sides = [(-w, -w + 1.5), (w - 1.5, w)]
    g.surface("Case rim", flat([
        triangle for x0, x1 in sides for triangle in box(x0, x1, 1.4, height, front, back)
    ] + box(-w + 1.5, w - 1.5, 1.4, height, back - 2, back)
      + box(-w + 1.5, w - 1.5, 1.4, height, front, front + 1.5)), border)
    g.surface("Actuator pivot", axes_y(disc(0, 8, 1.4, 5.45)), base)
    g.doc["nodes"][-1]["translation"] = [-21, 0, 44]
    g.surface("Actuator arm", merge([
        rod((-21, 5.0, 44), (-15, 5.0, 25), 1.75, 12),
        rod((-15, 5.0, 25), (-12, 4.6, 19), 1.0, 12),
    ]), border)
    g.surface("Flex cable", flat(box(-28, -12, 2.0, 2.7, 49, 56)), gold)
    g.group("Housing", g.roots())

    g.surface("Single 65 mm platter", axes_y(disc(7, r, 3.0, 3.635)), magnetic)
    g.surface("Spindle and clamp", axes_y(disc(0, 8, 1.4, 4.45)), border)
    for radius in (11, 21, 29):
        g.surface(f"Surface guide {radius}", axes_y(disc(radius, radius + .12, 3.64, 3.65)), border)
    g.surface("Phase mark", axes_y(disc(22, 30, 3.65, 3.67, arc=(.20, .28), segments=8)), label)
    g.group("Rotor", g.roots()[1:])


def centrifuge(g):
    steel = g.paint("Titanium section", STEEL, rough=.45)
    shell = g.paint("Instrument base", DARK)
    tubes = g.paint("Tube shell", (0.36, 0.66, 0.76, .42), blend=True)
    sample = g.paint("Sample guide", GOLD)
    g.surface("Fixed instrument base", axes_y(disc(0, 58, -57, -48)), shell)
    g.surface("Fixed bearing", axes_y(disc(9.6, 17, -48, -44)), steel)
    g.group("Housing", g.roots())

    g.surface("Vertical spindle", axes_y(disc(0, 9.5, -48, 3)), steel)
    g.surface("Rotor section", axes_y(disc(9.5, 56, -44, -38)), steel)
    for i, a in enumerate(np.arange(6) * math.tau / 6, 1):
        outward = np.array([math.cos(a), 0, math.sin(a)])
        low, high = 27.5 * outward, 48.3 * outward + [0, -20.8 / math.tan(math.pi / 6), 0]
        direction = (high - low) / np.linalg.norm(high - low)
        end_allowance = (51 - np.linalg.norm(high - low)) / 2
        start, end = low - end_allowance * direction, high + end_allowance * direction
        g.surface(f"Tube{i}", rod(start, end, 6.5, segments=28), tubes)
        g.surface(f"Sample{i}", rod(low, high, 2.7, segments=20), sample)
    g.group("Rotor", g.roots()[1:])


def dental(g):
    case = g.paint("Handpiece metal", STEEL, rough=.32, metal=.22)
    cut = g.paint("Cut edges", DARK)
    buckets = g.paint("Turbine illustration", GOLD)
    bur = g.paint("Bur", (0.79, 0.84, 0.88, 1), rough=.45)
    housing_arc = (math.radians(135), math.radians(405))
    g.surface("10 mm sectioned head", disc(4.15, 5, -6.8, 3.2, arc=housing_arc, segments=72), case)
    g.surface("Bearing housing", disc(2, 4.18, -6.2, -4.8, arc=housing_arc), cut)
    g.surface("Handle cutaway", merge([
        rod((-33, 0, -2.3), (-13, 0, -.8), 4.3, 36),
        rod((-13, 0, -.8), (-4, 0, -1.8), 3.2, 36),
    ]), case)
    g.surface("Compressed air inlet", rod((-15, 1.8, -.4), (-3.2, 2.1, -.4), .48, 16), cut)
    g.group("Housing", g.roots())

    g.surface("Chuck and turbine wheel", disc(0, 2.9, -2.9, -1.1), buckets)
    g.surface("Eight illustrative air buckets", merge([
        rod(polar(2.38, a - .18, -1.8), polar(3.7, a, -1.3), .45, 8)
        for a in np.arange(8) * math.tau / 8
    ]), buckets)
    g.surface("ISO 1797 shank", disc(0, .8, -4.7, 11.9), bur)
    g.surface("Bur tip", turned([(0, 11.9), (.78, 11.9), (.96, 12.25), (.88, 13.9), (0, 14.3)]), bur)
    g.group("Rotor", g.roots()[1:])


def surface_patch(radius, center, longitude, inner, outer):
    """Circular belt or cap on a sphere with north along +Y."""
    c = np.array([math.sin(center) * math.cos(longitude), math.cos(center),
                  math.sin(center) * math.sin(longitude)])
    a = np.cross(c, [0, 1, 0])
    a /= np.linalg.norm(a)
    b = np.cross(c, a)
    angle = np.linspace(0, math.tau, 81)
    tangent = np.cos(angle)[:, None] * a + np.sin(angle)[:, None] * b
    rows = [[math.cos(r) * c + math.sin(r) * t for t in tangent] for r in np.linspace(inner, outer, 13)]
    normal = np.asarray(rows).reshape(-1, 3)
    i = np.arange(12 * 81).reshape(12, 81)[:, :-1].ravel()
    indices = np.column_stack((i, i + 81, i + 1, i + 1, i + 81, i + 82)).ravel()
    return normal * radius, indices, normal


def pulsar(g, timed):
    radius = 11.36 if timed else 12
    body = g.paint("Illustrative stellar surface", (0.22, 0.30, 0.48, 1), rough=.85)
    guide = g.paint("Diagram guides", CYAN, emissive=(.06, .15, .19))
    hot = g.paint("Hot X-ray region", (1, .30, .06, 1), emissive=(.9, .18, .02))
    warm = g.paint("Warmer X-ray region", (.73, .17, .065, 1), emissive=(.50, .09, .01))
    g.surface("Spin axis", rod((0, -20, 0), (0, 20, 0), .17, 12), guide)
    if not timed:
        g.surface("Conditional 16 km nonrotating-radius bound", axes_y(disc(15.91, 16.09, -.07, .07, segments=128)), guide)
    g.group("Housing", g.roots())

    g.surface("Star", ellipsoid((radius, radius, radius), segments=96, rings=48), body)
    if timed:
        # Choudhury et al. table 4. The camera meridian is -X, and right-hand
        # positive spin about +Y decreases longitude in surface_patch().
        origin = math.pi - math.tau * .4429
        secondary = math.pi - math.tau * (.4704 + .5)
        g.surface("Primary emitting annulus",
                  surface_patch(radius + .018, .146, origin, .433 * .139, .433), hot)
        g.surface("Secondary warm cap",
                  surface_patch(radius + .018, 2.307, secondary - .0041, 0, .197), warm)
        g.surface("Secondary hot core",
                  surface_patch(radius + .035, 2.348, secondary, 0, .0299), hot)
    else:
        g.surface("Illustrative phase marker", surface_patch(radius + .025, 1.85, math.pi, 0, .10), hot)
    g.group("Rotor", g.roots()[1:])


def car_wheel(g):
    tire = g.paint("Rubber", DARK, rough=.96)
    tread = g.paint("Tread shoulder blocks", (.12, .15, .19, 1), rough=.96)
    rim = g.paint("Alloy", STEEL, rough=.37, metal=.22)
    steel = g.paint("Brake disc", (.37, .45, .53, 1))
    caliper = g.paint("Caliper", (.77, .13, .085, 1))
    valve = g.paint("Phase fiducial", GOLD)
    g.surface("Stationary carrier", disc(0, .047, -.127, -.088), steel)
    g.surface("Fixed caliper", flat(box(.093, .153, -.054, .033, -.093, -.051)), caliper)
    g.group("Housing", g.roots())

    bead, outer, half_width = .4064 / 2, .6524 / 2, .205 / 2
    tire_profile = [(bead, -.087), (.246, -half_width), (.292, -.100), (.318, -.086),
                    (outer, -.062), (outer, .062), (.318, .086), (.292, .100),
                    (.246, half_width), (bead, .087), (bead, -.087)]
    g.surface("205-60R16 tire envelope", turned(tire_profile), tire)
    g.surface("Shoulder tread guides", merge([
        turned([(.316, z), (.3228, z + .016)], segments=4, arc=(a, a + .10))
        for z in (-.081, .065) for a in np.arange(30) * math.tau / 30
    ]), tread)
    g.surface("16 inch wheel", disc(.185, bead, -.086, .087), rim)
    g.surface("Five spokes", merge([
        rod(polar(.044, a + .20, .026), polar(.187, a, .076), .021, 16)
        for a in np.arange(5) * math.tau / 5
    ]), rim)
    g.surface("Hub", disc(0, .062, -.088, .061), rim)
    g.surface("Brake disc", disc(.054, .135, -.086, -.071), steel)
    g.surface("Valve stem", rod((.19, 0, .074), (.199, 0, .106), .007, 12), valve)
    g.group("Rotor", g.roots()[1:])


def motion(axis, view_side, tilt, repetitions=1, capsules=0, roll=0):
    ratio = -1 if view_side == "positive" else 1
    return {"view_side": view_side, "view_tilt": tilt, "view_roll": roll, "repetitions": repetitions,
            "rotations": [{"node": "Rotor", "axis": axis, "ratio": ratio}] + [
                {"node": f"Capsule{i + 1:02}", "axis": axis, "ratio": -ratio}
                for i in range(capsules)]}


Z, Y = [0, 0, 1], [0, 1, 0]
MODELS_TO_BUILD = [
    ("spin-london-eye", "London Eye", london_eye, LONDON, 120, "m",
     motion(Z, "positive", 16, 32, 32), {},
     "The 120 m wheel has 32 level capsules and turns once every 30 minutes. The view is from the river side. "
     "The cable layout, support placement and glazing details are simplified."),
    ("spin-hard-drive-5400", "Hard drive platter at 5400 rpm", functools.partial(drive, height=7.0),
     HDD_5400, 65, "mm", motion(Y, "positive", 24), {"pitch": 90},
     "Cutaway based on the one-platter Seagate ST500LM030. The 65 mm platter is a reference 2.5-inch-class disk. "
     "An added blue mark shows phase. The case and read/write actuator stay fixed."),
    ("spin-hard-drive-7200", "Hard drive platter at 7200 rpm", functools.partial(drive, height=6.8),
     HDD_7200, 65, "mm", motion(Y, "positive", 24), {"pitch": 90},
     "Cutaway based on the one-platter Seagate ST500LM021. The 65 mm platter is a reference 2.5-inch-class disk. "
     "An added blue mark shows phase. The case and read/write actuator stay fixed."),
    ("spin-tla-100-3", "Ultracentrifuge rotor", centrifuge, CENTRIFUGE, 51, "mm",
     motion(Y, "positive", 51, 6, roll=90), {"pitch": 90},
     "Beckman Coulter TLA-100.3 section with six 13 × 51 mm tube envelopes at 30° to the drive shaft. "
     "The casing and rotor bulk are cut away to expose the sample positions. The base is illustrative."),
    ("spin-synea-tk-97", "Dentist drill turbine", dental, DENTAL, 10, "mm",
     motion(Z, "positive", 53, 8), {"roll": 23},
     "The W&H Synea TK-97 head is 10 mm wide and takes a 1.6 mm shank. "
     "The air turbine and bur share an axis perpendicular to the head; bucket profiles and the cutaway housing are illustrative."),
    ("spin-psr-j0437", "Pulsar", functools.partial(pulsar, timed=True), NICER, 22.72, "km",
     motion(Y, "negative", 180 - math.degrees(2.39993), roll=-66), {"pitch": -90},
     "PSR J0437−4715 with an 11.36 km equatorial radius and hot X-ray regions inferred from NICER pulse fits. "
     "The view uses the fit’s 137.5° inclination to the spin axis. Colors and the spherical surface are diagram conventions."),
    ("spin-psr-j1748", "Fastest known pulsar", functools.partial(pulsar, timed=False), HESSELS, 32, "km",
     motion(Y, "negative", 45, roll=-66), {"pitch": -90},
     "PSR J1748−2446ad spins at 716.35556 turns per second. The blue ring marks a conditional 16 km bound "
     "on the star’s nonrotating reference radius for a mass below two solar masses. "
     "The 12 km sphere, viewing angle and orange phase marker are illustrative."),
    ("spin-car-wheel", "Car wheel at 60 mph", car_wheel, TIRE, .6524, "m",
     motion(Z, "positive", 19, 30), {},
     "A 205/60R16 tire envelope on a 16-inch wheel. The case uses a 0.32 m effective rolling radius at 60 mph. "
     "The view is from the car’s right side for travel to the right. The tread and brake hardware are illustrative."),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--register", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--output", type=Path)
    args = parser.parse_args()
    installed = {item["id"]: item for item in json.loads(REGISTRY.read_text())["models"]}
    with tempfile.TemporaryDirectory() as tmp:
        out = args.output or Path(tmp)
        for model_id, name, build, source, size, units, rig, pose, note in MODELS_TO_BUILD:
            scene = Scene()
            build(scene)
            path = out / f"{model_id}.glb"
            scene.write(path)
            entry = dict(id=model_id, source=source, note=note, author="Universe Scales", license="CC0-1.0",
                         license_url="https://creativecommons.org/publicdomain/zero/1.0/",
                         license_files=["licenses/CC0-1.0.txt"], matches={"angular-velocity": [name]},
                         geometry="mesh", representation="dimensioned_illustration",
                         volume_semantics="not_applicable", closed_volume_checked=False,
                         presentation={"reference_size": size, **pose}, angular_motion=rig,
                         processing={"script": "scripts/build_spin_models.py", "units": units,
                                     "source_note": f"content/visualizations/models/sources/{model_id}.md"})
            if args.register:
                metadata = Path(tmp) / f"{model_id}.json"
                metadata.write_text(json.dumps(entry))
                register(metadata, path, "angular-velocity")
            if args.check:
                data = path.read_bytes()
                actual = installed[model_id]
                expected = {**entry, **inspect_glb(data), "src": str((MODELS / path.name).relative_to(ROOT))}
                # A binary buffer can change at an ULP across NumPy/libm builds.
                # Here check the reproducible installed bytes and metadata together.
                if data != (MODELS / path.name).read_bytes() or actual != expected:
                    raise SystemExit(f"Stale generated Spin model: {model_id}")
                print(f"Checked {model_id}: {actual['bytes']:,} bytes")
    if args.register:
        # The shared registrar uses Python JSON formatting. Restore the existing
        # registry's JavaScript formatting so older entries stay byte-for-byte.
        subprocess.run(["node", "-e", "const fs = require('node:fs'), file = process.argv[1];"
                        "fs.writeFileSync(file, JSON.stringify(JSON.parse(fs.readFileSync(file)), null, 2) + '\\n');",
                        str(REGISTRY)], check=True)


if __name__ == "__main__":
    main()
