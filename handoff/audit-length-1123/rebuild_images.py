#!/usr/bin/env python3
"""Build the credited Length image pairs and verify the pinned external image inputs."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
import json
from math import cos, exp, pi, radians, sin
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from render_glb_preview import read_glb, render, triangles

IMAGES = ROOT / 'images'
CREDITS = IMAGES / 'credits' / 'length.json'
SOURCES = ROOT / 'content' / 'visualizations' / 'models' / 'sources'
WIDTH, HEIGHT = 1200, 760
BG, PANEL = '#101d30', '#162842'
WHITE, MUTED, GRID = '#f4f7ff', '#b9cce4', '#41617e'
GOLD, AQUA, ROSE = '#ffc981', '#76e1e4', '#f6a9be'
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'


def put(draw, point, content, size, color=WHITE, anchor='lt'):
    draw.text(point, content.replace('–', '-'), font=ImageFont.load_default(size=size), fill=color, anchor=anchor)


def panel(title, subtitle, footer='Schematic illustration'):
    image = Image.new('RGB', (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    put(draw, (65, 62), title, 61 if len(title) < 29 else 52)
    put(draw, (67, 141), subtitle, 35, MUTED)
    draw.line((67, 202, 1133, 202), fill=GRID, width=2)
    put(draw, (67, 692), footer, 29, MUTED)
    return image, draw


def dot(draw, point, radius, fill, outline=None):
    x, y = point
    draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill, outline, width=4)


def span(draw, left, right, y, caption, color=AQUA):
    draw.line((left, y, right, y), fill=color, width=4)
    for x in (left, right):
        draw.line((x, y-14, x, y+14), fill=color, width=4)
    put(draw, ((left+right)/2, y+23), caption, 45, color, 'mt')


def sphere(draw, x, y, r, tint):
    # Concentric shading indicates the shape of the drawn sphere only.
    base = np.asarray(tint)
    for n in range(r, 0, -2):
        fraction = n/r
        color = tuple(np.clip(base*(1.12-.43*fraction**2), 0, 255).astype(int))
        inset = (r-n)*.22
        dot(draw, (x-inset, y-inset), n, color)


def tiny_length(key, title, basis, amount, note, cloud=False, radial=False):
    image, draw = panel(title, basis, note)
    left, right, y = 305, 895, 538
    if cloud:
        for r in range(130, 0, -2):
            weight = max(0.0, 1-r/130)**1.2
            color = tuple(round(a+(b-a)*weight) for a, b in zip((16,29,48),(115,218,229)))
            dot(draw, (600, 381), r, color)
    else:
        draw.line((310, 384, 890, 384), fill=GRID, width=3)
        for x in range(340, 890, 65):
            draw.line((x, 368, x, 400), fill=MUTED if x == 600 else GRID, width=3)
        dot(draw, (600, 384), 12, GOLD)
    if radial:
        left, right = 600, 715
        draw.line((right, 383, right, y), fill=GRID, width=2)
    span(draw, left, right, y, amount)
    return key, image


def distance(key, title, subtitle, label, first, last, source_note, color=GOLD, offset=0):
    image, draw = panel(title, subtitle, source_note)
    x1, x2, y = 185, 1015, 398
    draw.line((x1, y, x2, y), fill=GRID, width=3)
    for x in range(x1+83, x2, 83):
        draw.line((x, y-11, x, y+11), fill=GRID, width=2)
    sphere(draw, x1, y, 48, (102, 167, 209))
    sphere(draw, x2, y, 19 if not offset else 37, (219, 185, 150))
    put(draw, (x1, 284), first, 39, WHITE, 'mt')
    put(draw, (x2, 284), last, 39, WHITE, 'mt')
    span(draw, x1, x2, 540, label, color)
    return key, image


def solar_boundary(key, title, subtitle, outer, inner_label, outer_label, scale_label, footer):
    image, draw = panel(title, subtitle, footer)
    x, y, r = 407, 432, 170
    draw.ellipse((x-r,y-r,x+r,y+r), fill=PANEL, outline=AQUA, width=5)
    dot(draw, (x,y), 13, GOLD)
    if outer:
        dot(draw, (x,y), int(r*outer), None, GRID)
    draw.line((x+131, y-109, 663, y-109), fill=AQUA, width=4)
    put(draw, (687, 303), outer_label, 38, AQUA)
    put(draw, (688, 374), inner_label, 35, MUTED)
    put(draw, (688, 480), scale_label, 53, GOLD)
    return key, image


def molecular_diagrams(cache):
    image, d = panel('Water molecule', 'Bond geometry and effective diameter',
                     'NIST gas-phase geometry. Outer span is a liquid-water model value.')
    center = np.array([600, 430])
    endpoints = [center + 120*np.array([sign*sin(radians(52.25)), -cos(radians(52.25))]) for sign in (-1,1)]
    for point in endpoints:
        d.line((*center, *point), fill=MUTED, width=20)
        dot(d, point, 43, '#dcefff')
        put(d, tuple(point), 'H', 40, BG, 'mm')
    dot(d, center, 65, ROSE)
    put(d, tuple(center), 'O', 50, BG, 'mm')
    put(d, (600, 278), '104.5°', 38, AQUA, 'mt')
    span(d, 428, 772, 548, '2.75 Å effective diameter')
    yield 'water_molecule', image

    data = (cache / 'glucose_coordinates').read_text().splitlines()
    atom_count, bond_count = int(data[3][:3]), int(data[3][3:6])
    atoms = [row.split() for row in data[4:4+atom_count]]
    bonds = [(int(row[:3])-1,int(row[3:6])-1) for row in data[4+atom_count:4+atom_count+bond_count]]
    points = np.asarray([row[:3] for row in atoms], float)
    _, _, view = np.linalg.svd(points-points.mean(axis=0))
    projected = (points-points.mean(axis=0)) @ view[:2].T*67 + [600,414]
    image, d = panel('Glucose molecule', 'One alpha-D-glucopyranose conformer',
                     'PubChem CID 79025. Atom colors and drawn radii are schematic.')
    for a, b in bonds:
        d.line((*projected[a], *projected[b]), fill=MUTED, width=11)
    for point, row in zip(projected, atoms):
        color, size = {'H': (WHITE, 13), 'C': (AQUA, 25), 'O': (ROSE, 25)}[row[3]]
        dot(d, point, size, color, BG)
    span(d, 305, 895, 580, 'About 1 nm')
    yield 'glucose_molecule', image

    pdb = (cache / 'myoglobin_coordinates').read_text().splitlines()
    points = np.array([[float(row[i:i+8]) for i in (30,38,46)] for row in pdb
                       if row.startswith('ATOM  ') and row[12:16].strip() == 'CA'])
    _, _, view = np.linalg.svd(points-points.mean(axis=0))
    projected = (points-points.mean(axis=0)) @ view[:2].T
    projected = projected*np.min([570,315]/np.ptp(projected, axis=0)) + [600,406]
    image, d = panel('A small protein', 'Sperm whale myoglobin', 'PDB 1MBN. Line follows the folded chain in projection.')
    for index, (first, second) in enumerate(zip(projected, projected[1:])):
        t=index/len(projected)
        color=(int(108+132*t),int(218-52*t),int(231-63*t))
        d.line((*first,*second),fill=color,width=9)
    span(d, 305, 895, 585, 'About 5 nm')
    yield 'protein_small', image

    image, d = panel('DNA helix width', 'Diameter across B-form DNA', 'Schematic projection of one double helix.')
    phase = np.linspace(0, 4*pi, 340)
    x = np.linspace(270, 930, len(phase))
    top = 402+116*np.cos(phase)
    bottom = 402-116*np.cos(phase)
    for i in range(0, len(x), 14):
        d.line((x[i], top[i], x[i], bottom[i]), fill=GRID, width=5)
    for y, color in [(top, AQUA),(bottom, ROSE)]:
        d.line(list(zip(x,y)),fill=color,width=10)
    for yy in (286,518):
        d.line((220,yy,270,yy),fill=GOLD,width=3)
    d.line((220,286,220,518),fill=GOLD,width=3)
    put(d,(190,402),'2 nm',48,GOLD,'rm')
    yield 'dna_helix_width', image


def model_image(filename, expected, title, subtitle, footer, yaw, elevation):
    path = SOURCES.parent / filename
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'The pinned model has changed: {filename}')
    document, binary = read_glb(path)
    parts = triangles(document, binary, 35_000, set())
    image, _ = panel(title, subtitle, footer)
    with TemporaryDirectory() as directory:
        preview = Path(directory) / 'preview.png'
        render(parts, preview, yaw, elevation, width=670, height=450)
        with Image.open(preview) as view:
            image.paste(view, (265, 222))
    return image


def hydrogen_atom():
    image, draw = panel('Hydrogen atom', 'Ground-state electron probability density',
                        'Brightness represents density. The ruler spans twice the Bohr radius.')
    center, radius = (600, 393), 54
    for r in range(165, 0, -1):
        weight = exp(-2 * r / radius)
        color = tuple(round(a + (b - a) * weight) for a, b in zip((16, 29, 48), (152, 242, 245)))
        dot(draw, center, r, color)
    for x in (center[0] - radius, center[0] + radius):
        draw.line((x, center[1], x, 570), fill=GRID, width=2)
    span(draw, center[0] - radius, center[0] + radius, 570, 'About 106 pm')
    return 'hydrogen_atom', image


def building_heights():
    image, draw = panel('Burj Khalifa', 'Height to the architectural top',
                        'Bars use the same vertical scale and show height above the base.')
    baseline = 617
    draw.line((185, baseline, 1015, baseline), fill=GRID, width=4)
    for x, height, name, color in ((390, 828, 'Burj Khalifa', AQUA),
                                    (810, 330, 'Eiffel Tower', GOLD)):
        top = baseline - round(height * 0.38)
        draw.rounded_rectangle((x - 31, top, x + 31, baseline), radius=9, fill=color)
        put(draw, (x, top - 18), f'{height} m', 47, color, 'mb')
        put(draw, (x, baseline + 19), name, 32, WHITE, 'mt')
    return 'burj_khalifa', image


def field_and_hair():
    image, d = panel('Football field', 'NFL goal line to goal line', 'Plan view. Each end zone adds 10 yards.')
    left, right, top, bottom = 112, 1088, 245, 535
    step = (right-left)/12
    d.rectangle((left,top,right,bottom),fill='#256756',outline=WHITE,width=4)
    for i in range(1,12):
        x=left+i*step
        d.line((x,top,x,bottom),fill=GOLD if i in (1,11) else '#87bfad',width=5 if i in (1,11) else 2)
    put(d,(600,393),'100 yards',63,WHITE,'mm')
    span(d,left+step,right-step,577,'91.44 m')
    yield 'football_field', image

    image, d = panel('Human hair', 'Diameter of a thick scalp hair shaft',
                     'Schematic cross-section. A real shaft may be oval or asymmetric.')
    for radius in range(156,0,-2):
        t=radius/156
        color=(int(197-79*t),int(133-55*t),int(86-41*t))
        dot(d,(600,395),radius,color)
    draw_center=(577,389)
    dot(d,draw_center,34,'#734534')
    span(d,444,756,570,'About 100 µm')
    yield 'human_hair', image

    image, d = panel('Human height', 'Standing stature from floor to crown',
                     'Reference adult height. Illustration shows a generic standing posture.')
    center=570
    d.line((335,600,842,600),fill=GRID,width=4)
    d.rounded_rectangle((center-37,321,center+37,454),38, fill='#4f93af')
    dot(d,(center,278),35,AQUA)
    for sign in (-1,1):
        d.line((center+sign*27,346,center+sign*83,452),fill='#4f93af',width=24)
        d.line((center+sign*20,425,center+sign*32,591),fill='#4f93af',width=29)
    d.line((783,243,783,600),fill=AQUA,width=4)
    for y in (243,600):
        d.line((center+42,y,799,y),fill=AQUA,width=3)
    put(d,(829,408),'1.70 m',53,GOLD,'lm')
    yield 'human_height', image


def map_project(rings, bounds):
    points=np.concatenate(rings)
    midpoint=points.mean(axis=0)
    factor=np.array([cos(radians(midpoint[1])),1])
    west, south, east, north = bounds
    size = np.array([east-west, north-south])*factor
    scale = min(925/size[0],380/size[1])
    origin=np.array([(west+east)/2, (south+north)/2])
    return lambda coords: list(map(tuple, (np.asarray(coords)-origin)*factor*[scale,-scale]+[600,449]))


def route_maps():
    with (ROOT/'content/visualizations/area-sources/manhattan.geojson').open() as f:
        geometry = json.load(f)['features'][0]['geometry']
    polygons = [geometry['coordinates']] if geometry['type'] == 'Polygon' else geometry['coordinates']
    island = np.asarray(max((p[0] for p in polygons), key=len))
    image, d = panel('Manhattan Island', 'The island from south to north',
                     'Land outline from Census boundary and water files.')
    ex = island.max(axis=0)+.018
    lo = island.min(axis=0)-.018
    xy = map_project([island], (*lo,*ex))(island)
    d.polygon(xy, fill='#36898b', outline=AQUA, width=3)
    north, south = min(xy,key=lambda p:p[1]), max(xy,key=lambda p:p[1])
    for point, caption, delta in [(north,'Inwood',(55,6)), (south,'The Battery',(-60,-5))]:
        dot(d,point,8,GOLD)
        put(d,(point[0]+delta[0],point[1]+delta[1]),caption,31,MUTED,'lm' if delta[0]>0 else 'rm')
    put(d,(859,458),'21.6 km',54,GOLD,'mt')
    yield 'manhattan_island', image

    land=json.loads((ROOT/'content/visualizations/land.geojson').read_text())
    routes=json.loads((SOURCES/'routes/contiguous-us-great-circle.geojson').read_text())
    route=routes['features'][0]['geometry']['coordinates']
    bounds=(-128,23,-65,51)
    image,d=panel('Contiguous U.S. span','Sampled land-only great-circle path',
                  'Natural Earth outline. The map uses an equirectangular projection.')
    project=map_project([np.asarray(route)],bounds)
    layer=Image.new('RGB',(WIDTH,460),BG)
    land_draw=ImageDraw.Draw(layer)
    for feature in land['features']:
        geo=feature['geometry']
        parts=[geo['coordinates']] if geo['type']=='Polygon' else geo['coordinates']
        for part in parts:
            points=np.asarray(part[0])
            if points[:,0].min()<=bounds[2] and points[:,0].max()>=bounds[0] and points[:,1].min()<=bounds[3] and points[:,1].max()>=bounds[1]:
                land_draw.polygon([(x,y-207) for x,y in project(points)],fill='#2d5364')
                for hole in part[1:]:
                    land_draw.polygon([(x,y-207) for x,y in project(hole)],fill=BG)
    image.paste(layer.crop((0,0,WIDTH,447)), (0,207))
    xy=project(route)
    d.line(xy,fill=AQUA,width=8)
    for point, label in [(xy[0],'Florida'),(xy[-1],'Washington')]:
        dot(d,point,12,GOLD)
        put(d,(point[0],point[1]-24),label,34,WHITE,'mb')
    put(d,(320,550),'About 4,417 km',52,GOLD,'mt')
    yield 'contiguous_us_longest_distance', image


def sloan():
    image,d=panel('Sloan Great Wall','Galaxies in a Sloan Digital Sky Survey slice',
                  'SDSS DR17 sky slice. The view includes galaxies around the wall.')
    with (SOURCES/'catalogs/sdss-dr17-sloan-window.csv').open() as f:
        next(f)
        coords=np.array([[float(x['ra']),float(x['z'])] for x in csv.DictReader(f)])
    mins=coords.min(axis=0)
    positions=(coords-mins)/np.ptp(coords,axis=0)*[965,-327]+[118,576]
    for x,y in positions:
        dot(d,(x,y),1.3,'#88bbc8')
    put(d,(600,613),'About 450 Mpc along the wall',38,GOLD,'mt')
    return 'sloan_great_wall', image


def optical_pitch():
    image,d=panel('Blu-ray track pitch','Adjacent turns of the data spiral',
                  'Flattened track illustration. The horizontal pit pattern is schematic.')
    for index,y in enumerate((297,407,517)):
        d.line((196,y,996,y),fill=GRID,width=3)
        for left,right in [(217,302),(342,468),(518,556),(601,733),(790,899),(942,972)]:
            offset=(index-1)*14
            d.rounded_rectangle((left+offset,y-17,right+offset,y+17),17,fill=GOLD if index==1 else AQUA)
    d.line((1063,407,1063,517),fill=WHITE,width=4)
    for y in (407,517):
        d.line((1044,y,1082,y),fill=WHITE,width=4)
    put(d,(601,598),'320 nm center to center',47,AQUA,'mt')
    return 'blu_ray_track_pitch', image


def cast_and_layers():
    image, d = panel('Graphene layer spacing', 'Successive sheets of carbon in graphite',
                     'Schematic cross-section. The sheets are offset in an AB stack.')
    for index, y in enumerate((300,430,560)):
        start=225+index%2*42
        d.line((start,y,870+index%2*42,y),fill=GRID,width=7)
        for x in range(start,871+index%2*42,52):
            dot(d,(x,y),13,GOLD if index%2 else AQUA)
    d.line((962,300,962,430),fill=WHITE,width=4)
    for y in (300,430):
        d.line((943,y,981,y),fill=WHITE,width=4)
    put(d,(978,365),'0.335 nm',40,WHITE,'lm')
    yield 'graphene_layer_spacing', image

    image, d = panel('Domestic cat length','Body from nose to tail base',
                     'Body landmarks shown schematically. Adult cat size varies.')
    d.ellipse((305,343,797,510),fill='#4f93af')
    d.ellipse((210,321,355,453),fill='#4f93af')
    d.polygon([(224,348),(252,280),(280,330),(302,279),(325,353)],fill='#4f93af')
    for x in (360,437,680,751):
        d.rounded_rectangle((x,444,x+37,557),14,fill='#4f93af')
    d.line([(785,393),(871,391),(946,357),(995,302)],fill='#4f93af',width=27)
    span(d,212,789,586,'About 46 cm')
    yield 'cat_length', image


def galaxy_neighborhoods():
    image,d=panel('Local Group','The Milky Way and nearby galaxies',
                  'Schematic with selected members. The overall boundary is diffuse.')
    d.ellipse((156,253,1044,535),outline=GRID,width=4)
    for point,caption,color,r in [
        ((327,389),'Milky Way',AQUA,28),((688,346),'Andromeda',GOLD,34),((838,447),'Triangulum',ROSE,15)
    ]:
        dot(d,point,r,color)
        put(d,(point[0],point[1]+44),caption,36,WHITE,'mt')
    span(d,156,1044,568,'About 10 million light-years')
    yield 'local_group',image

    image,d=panel('Virgo Supercluster','A neighborhood of galaxy groups',
                  'Schematic inventory scale. The outlined region has an irregular boundary.')
    d.ellipse((160,265,1050,533),outline=GRID,width=4)
    for point,caption,color in [((315,407),'Local Group',AQUA),((853,383),'Virgo Cluster',GOLD)]:
        dot(d,point,21,color)
        put(d,(point[0],point[1]+38),caption,35,WHITE,'mt')
    span(d,160,1050,568,'About 100 million light-years')
    yield 'virgo_supercluster',image

    image,d=panel('Laniakea Supercluster','A basin inferred from galaxy motions',
                  'Conceptual flow diagram. The arrows illustrate a velocity basin.')
    boundary=[(247,401),(350,296),(512,279),(649,316),(798,280),(976,404),(806,487),(674,497),(548,523),(409,490)]
    d.polygon(boundary, fill=PANEL, outline=GRID, width=4)
    attractor=(623,395)
    for x,y in [(299,405),(380,337),(488,314),(494,473),(684,462),(805,441),(882,382),(784,327)]:
        stop=(.6*x+.4*attractor[0],.6*y+.4*attractor[1])
        d.line((x,y,*stop),fill=AQUA,width=4)
        v=np.asarray(stop)-[x,y]
        v=v/np.linalg.norm(v)*14
        normal=np.array([-v[1],v[0]])*.5
        d.polygon([stop,tuple(stop-v+normal),tuple(stop-v-normal)],fill=AQUA)
    dot(d,attractor,12,GOLD)
    span(d,247,976,568,'About 160 Mpc across')
    yield 'laniakea_supercluster',image


def horizons():
    image,d=panel('Observable universe','A horizon centered on the observer',
                  'Present-epoch comoving distance. Schematic, with no pictured outer surface.')
    center=(600,403)
    dot(d,center,157,PANEL,GRID)
    dot(d,center,12,WHITE)
    d.line((*center,757,403),fill=AQUA,width=4)
    put(d,(600,451),'Observer',35,MUTED,'mt')
    put(d,(801,379),'About 46.5 billion',35,AQUA)
    put(d,(801,426),'light-years to horizon',35,AQUA)
    span(d,443,757,558,'About 93 billion light-years across')
    yield 'observable_universe',image

    image,d=panel('Lituya Bay megatsunami','Highest reported run-up above sea level',
                  'Schematic section. USGS mapped the upper limit of forest damage in 1958.')
    d.polygon([(157,571),(319,552),(486,500),(617,407),(774,309),(953,275),(1046,571)],fill='#345a66')
    d.line([(157,571),(319,552),(486,500),(617,407),(774,309),(953,275)],fill=MUTED,width=5)
    d.line((150,560,365,560),fill=AQUA,width=5)
    dot(d,(774,309),12,GOLD)
    d.line((774,309,1025,309),fill=GOLD,width=4)
    d.line((374,560,1025,560),fill=GRID,width=3)
    d.line((1025,309,1025,560),fill=GOLD,width=4)
    put(d,(844,396),'524 m',57,GOLD)
    put(d,(270,622),'Sea level',36,AQUA,'mt')
    yield 'lituya_bay_megatsunami',image


DIAGRAMS = {
    'actin_filament': ('https://www.rcsb.org/structure/6BNO', 'Projection of the experimental bare actin filament'),
    'hydrogen_atom': ('https://physics.nist.gov/cgi-bin/cuu/Value?bohrrada0', 'Ground-state hydrogen with a two-Bohr-radius ruler'),
    'neuron': ('https://neuromorpho.org/neuron_info.jsp?neuron_name=BC140212B_21', 'Projection of a traced rat cortical neuron'),
    'burj_khalifa': ('https://newsletter.ctbuh.org/eblast/BurjKhalifa/BurjKhalifaHeight.html',
                     'Architectural height of Burj Khalifa and height of the Eiffel Tower'),
    'planck_length': ('https://physics.nist.gov/cgi-bin/cuu/Value?plkl', 'The Planck length from 2022 CODATA'),
    'quark': ('https://arxiv.org/abs/1604.01280', 'HERA upper limit on effective quark radius'),
    'proton_radius': ('https://physics.nist.gov/cuu/Constants/Table/allascii.txt', 'Proton rms charge radius'),
    'electron': ('https://physics.nist.gov/cgi-bin/cuu/Value?re', 'Classical electron radius'),
    'atomic_nucleus': ('https://doi.org/10.1016/j.adt.2011.12.006', 'Effective charge diameter for iron-56'),
    'water_molecule': ('https://cccbdb.nist.gov/expgeom2x.asp?casno=7732185', 'Water molecule geometry and effective diameter'),
    'glucose_molecule': ('https://pubchem.ncbi.nlm.nih.gov/compound/79025', 'Glucose conformer projection'),
    'protein_small': ('https://www.rcsb.org/structure/1MBN', 'Myoglobin chain projection'),
    'dna_helix_width': ('https://www.nature.com/articles/171737a0', 'B-form DNA helix width'),
    'football_field': ('https://operations.nfl.com/the-rules/nfl-rulebook/', 'Goal-line-to-goal-line NFL field plan'),
    'human_hair': ('https://doi.org/10.1111/jmi.13365', 'Hair shaft cross-section'),
    'human_height': ('https://www.cdc.gov/nchs/data/series/sr_03/sr03-050.pdf', 'Adult standing height landmarks'),
    'cat_length': ('https://www.govinfo.gov/content/pkg/GOVPUB-A101-PURL-gpo173402/pdf/GOVPUB-A101-PURL-gpo173402.pdf', 'Domestic cat nose-to-tail-base length'),
    'manhattan_island': ('https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html', 'Census Manhattan land outline'),
    'contiguous_us_longest_distance': ('https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/', 'Contiguous U.S. from Florida to Washington'),
    'sloan_great_wall': ('https://arxiv.org/html/astro-ph/0310571v2', 'SDSS DR17 slice in the direction of the Sloan Great Wall'),
    'local_group': ('https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html', 'Approximate span of the Local Group'),
    'virgo_supercluster': ('https://imagine.gsfc.nasa.gov/features/cosmic/local_supercluster_info.html', 'Approximate span of the Virgo Supercluster'),
    'laniakea_supercluster': ('https://doi.org/10.1038/nature13674', 'Conceptual galaxy-velocity basin'),
    'observable_universe': ('https://doi.org/10.1071/AS03040', 'Present-epoch particle-horizon distance'),
    'lituya_bay_megatsunami': ('https://pubs.usgs.gov/publication/pp354C', 'Highest run-up reported in Lituya Bay'),
    'heliosphere': ('https://science.nasa.gov/mission/voyager/interstellar-mission/', 'Scale derived from the Voyager heliopause crossings'),
    'oort_cloud': ('https://science.nasa.gov/solar-system/oort-cloud/facts/', 'Upper outer-radius estimate for the Oort Cloud'),
    'blu_ray_track_pitch': ('https://dl.ndl.go.jp/view/prepareDownload?contentNo=1&itemId=info%3Andljp%2Fpid%2F3515379', 'Blu-ray data track pitch'),
    'graphene_layer_spacing': ('https://www.nature.com/articles/258136a0', 'Interlayer spacing in graphite'),
    'earth_moon_distance': ('https://ssd.jpl.nasa.gov/sats/elem/', 'Earth–Moon center-to-center separation'),
    'sun_mercury_distance': ('https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html', 'Sun–Mercury orbital scale'),
    'sun_jupiter_distance': ('https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html', 'Sun–Jupiter orbital scale'),
    'sun_neptune_distance': ('https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html', 'Sun–Neptune orbital scale'),
    'james_webb_space_telescope_orbit': ('https://science.nasa.gov/mission/webb/orbit/', 'Representative Earth–Webb distance'),
    'iss_orbital_altitude': ('https://www.nasa.gov/international-space-station/', 'Representative ISS altitude'),
    'geostationary_orbit': ('https://oceanwatch.noaa.gov/cwn/platform-types/geostationary-earth-orbit-satellite-geo.html', 'Altitude of geostationary orbit'),
    'parker_solar_probe_closest_approach': ('https://svs.gsfc.nasa.gov/14741/', 'Parker closest-approach altitude'),
}


def explanatory_images(cache):
    yield tiny_length('planck_length','Planck length','Length derived from physical constants',
                      '1.616 x 10^-35 m','This derived scale is far smaller than any resolved particle structure.')
    yield tiny_length('quark','Quark radius limit','HERA scattering constraint',
                      'Radius below 0.43 am','The limit applies to the quark model tested by the experiment.')
    yield tiny_length('proton_radius','Proton charge radius','Size of the spread of electric charge',
                      '0.841 fm','Cloud and radius are schematic. The charge has a diffuse distribution.',cloud=True,radial=True)
    yield tiny_length('electron','Classical electron radius','Length set by electric charge and rest energy',
                      '2.818 fm','A scale used in scattering calculations. The electron is drawn as a point.')
    yield tiny_length('atomic_nucleus','Iron-56 nucleus','Equivalent diameter of the charge distribution',
                      'About 10 fm','Diffuse charge illustration. The ruler corresponds to an equivalent sphere.',cloud=True)
    yield from molecular_diagrams(cache)
    yield 'actin_filament', model_image(
        'pdb-6bno-actin.glb', 'be60bc0edc3a137977f833911ee027dc1397c999e3977827775e39d65b6afaad',
        'Actin filament', 'About 7 nm across the filament',
        'PDB 6BNO, Gurel and colleagues. Short cut through the bare filament.', -18, 12)
    yield 'neuron', model_image(
        'neuromorpho-feldmeyer-neuron-109111.glb', 'c554b9df7b10f2f490531233dec9f65789abf17acdf7257105d501d6ad31c1d5',
        'Cortical neuron', 'A traced rat interneuron about 0.8 mm across',
        'Emmenegger and colleagues. NeuroMorpho.Org NMO_109111.', -10, 8)
    yield hydrogen_atom()
    yield from field_and_hair()
    yield building_heights()
    yield from route_maps()
    yield sloan()
    yield optical_pitch()
    yield from cast_and_layers()
    yield from galaxy_neighborhoods()
    yield from horizons()
    yield solar_boundary('heliosphere','Heliosphere','Representative width from Voyager crossings',0,
                         'Sun near the center', 'Heliopause scale','About 240 au',
                         'Schematic nose-region extent. Its full shape is uncertain.')
    yield solar_boundary('oort_cloud','Oort Cloud','Representative outer diameter',.04,
                         'Planetary orbits near center', 'Estimated outer limit','About 200,000 au',
                         'Schematic boundaries. The comet cloud has a wide range of estimated sizes.')
    for args in [
        ('earth_moon_distance','Earth–Moon distance','Representative center-to-center separation','About 384,000 km','Earth','Moon','Distance bracket. Body glyphs are enlarged.'),
        ('sun_mercury_distance','Sun–Mercury distance','Representative orbital semimajor axis','About 57.9 million km','Sun','Mercury','Distance bracket. Body glyphs are enlarged.'),
        ('sun_jupiter_distance','Sun–Jupiter distance','Representative orbital semimajor axis','About 778.5 million km','Sun','Jupiter','Distance bracket. Body glyphs are enlarged.'),
        ('sun_neptune_distance','Sun–Neptune distance','Representative orbital semimajor axis','About 4.51 billion km','Sun','Neptune','Distance bracket. Body glyphs are enlarged.'),
        ('james_webb_space_telescope_orbit','Webb orbit distance','Representative Earth-to-observatory distance','About 1.5 million km','Earth','Webb','Webb follows an orbit near the Sun–Earth L2 region.'),
        ('iss_orbital_altitude','ISS orbital altitude','Representative height above Earth','About 400 km','Surface','Station','The station’s altitude varies. Body glyphs are illustrative.'),
        ('geostationary_orbit','Geostationary orbit','Orbital altitude above Earth’s equator','35,786 km','Equator','Orbit','Altitude above the surface. Body glyphs are illustrative.'),
        ('parker_solar_probe_closest_approach','Parker Solar Probe','Closest approach above the visible Sun','About 6.1 million km','Photosphere','Probe','First reached on December 24, 2024. Distance bracket is schematic.'),
    ]:
        yield distance(*args)


def input_bytes(record, cache):
    path = cache / record['key']
    if not path.exists():
        request = Request(record['url'],headers={'User-Agent': 'UniverseScalesLengthAudit/1.0'})
        with urlopen(request,timeout=30) as response:
            path.write_bytes(response.read())
    data = path.read_bytes()
    if sha256(data).hexdigest() != record['sha256']:
        raise ValueError(f"Source SHA-256 mismatch for {record['key']}")
    return data


def export(image, max_size, quality):
    output = BytesIO()
    image = ImageOps.contain(image, max_size, Image.Resampling.LANCZOS)
    image.save(output,'JPEG',quality=quality,optimize=True)
    return output.getvalue()


def build(cache):
    assets = json.loads((HERE/'image_inputs.json').read_text())
    new_credits = {}
    for key, image in explanatory_images(cache):
        source,title = DIAGRAMS[key]
        file = f'images/length_{key}.jpg'
        new_credits[file] = dict(file=file, source=source, title=title,
                                 author='Universe Scales contributors', license='CC0', license_url=CC0,
                                 changes='Original diagram with a matching 300 px-wide thumbnail.')
        if key == 'neuron':
            new_credits[file].update(
                author='Emmenegger, Qi, Wang and Feldmeyer; NeuroMorpho.Org (RRID:SCR_002145)',
                license='CC BY 4.0', license_url='https://creativecommons.org/licenses/by/4.0/',
                changes='Rendered from the repository reconstruction, annotated and encoded as JPEG.')
        yield file, image, new_credits[file]
    for record in assets['photos']:
        file = f"images/length_{record['key']}.jpg"
        with Image.open(BytesIO(input_bytes(record, cache))) as original:
            original = ImageOps.exif_transpose(original).convert('RGBA')
            image = Image.new('RGB', original.size, BG)
            image.paste(original, mask=original.getchannel('A'))
        new_credits[file] = {key:record[key] for key in ('source','title','author','license','license_url')}
        new_credits[file].update(file=file, changes='Resized and encoded as JPEG with matching 300 px-wide thumbnail.')
        yield file, image, new_credits[file]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, default=Path('/tmp/audit-length-1123-image-cache'))
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    args.cache.mkdir(parents=True,exist_ok=True)
    assets = json.loads((HERE/'image_inputs.json').read_text())
    for record in assets['coordinates']:
        input_bytes(record,args.cache)
    errors = []
    credits = json.loads(CREDITS.read_text())
    existing_credits = {row['file']:row for row in credits['images']}
    for file,image,record in build(args.cache):
        path = ROOT / file
        for target, max_size, quality in (
            (path,(1200,1200),91), (IMAGES/'thumbs'/path.name,(300,375),86)
        ):
            content = export(image,max_size,quality)
            if args.check:
                if not target.exists() or target.read_bytes() != content:
                    errors.append(str(target.relative_to(ROOT)))
            else:
                target.write_bytes(content)
        if args.check and existing_credits.get(file) != record:
            errors.append(f'credit for {file}')
        existing_credits[file] = record
    if errors:
        raise SystemExit('Rebuild needed for ' + ', '.join(errors))
    if not args.check:
        credits['images'] = list(existing_credits.values())
        CREDITS.write_text(json.dumps(credits,ensure_ascii=True,indent=1)+'\n')
    print(f"Verified {len(DIAGRAMS)} original diagrams and {len(assets['photos'])} credited imports.")


if __name__ == '__main__':
    main()
