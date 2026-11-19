#!/usr/bin/env python3
"""Build the dimensioned Length albatross and octopus illustrations offline.

See the per-model source notes for the published measurements and the
illustrative choices. Coordinates are in metres, with Y up.
"""
import argparse
import json
import math
import tempfile
from pathlib import Path

import numpy as np
import yaml

from fetch_model_assets import inspect_glb
from geo_glb_common import GLB
from register_model import register

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "content/visualizations/models"
ALBATROSS_SPAN = 3.63
OCTOPUS_SPAN = 4.3
OCTOPUS_TIP = OCTOPUS_SPAN / 2
MANTLE_LENGTH = OCTOPUS_TIP / 4
WING_AREA = .626 * (ALBATROSS_SPAN / 3.11)**2
PLANFORM = "https://doi.org/10.1371/journal.pone.0013982.g007"
MORPHOMETRY = "https://doi.org/10.1046/j.1365-2435.2001.00514.x"
FAO = "https://www.fao.org/4/i3489e/i3489e.pdf#page=144"

# Witton and Habib Fig. 7A, offsets in pixels from the centerline and
# mean left/right edge rows. Stations begin at the anatomical shoulder.
WING_STATIONS = np.array([
    [17, 120.5, 165], [24, 121, 162], [35, 122, 159], [50, 123, 159],
    [65, 123, 158], [80, 123, 157], [95, 123, 154.5], [110, 121, 152],
    [125, 119, 150], [140, 116, 144.5], [155, 116, 141], [170, 117, 138],
    [185, 118, 137], [200, 120, 135], [208, 120, 131.5], [216, 121, 130],
    [223, 122, 126], [228, 123, 123],
])


def surface(glb, points, triangles, material, colors=None):
    points = np.asarray(points).reshape(-1, 3)
    triangles = np.asarray(triangles).reshape(-1, 3)
    edges = points[triangles[:, 1:]] - points[triangles[:, :1]]
    faces = np.cross(edges[:, 0], edges[:, 1])
    valid = np.linalg.norm(faces, axis=1) > 1e-12
    triangles, faces = triangles[valid], faces[valid]
    normals = np.zeros_like(points)
    for corner in triangles.T:
        np.add.at(normals, corner, faces)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    return glb.primitive(points, triangles.ravel(), material, normals=normals, colors=colors, rgba8=True)


