#!/usr/bin/env python3
"""Build the two photo-constrained Length insect models in millimetres."""

import argparse
import hashlib
import io
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen

import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import binary_erosion, distance_transform_edt

from geo_glb_common import GLB, USER_AGENT, ear_clip, grid_indices
from register_model import MODELS, register

TITAN_ID = "titan-beetle-morphology"
BIRDWING_ID = "queen-alexandra-birdwing-specimen"
TITAN_LENGTH = 155.0
BIRDWING_SPAN = 260.0
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
TITAN_PAPER = "https://doi.org/10.3390/insects11020120"
BIRD_PHOTO = "https://commons.wikimedia.org/wiki/File:013602433_Ornithoptera_alexandrae_dorsal_female.jpg"
INPUTS = {
    "titan-s1.pdf": (
        "https://mdpi-res.com/d_attachment/insects/insects-11-00120/article_deploy/insects-11-00120-s001.pdf",
        "6f2eab4f5a8113090bc03ec6e0b4e4965defd75997ac94edad28324ca75a24bc",
    ),
    "birdwing-dorsal.jpg": (
        "https://upload.wikimedia.org/wikipedia/commons/7/78/013602433_Ornithoptera_alexandrae_dorsal_female.jpg",
        "088ae4923b9ccd9b91407b65be2332b36c2fd890ed4ee2683d18197b8111c6bf",
    ),
    "birdwing-ventral.jpg": (
        "https://upload.wikimedia.org/wikipedia/commons/1/17/013602433_Ornithoptera_alexandrae_ventral_female.jpg",
        "ae20d44fc920ef682ec8310279fbb823195b5999673f099990f87139c26d8004",
    ),
}

# Silhouette landmarks in Figure S1A native pixels (row, left and right x).
# The last column is illustrative maximum half-depth at that section in mm.
TITAN_PROFILE = [
    (82, 174, 174, 0), (84, 163, 185, 3), (91, 157, 190, 4),
    (102, 157, 194, 6), (116, 150, 198, 8), (130, 150, 201, 8),
    (135, 144, 207, 8), (145, 134, 215, 11), (151, 136, 214, 12),
    (160, 133, 216, 12), (169, 139, 209, 10), (178, 145, 204, 9),
    (185, 126, 217, 11), (199, 122, 224, 12), (220, 118, 229, 13),
    (250, 115, 232, 13), (280, 113, 235, 12), (310, 113, 235, 11),
    (340, 117, 230, 9), (363, 124, 220, 7), (383, 134, 207, 5),
    (399, 145, 193, 3), (409, 156, 180, 2), (413, 167, 167, 0),
]
# Same body in S1B, matched by head, neck, pronotum, elytra root and tail.
TITAN_VENTRAL = [
    (66, 520, 520), (75, 504, 538), (90, 502, 539), (109, 497, 543),
    (125, 499, 548), (131, 490, 557), (140, 481, 559), (150, 480, 561),
    (157, 482, 561), (163, 485, 559), (170, 491, 554), (177, 492, 550),
    (183, 478, 566), (197, 471, 575), (215, 467, 579), (243, 463, 581),
    (272, 461, 580), (301, 462, 579), (332, 465, 575), (355, 471, 569),
    (374, 481, 561), (390, 490, 549), (400, 505, 537), (406, 525, 525),
]
# Dorsal centerlines (x, row, illustrative z in mm, radius in photo pixels).
TITAN_APPENDAGES = {
    "left antenna": [(163,103,1,3.6),(152,102,3,4),(143,96,5,4),(127,94,6,3),(107,85,8,2.5),
                     (77,69,8,1.9),(51,51,7,1.4),(34,38,5,1.1),(26,41,4,.9),(19,63,2,.4)],
    "right antenna": [(188,103,1,3.6),(195,102,3,4),(204,96,5,4),(223,93,6,3),(246,81,7,2.5),
                      (274,64,8,1.8),(301,44,7,1.3),(315,39,6,1),(327,44,4,.8),(337,62,2,.4)],
    "left foreleg": [(143,166,-8,4),(108,164,-7,3.5),(98,156,-7,3),(95,138,-10,2.5),
                      (91,132,-12,2.5),(73,130,-14,5),(57,130,-14,3.6),(41,131,-14,.8)],
    "right foreleg": [(205,166,-8,4),(243,162,-7,3.5),(248,145,-8,3),(257,124,-11,3),
                       (270,119,-14,5),(286,117,-14,4),(307,112,-14,.8)],
    "left midleg": [(132,195,-8,5),(100,195,-6,3.5),(91,206,-8,2.5),(70,232,-12,1.9),
                     (58,241,-14,4.5),(43,246,-14,3.4),(23,250,-14,.7)],
    "right midleg": [(213,194,-8,5),(246,193,-6,3.5),(252,202,-8,2.5),(276,232,-12,1.9),
                      (286,243,-14,4.2),(302,249,-14,3.5),(323,254,-14,.7)],
    "left hindleg": [(124,279,-8,5),(91,287,-6,4),(86,296,-7,3),(94,331,-9,2.6),
                      (93,354,-12,2.4),(84,366,-14,4.4),(71,372,-14,3.5),(50,385,-14,.8)],
    "right hindleg": [(218,275,-8,5),(259,286,-6,4),(263,298,-7,3),(259,329,-9,2.5),
                       (258,354,-12,2.4),(264,366,-14,4.1),(275,376,-14,3.4),(296,386,-14,.8)],
}

