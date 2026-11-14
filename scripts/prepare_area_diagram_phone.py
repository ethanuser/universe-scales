#!/usr/bin/env python3
"""Re-extract factual active-display coordinates from the pinned Apple PDF.

Usage: ./venv/bin/python scripts/prepare_area_diagram_phone.py INPUT.pdf [--check]
Download URL and SHA-256 are recorded in handoff/area2/phone-outline.json.
Poppler pdftocairo must be available. No Apple page artwork is delivered.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT/'handoff/area2/phone-outline.json'
NUMBER = r'-?\d*\.?\d+(?:[eE][-+]?\d+)?'


def extract(pdf):
    recorded = json.loads(TARGET.read_text())
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != recorded['source_sha256']:
        raise ValueError('Apple source changed; review source before updating the pin')
    with tempfile.TemporaryDirectory(prefix='area2-phone-') as tmp:
        svg=Path(tmp)/'phone.svg'
        subprocess.run(['pdftocairo','-svg','-f','2','-l','2',str(pdf),str(svg)],check=True)
        paths=list(ET.parse(svg).iter('{http://www.w3.org/2000/svg}path'))
    # Pinned PDF's front-view drawing: explicit straight polyline segments, not a raster trace.
    source=paths[346]
    a,b,c,d,e,f=map(float,re.findall(NUMBER,source.get('transform')))
    parts=source.get('d').split('M ')[1:]

    def subpath(index):
        sub=parts[index]
        if set(re.findall('[A-Za-z]',sub))-set('Le'):
            raise ValueError('Unexpected curve commands in pinned source')
        coords=list(map(float,re.findall(NUMBER,sub)))
        return [(a*x+c*y+e,b*x+d*y+f) for x,y in zip(coords[::2],coords[1::2])]

    def chain(indices):
        remaining=[subpath(i) for i in indices]
        result=remaining.pop(0)
        while remaining:
            distance,index,end=min((sum((result[-1][k]-p[end][k])**2 for k in [0,1]),i,end)
                                   for i,p in enumerate(remaining) for end in [0,-1])
            if distance>=.001: raise ValueError('Disconnected contour')
            part=remaining.pop(index)
            result.extend(part if end==0 else part[::-1])
        if sum((result[-1][k]-result[0][k])**2 for k in [0,1])>=.001:
            raise ValueError('Open contour')
        return result

    outline=chain(range(79,87))
    hole=chain(range(71,79))
    x0=min(x for x,y in outline);y0=min(y for x,y in outline)
    scale=71.21/(max(x for x,y in outline)-x0)
    def convert(points):
        return [[round((x-x0)*scale,6),round((y-y0)*scale,6)] for x,y in points]
    recorded['outline_mm']=convert(outline)
    recorded['cutout_mm']=convert(hole)
    return json.dumps(recorded,indent=2)+'\n'


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf',type=Path)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=extract(args.pdf)
    if args.check:
        if TARGET.read_text()!=result: raise ValueError('Stale phone contour')
    else: TARGET.write_text(result)
    print('Pinned Apple active-display contour verified')