def loft(glb, name, rings, material, colors=None):
    """Join periodic cross sections, orienting triangles away from their ring centers."""
    rows, sides, _ = rings.shape
    a = np.arange((rows - 1) * sides).reshape(rows - 1, sides)
    b = np.roll(a, -1, axis=1)
    triangles = np.stack((a, a + sides, b, b, a + sides, b + sides), axis=-1).reshape(-1, 3)
    points = rings.reshape(-1, 3)
    values = points[triangles]
    outward = values.mean(axis=1) - rings.mean(axis=1)[triangles // sides].mean(axis=1)
    faces = np.cross(values[:, 1] - values[:, 0], values[:, 2] - values[:, 0])
    flip = np.einsum("ij,ij->i", outward, faces) < 0
    triangles[flip] = triangles[flip, ::-1]
    glb.mesh_node(name, [surface(glb, points, triangles, material, colors)])


def body(glb, name, sections, material, sides=32):
    """Loft the nose-to-tail sections (z, center y, horizontal and vertical radii)."""
    sections = np.asarray(sections)
    z = np.sort(np.unique(np.r_[sections[:, 0], np.linspace(sections[0, 0], sections[-1, 0], 64)]))
    center, width, height = [np.interp(z, sections[:, 0], value) for value in sections[:, 1:].T]
    angle = np.arange(sides) * 2 * math.pi / sides
    rings = np.stack((width[:, None] * np.cos(angle), center[:, None] + height[:, None] * np.sin(angle),
                      np.broadcast_to(z[:, None], (len(z), sides))), axis=-1)
    loft(glb, name, rings, material)


def ovoid(glb, name, center, radii, material, mantle=False):
    lat = np.linspace(-math.pi / 2, math.pi / 2, 17)[:, None]
    lon = np.arange(24)[None, :] * 2 * math.pi / 24
    unit = np.stack((np.cos(lat) * np.cos(lon), np.broadcast_to(np.sin(lat), (17, 24)),
                     np.cos(lat) * np.sin(lon)), axis=-1)
    color = None
    if mantle:
        x, y, z = unit.transpose(2, 0, 1)
        ridges = np.maximum(y, 0) * np.cos(16 * x + 1.1 * np.sin(6 * z))**4
        unit[:, :, 1] += .045 * ridges
        color = ((.94 + .06 * y - .12 * ridges)[..., None] * [.46, .115, .064]).reshape(-1, 3)
    loft(glb, name, unit * radii + center, material, color)


def albatross():
    glb = GLB("Universe Scales: dimensioned wandering albatross")
    feather = glb.material("Wing plumage", rough=.88, double_sided=False)
    white = glb.material("White body and tail", (.93, .9, .83, 1), rough=.88, double_sided=False)
    bill = glb.material("Pale pink bill", (.79, .44, .35, 1), rough=.68, double_sided=False)
    eye = glb.material("Eye", (.024, .016, .017, 1), rough=.42, double_sided=False)

    # Crozet adult-male means: shoulder width 0.266 m and 0.88 m girth.
    # Add the interwing rectangle to the two half-wing integrals.
    shoulder, half_span = .266 / 2, ALBATROSS_SPAN / 2
    x = shoulder + (WING_STATIONS[:, 0] - 17) / (228 - 17) * (half_span - shoulder)
    leading, trailing = WING_STATIONS[:, 1:].T
    raw_chord = trailing - leading
    area_in_row_units = 2 * np.sum(np.diff(x) * (raw_chord[:-1] + raw_chord[1:]) / 2)
    area_in_row_units += 2 * shoulder * raw_chord[0]
    row_size = WING_AREA / area_in_row_units
    one_side = np.sort(np.unique(np.r_[x, np.linspace(x[0], x[-1], 91)]))
    station_x = np.r_[-one_side[::-1], 0, one_side]
    front = (np.interp(abs(station_x), x, leading) - 124) * row_size
    chord = np.interp(abs(station_x), x, raw_chord) * row_size
    fraction = np.maximum(0, (abs(station_x) - shoulder) / (half_span - shoulder))
    theta = np.arange(32) * 2 * math.pi / 32
    u = (1 - np.cos(theta)) / 2
    z = front[:, None] + chord[:, None] * u
    # Shallow symmetric foil section, 12% thickness at mid chord. Keep
    # the two wingtip landmarks at the same height and fore-aft position.
    y = .045 + .038 * np.sin(math.pi * fraction[:, None])
    y = y + chord[:, None] * .06 * np.sin(theta)
    y += chord[:, None] * .11 * u * (1 - u)
    dark = np.array([.075, .058, .051])
    pale = np.array([.94, .91, .84])
    upper = np.clip((.43 - fraction[:, None] - .34 * u) / .07, 0, 1)
    lower = np.clip(np.minimum.reduce(np.broadcast_arrays(
        (.92 - fraction[:, None]) / .15, (u - .08) / .13, (.89 - u) / .16)), 0, 1)
    white_amount = np.where(np.sin(theta) > 0, upper, lower)
    colors = dark + white_amount[..., None] * (pale - dark)
    rings = np.stack((np.broadcast_to(station_x[:, None], z.shape), y, z), axis=-1)
    loft(glb, "Spread wings", rings, feather, colors.reshape(-1, 3))

    radius = .88 / (2 * math.pi)
    body(glb, "Head, neck and torso", [
        (-.475, .102, 0, 0), (-.448, .104, .035, .054), (-.406, .098, .067, .073),
        (-.335, .081, .072, .073), (-.268, .049, .062, .065),
        (-.181, .016, .078, .080), (-.09, -.012, .118, .117),
        (.023, -.018, radius, radius), (.119, -.016, .133, .126),
        (.242, -.008, .106, .093), (.362, .006, .072, .065),
        (.475, .023, .041, .033), (.525, .023, 0, 0),
    ], white)
    body(glb, "Wedge tail", [
        (.396, .032, 0, 0), (.428, .031, .049, .023), (.52, .029, .068, .018),
        (.599, .024, .101, .011), (.627, .022, .061, .006), (.650, .021, 0, 0),
    ], white)
    body(glb, "Hooked bill", [
        (-.633, .066, 0, 0), (-.620, .080, .011, .023), (-.592, .086, .019, .022),
        (-.530, .088, .025, .024), (-.483, .093, .029, .025), (-.4634, .095, .034, .027),
        (-.441, .097, 0, 0),
    ], bill)
    for sign, side in ((1, "right"), (-1, "left")):
        ovoid(glb, f"{side} eye", (sign * .063, .126, -.393), (.013, .013, .016), eye)
    return glb


def arm_profile(t):
    return .052 * (1 - t)**1.35 + .011 * (1 - t)


def octopus():
    glb = GLB("Universe Scales: dimensioned giant Pacific octopus")
    skin_color = (.46, .115, .064)
    skin = glb.material("Red-brown skin", (*skin_color, 1), rough=.65, double_sided=False)
    mantle_skin = glb.material("Patterned mantle skin", rough=.68, double_sided=False)
    arms = glb.material("Dorsal and oral arm surfaces", rough=.70, double_sided=False)
    cups = glb.material("Sucker rims and cups", (.71, .41, .28, 1), rough=.70, double_sided=False)
    eye = glb.material("Eyes", (.31, .177, .087, 1), rough=.40, double_sided=False)
    pupil = glb.material("Horizontal pupils", (.015, .008, .009, 1), rough=.32, double_sided=False)
    web_material = glb.material("Thin interarm web", (*skin_color, 1), rough=.70)

    # Fig. 127 gives approximate mantle and head widths of .74 and .50 times DML.
    # The eye line is z=-.09. That line to the posterior tip is one DML.
    mantle_width = .74 * MANTLE_LENGTH
    ovoid(glb, "Mantle", (0, .245, -.09 - MANTLE_LENGTH / 2),
          (mantle_width / 2, .145, MANTLE_LENGTH / 2), mantle_skin, mantle=True)
    ovoid(glb, "Head and arm crown", (0, .153, -.035),
          (.25 * MANTLE_LENGTH, .108, .179), skin)
    for sign, side in ((1, "right"), (-1, "left")):
        ovoid(glb, f"{side} eye", (sign * .119, .211, -.091), (.031, .037, .046), eye)
        ovoid(glb, f"{side} pupil", (sign * .144, .215, -.077), (.009, .011, .024), pupil)

    # I and II are longest, with a small reduction for III and IV. Angle and
    # curvature define an illustrated pose. The two II tips set the x extent.
    arm_directions = [
        (47, 1, .20, .20), (0, 1, .26, 0), (-39, .96, .25, -.23), (-70, .91, .19, .09),
        (-110, .91, .25, .18), (-141, .96, .26, -.07), (180, 1, .20, 0), (133, 1, .19, .13),
    ]
    arm_numbers = ("I right", "II right", "III right", "IV right",
                   "IV left", "III left", "II left", "I left")
    arm_directions = sorted(zip(arm_directions, arm_numbers), key=lambda spec: spec[0][0] % 360)
    start = .09
    theta = np.arange(16) * 2 * math.pi / 16
    t = np.linspace(0, 1, 72)
    rim = np.arange(6) * 2 * math.pi / 6
    sucker_points, sucker_faces = [], []
    webs = []
    for (angle, proportion, web_depth, bend), name in arm_directions:
        direction = np.array([math.cos(math.radians(angle)), 0, math.sin(math.radians(angle))])
        across = np.array([-direction[2], 0, direction[0]])
        length = OCTOPUS_TIP * proportion
        def center(parameters):
            points = (start + (length - start) * parameters[:, None]) * direction
            points += (bend * np.sin(math.pi * parameters) * parameters)[:, None] * across
            points[:, 1] = .056 + .080 * (1 - parameters)**5 + .025 * parameters**5
            return points

        width = arm_profile(t)
        points = center(t)
        rings = points[:, None, :] + width[:, None, None] * np.cos(theta)[None, :, None] * across
        rings[:, :, 1] += .72 * width[:, None] * np.sin(theta)
        variation = (.93 + .07 * np.cos(125 * t[:, None] + 5 * np.cos(theta)))
        ventral = np.clip(-np.sin(theta), 0, 1)
        colors = variation[..., None] * (np.array(skin_color) + ventral[:, None] * [.12, .078, .055])
        loft(glb, f"Arm {name}", rings, arms, colors.reshape(-1, 3))

        # Make all the cups one indexed surface. Two staggered oral rows,
        # with smaller suckers packed more densely toward the tip.
        cup_t = .035 + .938 * (1 - (1 - np.arange(200) / 200)**2.1)
        side = (np.arange(200) % 2 * 2 - 1) * .39
        cup_width = arm_profile(cup_t)
        bases = center(cup_t) + (side * cup_width)[:, None] * across
        bases[:, 1] -= .65 * cup_width
        for base, width in zip(bases, cup_width):
            radius = .255 * width
            out = radius * (np.cos(rim)[:, None] * direction + np.sin(rim)[:, None] * across)
            rim_points = base + out
            rim_points[:, 1] -= radius * .38
            inner = base + out * .57
            inner[:, 1] -= radius * .32
            offset = len(sucker_points)
            sucker_points.extend([*rim_points, *inner, base])
            edges = offset + np.arange(6)
            following = np.roll(edges, -1)
            sucker_faces.extend(zip(edges, following, edges + 6))
            sucker_faces.extend(zip(following, following + 6, edges + 6))
            sucker_faces.extend(zip(edges + 6, following + 6, [offset + 12] * 6))
        webs.append((points, length, web_depth))

    # The arms appear in azimuth order. A thin curved web has its shallow
    # edge between neighboring arms. The narrow distal margins are omitted.
    rows, columns = 17, 33
    blend = np.linspace(0, 1, columns)
    radial = np.linspace(0, 1, rows)[:, None]
    a = np.arange(rows - 1)[:, None] * columns + np.arange(columns - 1)[None, :]
    faces = np.stack((a, a + 1, a + columns, a + 1, a + columns + 1, a + columns), axis=-1)
    for i, (points, length, depth) in enumerate(webs):
        other_points, _, _ = webs[(i + 1) % len(webs)]
        between_arms = (depth * length - start) / (length - start)
        seam_end = .43
        edge_t = seam_end + (between_arms - seam_end) * np.sin(math.pi * blend)**.65
        parameter = radial * edge_t
        side1 = np.stack([np.interp(parameter, t, axis) for axis in points.T], axis=-1)
        side2 = np.stack([np.interp(parameter, t, axis) for axis in other_points.T], axis=-1)
        sheet = side1 * (1 - blend[:, None]) + side2 * blend[:, None]
        sheet[:, :, 1] -= .017 * np.sin(math.pi * blend) * radial
        glb.mesh_node(f"Web sector {i + 1}", [surface(glb, sheet, faces, web_material)])
    glb.mesh_node("Paired sucker rows", [surface(glb, sucker_points, sucker_faces, cups)])
    return glb


def entry(model_id, item, maker, span, source, basis, note, pitch, license_id, **extra):
    cc0 = license_id == "CC0-1.0"
    return maker, {
        "id": model_id, "author": "Universe Scales", "source": source, "basis_url": source,
        "basis_label": basis, "link_label": "Model basis", "license": license_id,
        "license_url": ("https://creativecommons.org/publicdomain/zero/1.0/" if cc0
                        else "https://creativecommons.org/licenses/by/4.0/"),
        "license_files": [f"licenses/{license_id}.txt"],
        "reference": f"content/visualizations/models/sources/{model_id}.md",
        "matches": {"length": [item]}, "geometry": "mesh", "representation": "dimensioned_illustration",
        "presentation": {"reference_size": span, "measure_axis": "x", "yaw": 0, "pitch": pitch},
        "note": note, "processing": {"script": "scripts/build_animal_span_models.py", "model": model_id},
        **extra,
    }


BUILDERS = {
    "measured-wandering-albatross": entry(
        "measured-wandering-albatross", "Wandering Albatross", albatross, ALBATROSS_SPAN, PLANFORM,
        "Witton and Habib wing outline",
        "Dimensioned illustration with a 3.63 m wingspan. The wing outline follows Witton and Habib. "
        "The wing area follows Shaffer and colleagues' species proportions. Body shape, wing thickness "
        "and plumage are approximations.", 53, "CC-BY-4.0",
        author="Universe Scales, after Mark P. Witton and Michael B. Habib", basis_url=MORPHOMETRY),
    "measured-giant-pacific-octopus": entry(
        "measured-giant-pacific-octopus", "Giant Pacific Octopus", octopus, OCTOPUS_SPAN, FAO,
        "FAO species measurements",
        "Dimensioned illustration with a 4.3 m spread between opposite arm tips. Mantle, arms and web "
        "use published species proportions. The spread pose, taper, colors and individual suckers are "
        "illustrative.", 61, "CC0-1.0"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify reproducible GLBs and length calibration.")
    parser.add_argument("models", nargs="*", metavar="MODEL_ID")
    args = parser.parse_args()
    if args.check:
        registry = {entry["id"]: entry
                    for entry in json.loads((MODELS.parent / "models.json").read_text())["models"]}
        catalog = {item["name"]: item["value"]
                   for item in yaml.safe_load((ROOT / "data/length.yaml").read_text())["items"]}
    with tempfile.TemporaryDirectory() as directory:
        for model_id in args.models or BUILDERS:
            maker, metadata = BUILDERS[model_id]
            glb = maker()
            positions = [glb.doc["accessors"][primitive["attributes"]["POSITION"]]
                         for mesh in glb.doc["meshes"] for primitive in mesh["primitives"]]
            actual_span = max(p["max"][0] for p in positions) - min(p["min"][0] for p in positions)
            if not math.isclose(actual_span, metadata["presentation"]["reference_size"], abs_tol=1e-6):
                raise SystemExit(f"{model_id}: X extent {actual_span:g} m does not match the reference")
            path = Path(directory) / f"{model_id}.glb"
            glb.write(path)
            if args.check:
                if path.read_bytes() != (MODELS / path.name).read_bytes():
                    raise SystemExit(f"{model_id}: rebuilt GLB differs")
                stats = inspect_glb(path.read_bytes())
                expected = {**metadata, **stats}
                if any(registry[model_id].get(key) != value for key, value in expected.items()):
                    raise SystemExit(f"{model_id}: registry differs")
                item, = metadata["matches"]["length"]
                if not math.isclose(actual_span, catalog[item], abs_tol=1e-6):
                    raise SystemExit(f"{model_id}: X extent differs from the catalog")
                print(f"{model_id}: GLB, registry and {actual_span:g} m catalog extent verified")
            else:
                entry_path = path.with_suffix(".json")
                entry_path.write_text(json.dumps(metadata))
                register(entry_path, path, "length")


if __name__ == "__main__":
    main()