# Wing boundaries traced on the 1448 px dorsal photograph. The overlapped
# leading edge of each hindwing ends just under the visible forewing boundary.
BIRD_WINGS = {
    "left forewing": [(696,420),(672,380),(647,328),(610,280),(568,237),(517,195),
        (450,146),(390,110),(328,80),(271,58),(211,42),(167,38),(130,46),(110,58),
        (99,76),(103,107),(114,147),(139,196),(160,222),(173,252),(200,282),
        (220,325),(239,356),(267,388),(298,417),(333,441),(359,449),(417,451),
        (483,447),(558,442),(630,435),(668,444),(696,442)],
    "right forewing": [(714,421),(745,371),(766,328),(809,271),(858,218),(918,169),
        (987,124),(1054,84),(1124,56),(1182,41),(1223,38),(1263,40),(1297,51),
        (1314,66),(1317,80),(1311,108),(1296,145),(1277,182),(1257,211),
        (1240,245),(1210,282),(1196,313),(1176,343),(1148,374),(1114,408),
        (1087,430),(1053,441),(1018,444),(960,444),(894,442),(813,435),(756,435),(714,443)],
    "left hindwing": [(696,430),(676,483),(652,537),(632,586),(606,636),(582,666),
        (562,686),(558,725),(552,763),(539,789),(515,810),(480,818),(444,829),
        (410,827),(371,815),(345,799),(324,772),(308,751),(302,730),(302,690),
        (297,668),(304,634),(320,601),(335,572),(358,545),(379,521),(408,494),
        (449,468),(485,448),(552,436),(624,425)],
    "right hindwing": [(714,431),(783,427),(853,433),(922,447),(972,468),(1012,496),
        (1052,533),(1076,565),(1092,601),(1106,640),(1110,661),(1108,681),(1114,731),
        (1104,754),(1087,776),(1068,798),(1035,815),(995,825),(957,820),(922,816),
        (902,809),(887,792),(874,771),(863,735),(866,696),(861,669),(849,640),
        (835,614),(825,611),(810,631),(789,607),(768,567),(749,520)],
}
# Corresponding features for reprojecting the ventral photograph onto each
# dorsal wing. Differences in pose and perspective require a separate UV fit.
BIRD_WING_LANDMARKS = {
    "left forewing": ([(101,77),(165,39),(347,445),(667,407),(390,110),(568,237)],
                     [(1327,76),(1248,34),(1090,437),(735,405),(1034,104),(845,245)]),
    "right forewing": ([(1316,79),(1221,38),(1034,441),(741,405),(1015,107)],
                      [(65,79),(156,42),(354,453),(661,405),(364,111)]),
    "left hindwing": ([(680,453),(300,665),(434,826),(554,742),(560,686)],
                      [(725,456),(1110,658),(974,823),(852,733),(846,685)]),
    "right hindwing": ([(736,452),(1110,665),(976,823),(865,742),(850,643)],
                       [(658,451),(293,664),(432,820),(546,733),(560,636)]),
}
# The body outlines are photographic. Depth is rounded from the visible
# width as an illustrative cross-section because the archive has no side view.
BIRD_PROFILE = [(340,704,704,0),(345,687,720,2),(355,682,726,3.3),(367,685,724,3),
    (374,689,719,3),(386,681,728,4),(410,674,736,5.7),(443,671,739,6.4),
    (476,676,734,5.6),(500,683,730,4.6),(530,679,735,5.4),(565,678,738,5.9),
    (601,679,739,6),(638,679,738,5.8),(671,681,737,5.4),(699,683,735,4.4),
    (719,689,724,2.6),(731,705,705,0)]
BIRD_VENTRAL = [(344,701,701),(349,686,717),(360,680,723),(371,685,722),
    (378,683,724),(393,676,727),(415,667,732),(449,665,734),
    (480,668,729),(503,676,724),(531,668,728),(566,669,730),
    (603,668,730),(640,669,731),(675,670,729),(701,670,729),
    (720,680,720),(732,703,703)]


def fetch(source_dir, name):
    url, expected = INPUTS[name]
    path = source_dir / name
    data = path.read_bytes() if path.exists() else None
    if data is None:
        with urlopen(Request(url, headers={"User-Agent": USER_AGENT}), timeout=45) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 for {name}")
    if not path.exists():
        path.write_bytes(data)
    return path


def texture(glb, name, image):
    image = image.copy()
    image.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=91, subsampling=0)
    return glb.material(name, rough=.9, texture=glb.texture(buffer.getvalue(), "image/jpeg"),
                        double_sided=False)


def uv(x, row, picture_size):
    return np.stack(((x + .5) / picture_size[0], (row + .5) / picture_size[1]), axis=-1)


def body(glb, dorsal, ventral, scale, origin, pictures, materials):
    """Loft dorsal/ventral half-shells sharing the same anatomical stations."""
    dorsal, ventral = np.asarray(dorsal), np.asarray(ventral)
    rows = np.linspace(dorsal[0, 0], dorsal[-1, 0], 145)
    left, right, depth = PchipInterpolator(dorsal[:, 0], dorsal[:, 1:], axis=0)(rows).T
    back_rows, back_left, back_right = PchipInterpolator(dorsal[:, 0], ventral, axis=0)(rows).T
    sides = []
    for top, picture, material in zip((True, False), pictures, materials):
        angles = np.linspace(0, np.pi, 25)
        width = (right - left) / 2
        fraction = np.cos(angles)[None, :]
        x = (left + right)[:, None] / 2 + width[:, None] * fraction
        y = np.broadcast_to(rows[:, None], x.shape)
        sign = 1 if top else -1
        z = sign * np.maximum(depth, .04)[:, None] * np.sin(angles)[None, :]
        positions = np.stack(((x - origin[0]) * scale, (origin[1] - y) * scale, z), axis=-1)
        normals = sign * np.cross(np.gradient(positions, axis=1), np.gradient(positions, axis=0))
        normals /= np.maximum(np.linalg.norm(normals, axis=-1, keepdims=True), 1e-12)
        # Pull the UVs slightly inside the silhouette so the white backdrop cannot bleed in.
        if top:
            u = (left + right)[:, None] / 2 + np.maximum(width - 2, 0)[:, None] * fraction
            v = y
        else:
            back_width = (back_right - back_left) / 2
            u = (back_left + back_right)[:, None] / 2 - np.maximum(back_width - 2, 0)[:, None] * fraction
            v = np.broadcast_to(back_rows[:, None], x.shape)
        indices = grid_indices(*x.shape).reshape(-1, 3)
        if top:
            indices = indices[:, ::-1]
        sides.append(glb.primitive(positions.reshape(-1, 3), indices.ravel(), material,
                                   normals=normals.reshape(-1, 3), uvs=uv(u, v, picture.size).reshape(-1, 2)))
    glb.mesh_node("Body, photograph-constrained outline", sides)


def appendages(glb, paths, scale, origin, picture):
    material = glb.material("Appendage colors sampled from the dorsal photograph", rough=.85,
                            double_sided=False)
    rgb = np.asarray(picture) / 255
    for name, points in paths.items():
        xy = np.asarray(points)[:, :2]
        stations = np.r_[0., np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))]
        sample = np.unique(np.r_[stations, np.linspace(0., stations[-1], 48)])
        x, row, depth, radius = PchipInterpolator(stations, points, axis=0)(sample).T
        axis = np.stack(((x - origin[0]) * scale, (origin[1] - row) * scale, depth), axis=-1)
        tangent = np.gradient(axis, axis=0)
        tangent /= np.linalg.norm(tangent, axis=-1, keepdims=True)
        tangent_side = np.stack((-tangent[:, 1], tangent[:, 0], np.zeros(len(x))), axis=-1)
        tangent_side /= np.linalg.norm(tangent_side, axis=-1, keepdims=True)
        tangent_up = np.cross(tangent, tangent_side)
        angles = np.linspace(0, 2*np.pi, 9)
        normals = (np.cos(angles)[None, :, None] * tangent_side[:, None, :] +
                   np.sin(angles)[None, :, None] * tangent_up[:, None, :])
        position = axis[:, None, :] + (scale * radius)[:, None, None] * normals
        pixels = rgb[np.rint(row).astype(int), np.rint(x).astype(int)]
        # Where a subpixel edge crosses the white backdrop use adjacent cuticle color.
        pixels[pixels.min(axis=1) > .48] = (.25, .17, .10)
        colors = np.repeat((pixels ** 2.2)[:, None, :], len(angles), axis=1)
        indices = grid_indices(len(x), len(angles)).reshape(-1, 3)[:, ::-1].ravel()
        glb.mesh_node(name, [glb.primitive(position.reshape(-1, 3), indices, material,
            normals=normals.reshape(-1, 3), colors=colors.reshape(-1, 3), rgba8=True)])


def build_titan(source_dir, path):
    pdf = fetch(source_dir, "titan-s1.pdf")
    with TemporaryDirectory() as tmp:
        prefix = Path(tmp) / "plate"
        subprocess.run(["pdfimages", "-j", str(pdf), str(prefix)], check=True)
        with Image.open(f"{prefix}-000.jpg") as plate:
            # Both projections share the original JPEG coordinate system.
            photo = plate.convert("RGB").crop((0, 0, 700, 430))
    glb = GLB("Universe Scales specimen insect builder")
    material = texture(glb, "Kodrik et al., Figure S1 A and B", photo)
    scale = TITAN_LENGTH / (TITAN_PROFILE[-1][0] - TITAN_PROFILE[0][0])
    origin = (174, 247.5)
    body(glb, TITAN_PROFILE, TITAN_VENTRAL, scale, origin, (photo, photo), (material, material))
    appendages(glb, TITAN_APPENDAGES, scale, origin, photo)
    glb.write(path)


def birdwing_photo(path):
    with Image.open(path) as photo:
        return photo.convert("RGB").resize((1448, 965), Image.Resampling.LANCZOS).crop((0, 0, 1448, 845))


def pad_ventral_wing_edges(image):
    """Extend wing colors past the photographed edge to cover small UV misalignments."""
    pixels = np.asarray(image).copy()
    rgb = pixels.astype(int)
    cuticle = binary_erosion((rgb[:, :, 0] - rgb[:, :, 2] > 15) & (rgb[:, :, 2] < 125))
    cuticle[:520, 646:750] = True  # Keep dark head and thorax pixels for the body UVs.
    nearest = distance_transform_edt(~cuticle, return_distances=False, return_indices=True)
    return Image.fromarray(pixels[tuple(nearest)])


def build_birdwing(source_dir, path):
    dorsal = birdwing_photo(fetch(source_dir, "birdwing-dorsal.jpg"))
    ventral = pad_ventral_wing_edges(birdwing_photo(fetch(source_dir, "birdwing-ventral.jpg")))
    glb = GLB("Universe Scales specimen insect builder")
    materials = [texture(glb, f"NHMUK013602433, {view} view", image)
                 for view, image in zip(("dorsal", "ventral"), (dorsal, ventral))]
    all_x = [x for wing in BIRD_WINGS.values() for x, _ in wing]
    scale = BIRDWING_SPAN / (max(all_x) - min(all_x))
    origin = (706, 433)
    for name, outline in BIRD_WINGS.items():
        points = np.array(outline)
        x, row = points.T
        z = .3 if "forewing" in name else -.3
        positions = np.stack(((x - origin[0]) * scale, (origin[1] - row) * scale, np.full_like(x, z, dtype=float)), axis=-1)
        indices = np.array(ear_clip(outline))
        if len(indices) != len(outline) - 2:
            raise ValueError(f"Could not triangulate {name}")
        dorsal_marks, ventral_marks = BIRD_WING_LANDMARKS[name]
        projection = np.linalg.lstsq(np.c_[dorsal_marks, np.ones(len(dorsal_marks))], ventral_marks, rcond=None)[0]
        u, v = (np.c_[points, np.ones(len(points))] @ projection).T
        front = np.tile([0, 0, 1], (len(x), 1))
        glb.mesh_node(name, [
            glb.primitive(positions, indices[:, ::-1].ravel(), materials[0], normals=front,
                          uvs=uv(x, row, dorsal.size)),
            glb.primitive(positions, indices.ravel(), materials[1], normals=-front,
                          uvs=uv(u, v, ventral.size)),
        ])
    body(glb, BIRD_PROFILE, BIRD_VENTRAL, scale, origin, (dorsal, ventral), materials)
    appendages(glb, {
        "left antenna": [(695,349,1.5,2.6),(678,332,2,1.7),(658,310,2.3,1.6),
                         (631,286,2.7,1.5),(601,263,2.8,1.3),(580,248,3,1)],
        "right antenna": [(714,350,1.5,2.6),(741,324,2,1.8),(773,294,2.7,1.5),
                          (809,264,3,1.4),(840,235,3.2,1.4),(861,211,3.4,1.2)],
    }, scale, origin, dorsal)
    glb.write(path)


def entry(model_id, name, source, author, note, calibration, presentation, inputs):
    source_notes = f"sources/{model_id}.md"
    return {"id": model_id, "matches": {"length": [name]}, "source": source, "author": author,
            "license": "CC-BY-4.0", "license_url": LICENSE,
            "license_files": ["licenses/CC-BY-4.0.txt", source_notes],
            "reference": f"content/visualizations/models/{source_notes}",
            "representation": "measured_reconstruction", "note": note, "calibration": calibration,
            "presentation": presentation,
            "processing": {"script": "scripts/build_specimen_insect_models.py",
                           "inputs": [{"url": INPUTS[key][0], "sha256": INPUTS[key][1]} for key in inputs]}}


def model_entries():
    return [
        (build_titan, entry(TITAN_ID, "Titan Beetle", TITAN_PAPER, "Kodrík et al. (2020), Figure S1",
            "Reconstruction of a measured 155 mm male from published specimen photographs. The length runs from the jaws to the wing-cover tips. Body depth and leg pose are approximate.",
            "155 mm along the body axis of the photographed male in Kodrík et al. (2020), sections 2.1 and 3.1",
            {"reference_size": TITAN_LENGTH, "measure_axis": "y", "yaw": -8, "pitch": 11, "roll": -7},
            ["titan-s1.pdf"])),
        (build_birdwing, entry(BIRDWING_ID, "Queen Alexandra's Birdwing", BIRD_PHOTO,
            "Peter Wing and the Trustees of the Natural History Museum, London",
            "Upper and lower photographs of a preserved female supply the wing outlines and colors. Its proportions are uniformly enlarged to show a 260 mm wingspan reported for the species. Body depth and wing separation are illustrative.",
            "260 mm forewing tip to forewing tip, using the female wingspan reported by Ackery (1997)",
            {"reference_size": BIRDWING_SPAN, "measure_axis": "x", "yaw": 0, "pitch": 9, "roll": 0},
            ["birdwing-dorsal.jpg", "birdwing-ventral.jpg"])),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True, type=Path, help="Download/cache the pinned originals here")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--register", action="store_true", help="Build and register both models")
    action.add_argument("--check", action="store_true", help="Rebuild and compare with both committed GLBs")
    args = parser.parse_args()
    args.source_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        for build, metadata in model_entries():
            model_id = metadata["id"]
            glb = Path(tmp) / f"{model_id}.glb"
            build(args.source_dir, glb)
            if args.check:
                if glb.read_bytes() != (MODELS / glb.name).read_bytes():
                    raise SystemExit(f"{model_id}: rebuilt GLB differs")
                print(f"{model_id}: byte-for-byte rebuild passed")
            else:
                entry_path = Path(tmp) / f"{model_id}.json"
                entry_path.write_text(json.dumps(metadata))
                register(entry_path, glb, "length")


if __name__ == "__main__":
    main()
