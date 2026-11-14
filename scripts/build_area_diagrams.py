#!/usr/bin/env python3
"""Build original flat Area diagrams offline. Requires the existing Pillow/NumPy venv.

The PNG alpha, including holes and rounded corners, is the measurement mask.
No bezel, run-off, shadow or annotation outside that mask enters the runtime asset.
"""
import argparse
import hashlib
import io
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'content/visualizations/area-maps/diagrams'
HANDOFF = ROOT / 'handoff/area2'
WHITE = '#f7f4e9'
INK = '#273f49'
SOURCES = {
    'card': 'https://www.iso.org/standard/70483.html',
    'paper': 'https://www.iso.org/standard/36631.html',
    'parking': 'https://www.thurrock.gov.uk/householder-planning-applications/plans-and-drawings-%E2%80%93-parking',
    'tennis': 'https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf',
    'basketball': 'https://assets.fiba.basketball/image/upload/documents-corporate-fiba-official-rules-2024-v10a.pdf',
    'football': 'https://operations.nfl.com/rules-officiating/2026-nfl-rulebook',
    'soccer': 'https://www.theifab.com/laws/latest/the-field-of-play/',
    'phone': 'https://developer.apple.com/download/files/accessories/dimensional-drawings/iphone-16-plus.pdf',
    'laptop': 'https://www.dell.com/support/manuals/en-us/latitude-5420-laptop/5420_sp14_setupspecs/display?guid=guid-9db9ddbd-4edb-471d-b67e-d876a5f7e1cf&lang=en-us',
    'stamp': 'https://about.usps.com/postal-bulletin/2007/html/pb22203/info2.5.4.html',
}
# Dimensions in metres. Card and phone geometry uses mm for readable source coordinates.
SPECS = [
    ('card', 'Credit card face area', .08560, .05398,
     'ISO/IEC 7810:2019, definition 3.5 and Figure 1: ID-1 is 85.60 × 53.98 mm. '
     'A 3.18 mm corner radius is the midpoint of the 2.88–3.48 mm tolerance. '
     'The rectangular face is 0.004620688 m²; the colored, rounded face is slightly smaller. '
     'The chip contact positions follow ISO/IEC 7816-2; module shape and card styling are illustrative, without a bank identity.'),
    ('phone', 'Smartphone screen area', .07121, .15434,
     'The catalog names no device. This example uses the iPhone 16 Plus: Apple’s dimensional drawing '
     '(front view, sheet 1) labels the active envelope 71.21 × 154.34 mm. The published corner '
     'polyline and camera/sensor exclusion are retained; neither is counted as lit screen. '
     'The source contour’s height differs from the rounded dimension by 0.0051 mm. '
     'Only the display is colored; the external bezel is omitted from the measured asset.'),
    ('paper', 'A4 sheet area', .210, .297,
     'ISO 216:2007, Table 1: A4 is 210 × 297 mm (0.06237 m²). '
     'This is a plain unprinted sheet viewed straight on, without a fold or shadow.'),
    ('paper', 'A5 sheet area', .148, .210,
     'ISO 216:2007, Table 1: A5 is 148 × 210 mm (0.03108 m²), half of A4. '
     'This is a plain unprinted sheet viewed straight on, without a fold or shadow.'),
    ('laptop', 'Laptop screen area', .3094, .17395,
     'Dell Latitude 5420 setup and specifications, FHD WVA display: active area 309.40 × 173.95 mm, a 14-inch '
     '16:9 screen. Only the lit display is colored; the bezel, lid and keyboard are omitted. The wallpaper is abstract.'),
    ('stamp', 'Postage stamp face area', .021336, .025146,
     'USPS Postal Bulletin 22203 (2007): the American Flag stamp from a gummed pane of 100 is 0.84 × 0.99 in '
     '(21.336 × 25.146 mm) overall, including the perforated margin; its printed image is 18.034 × 20.828 mm. '
     'The perforations are drawn, not cut away, because the listed area is the full rectangle. The flag artwork is not reproduced.'),
    ('parking', 'Parking space', 2.5, 5,
     'Thurrock Council’s householder planning guidance specifies a standard bay 2.5 m wide '
     'and 5.0 m long. This is one empty bay, not a universal parking standard. '
     'The U-shaped paint is illustrative and clipped inside the bay; no access aisle is included.'),
    ('tennis', 'Tennis court', 23.77, 10.97,
     'ITF Rules of Tennis 2026, Rule 1 and Appendix IX: doubles court 23.77 × 10.97 m, '
     'singles width 8.23 m, service lines 6.40 m from the net. Dimensions include boundary lines. '
     'The diagram uses 5 cm lines and 10 cm baselines; the net is a plan-view symbol. '
     'Net posts, external net extensions and run-off are omitted.'),
    ('basketball', 'Basketball court', 28, 15,
     'FIBA Official Basketball Rules 2024 v1.0a, Article 2 and Diagrams 1/3: court 28 × 15 m '
     'to the inner edges of the boundary lines. The 6.75 m three-point arcs, 5.80 m free-throw '
     'lines, 4.90 m lanes, 1.80 m circles and 1.30 m no-charge arcs follow those rules. '
     'External boundary paint, bench/throw-in markings and run-off are excluded; rings and boards are plan-view symbols.'),
    ('football', 'American football field', 360 * .3048, 160 * .3048,
     'NFL Rulebook 2026, Rule 1: 360 × 160 ft (120 × 53⅓ yd), including both 10 yd end zones. '
     'Yard lines are 5 yd apart; inbound edges of the hash marks are 70 ft 9 in from each sideline. '
     'Four-inch yard/hash lines and eight-inch goal lines are shown. '
     'The external six-foot border, goal structures and team decoration are omitted.'),
    ('soccer', 'Soccer pitch', 105, 68,
     'IFAB Laws of the Game 2026/27, Law 1: this representative 105 × 68 m pitch lies within '
     'the permitted international dimensions (100–110 × 64–75 m); IFAB does not mandate one pitch size. '
     'It shows 16.5 m penalty areas, 5.5 m goal areas, 11 m penalty marks, 9.15 m circles/arcs '
     'and 1 m corner arcs, using 12 cm paint. External goals, flags and run-off are omitted.'),
]


def polygon_area(points):
    return abs(sum(x * points[(i + 1) % len(points)][1] - y * points[(i + 1) % len(points)][0]
                   for i, (x, y) in enumerate(points))) / 2


def source_area(kind, w, h):
    if kind == 'card':
        return w * h - (4 - math.pi) * .00318 ** 2
    if kind == 'phone':
        contour = json.loads((HANDOFF / 'phone-outline.json').read_text())
        return (polygon_area(contour['outline_mm']) - polygon_area(contour['cutout_mm'])) / 1e6
    return w * h


class Drawing:
    def __init__(self, w, h, color):
        self.w, self.h = w, h
        self.scale = 4 * 1016 / max(w, h)
        self.pad = 16
        self.size = tuple(4 * math.ceil((length * self.scale + 32) / 4) for length in [w,h])
        self.im = Image.new('RGB', self.size, color)
        self.d = ImageDraw.Draw(self.im)
        self.mask = Image.new('L', self.size)
        self.md = ImageDraw.Draw(self.mask)
        self.md.rectangle(self.box(0, 0, w, h), fill=255)

    def pt(self, x, y):
        return self.pad + x * self.scale, self.pad + y * self.scale

    def box(self, x, y, w, h):
        return (*self.pt(x, y), *self.pt(x + w, y + h))

    def rect(self, x, y, w, h, fill):
        self.d.rectangle(self.box(x, y, w, h), fill=fill)

    def line(self, points, color=WHITE, width=.05):
        self.d.line([self.pt(*p) for p in points], fill=color, width=max(1, round(width * self.scale)))

    def arc(self, cx, cy, radius, start=0, end=360, color=WHITE, width=.05):
        n = max(8, math.ceil(abs(end - start) / 1.5))
        self.line([(cx + radius * math.cos(math.radians(start + (end-start)*i/n)),
                    cy + radius * math.sin(math.radians(start + (end-start)*i/n))) for i in range(n+1)], color, width)

    def dot(self, x, y, r, color=WHITE):
        self.d.ellipse(self.box(x-r, y-r, 2*r, 2*r), fill=color)

    def finish(self):
        self.im.putalpha(self.mask)
        # BOX averages coverage without Lanczos ringing outside the measured region.
        return self.im.resize(tuple(math.ceil(n/4) for n in self.size), Image.Resampling.BOX)


def draw(kind, w, h):
    colors = dict(card='#426a80', phone='#528a9a', paper='#f1ead9', parking='#52616b', laptop='#2f5068', stamp='#f4efe1',
                  tennis='#346e79', basketball='#cba976', football='#477660', soccer='#4f7d66')
    g = Drawing(w, h, colors[kind])
    if kind == 'card':
        g.md.rectangle((0, 0, *g.size), fill=0)
        g.md.rounded_rectangle(g.box(0, 0, w, h), radius=.00318*g.scale, fill=255)
        # All decorative marks remain internal to the measured rounded face.
        g.rect(.005, .007, .03, .0012, '#b9d2d9')
        g.rect(.005, .010, .018, .0005, '#b9d2d9')
        # Eight guaranteed contact zones, ISO/IEC 7816-2 (1999), Figure 2.
        # A stylized carrier surrounds these fixed positions, not a different chip placement.
        g.d.rounded_rectangle(g.box(.0085, .0175, .013, .013), radius=.001*g.scale, fill='#c5aa6f')
        for x in [.01025, .01787]:
            for y in [.01923, .02177, .02431, .02685]:
                g.rect(x, y, .002, .00170, '#ead39b')
        for x in [.007, .025, .043, .061]:
            g.line([(x, .039), (x+.011, .039)], '#c9dee3', .0009)
        g.line([(.007, .046), (.031, .046)], '#91b6c3', .00065)
    elif kind == 'phone':
        contour = json.loads((HANDOFF / 'phone-outline.json').read_text())
        g.md.rectangle((0, 0, *g.size), fill=0)
        for key, fill in [('outline_mm',255), ('cutout_mm',0)]:
            g.md.polygon([g.pt(x/1000,y/1000) for x,y in contour[key]], fill=fill)
        # Restrained abstract wallpaper, no invented user interface or device branding.
        g.d.ellipse(g.box(-.02, .058, .13, .13), fill='#719d9c')
        g.d.ellipse(g.box(-.05, .093, .13, .13), fill='#a4b8a3')
    elif kind == 'paper':
        # Edge tint is printed inside the full rectangular measurement mask.
        for x,y,ww,hh in [(0,0,w,.001),(0,h-.001,w,.001),(0,0,.001,h),(w-.001,0,.001,h)]:
            g.rect(x,y,ww,hh,'#9b978c')
    elif kind == 'laptop':
        # Restrained abstract wallpaper, as on the phone; no interface or branding.
        g.d.ellipse(g.box(-.05, .06, .22, .22), fill='#3f6a80')
        g.d.ellipse(g.box(.14, .09, .24, .24), fill='#5b8a8f')
    elif kind == 'stamp':
        iw, ih = .018034, .020828
        g.rect((w - iw) / 2, (h - ih) / 2, iw, ih, '#8fa7b3')
        g.rect((w - iw) / 2 + .0015, (h - ih) / 2 + .0015, iw - .003, ih * .55, '#b9ccd3')
        # Perforation holes drawn as small dots along the edges, at about 11 per 2 cm.
        step = .00185
        for k in range(int(w / step) + 1):
            for y in (.0004, h - .0004):
                g.dot(k * step + .0006, y, .00045, '#d8d1bf')
        for k in range(int(h / step) + 1):
            for x in (.0004, w - .0004):
                g.dot(x, k * step + .0006, .00045, '#d8d1bf')
    elif kind == 'parking':
        g.line([(.05, h), (.05,.05), (w-.05,.05), (w-.05,h)], width=.10)
    elif kind == 'tennis':
        alley = (h-8.23)/2
        g.rect(0,alley,w,8.23,'#315d70')
        g.line([(.025,.025),(w-.025,.025),(w-.025,h-.025),(.025,h-.025),(.025,.025)])
        for x in [.05,w-.05]: g.line([(x,0),(x,h)],width=.1)
        for y in [alley+.025,h-alley-.025]: g.line([(0,y),(w,y)])
        for x in [w/2-6.4+.025,w/2+6.4-.025]: g.line([(x,alley),(x,h-alley)])
        g.line([(w/2-6.4,h/2),(w/2+6.4,h/2)])
        for x,sgn in [(0,1),(w,-1)]: g.line([(x,h/2),(x+sgn*.1,h/2)])
        g.line([(w/2,0),(w/2,h)],INK,.075)
        g.line([(w/2-.035,0),(w/2-.035,h)],WHITE,.025)
    elif kind == 'basketball':
        # Warm boards and contrasting lanes. Boundary paint is outside FIBA's measured court.
        for i in range(24):
            if i%2: g.rect(0,h*i/24,w,h/24,'#d4b685')
        g.line([(w/2,0),(w/2,h)],INK)
        g.arc(w/2,h/2,1.775,color=INK)
        for flip in [False, True]:
            def p(x,y): return (w-x if flip else x,y)
            def line(pts, width=.05): g.line([p(*pt) for pt in pts],INK,width)
            def arc(cx,cy,r,start,end):
                pts=[p(cx+r*math.cos(math.radians(start+(end-start)*i/240)),cy+r*math.sin(math.radians(start+(end-start)*i/240))) for i in range(241)]
                g.line(pts,INK)
            g.rect(w-5.8 if flip else 0,5.05,5.8,4.9,'#a8b4ad')
            line([(0,5.075),(5.775,5.075),(5.775,9.925),(0,9.925)])
            line([(5.775,5.7),(5.775,9.3)])
            arc(5.775,7.5,1.775,-90,90)
            # 6.75 m outer radius -> 6.725 m paint centreline, straight sections outer y=.90.
            theta=math.degrees(math.asin((7.5-.925)/6.725))
            join=1.575+math.sqrt(6.725**2-(7.5-.925)**2)
            line([(0,.925),(join,.925)])
            line([(0,h-.925),(join,h-.925)])
            arc(1.575,7.5,6.725,-theta,theta)
            arc(1.575,7.5,1.275,-90,90)
            for y in [7.5-1.275,7.5+1.275]: line([(1.2,y),(1.575,y)])
            for y in [5.05,9.95]:
                for x in [1.75,2.60,3.,3.85,4.70]: line([(x,y),(x,y+(-.10 if y<7.5 else .10))])
                line([(2.6,y),(3.,y)],.10)
            line([(1.2,6.6),(1.2,8.4)],.065)
            arc(1.575,7.5,.225,0,360)
    elif kind == 'football':
        yd=.9144
        for i in range(20):
            if i%2:g.rect((10+5*i)*yd,0,5*yd,h,'#4d7e66')
        for x in [0,110*yd]:g.rect(x,0,10*yd,h,'#325c59')
        for i in range(10,111,5):g.line([(i*yd,0),(i*yd,h)],width=.2032 if i in [10,110] else .1016)
        for i in range(11,110):
            if i%5==0:continue
            x=i*yd
            for a,b in [(0,.6096),(70.75*.3048-.6096,70.75*.3048),
                        (h-70.75*.3048,h-70.75*.3048+.6096),(h-.6096,h)]:
                g.line([(x,a),(x,b)],width=.1016)
        for x in [12*yd,108*yd]:g.line([(x,h/2-.4572),(x,h/2+.4572)],width=.1016)
        # Upright block numerals are constructed from geometry, with no font dependency.
        segments={'0':'abcedf','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd'}
        points={'a':((0,0),(1,0)),'b':((1,0),(1,.5)),'c':((1,.5),(1,1)),
                'd':((0,1),(1,1)),'e':((0,.5),(0,1)),'f':((0,0),(0,.5)),'g':((0,.5),(1,.5))}
        for yard in range(10,100,10):
            label=str(min(yard,100-yard)); cx=(yard+10)*yd
            for top in [False,True]:
                for j,char in enumerate(label):
                    for seg in segments[char]:
                        pts=[]
                        for px,py in points[seg]:
                            xx=cx+(j-.5)*1.524+(px-.5)*1.2192
                            yy=h-9*yd-1.8288+py*1.8288
                            pts.append((2*cx-xx,h-yy) if top else (xx,yy))
                        g.line(pts,width=.18)
                if yard!=50:
                    sign=-1 if yard<50 else 1
                    ax=cx+sign*2.0; ay=h-9*yd-1.8288+.381
                    pts=[(ax,ay),(ax,ay+.4572),(ax+sign*.8854,ay+.2286),(ax,ay)]
                    g.line([(2*cx-xx,h-yy) if top else (xx,yy) for xx,yy in pts],width=.1016)
    elif kind == 'soccer':
        for i in range(10):
            if i%2:g.rect(w*i/10,0,w/10,h,'#56856d')
        g.line([(.06,.06),(w-.06,.06),(w-.06,h-.06),(.06,h-.06),(.06,.06)],width=.12)
        g.line([(w/2,0),(w/2,h)],width=.12)
        g.arc(w/2,h/2,9.09,width=.12);g.dot(w/2,h/2,.12)
        for flip in [False,True]:
            def p(x,y):return (w-x if flip else x,y)
            for depth,half in [(16.5,16.5+3.66),(5.5,5.5+3.66)]:
                g.line([p(0,h/2-half+.06),p(depth-.06,h/2-half+.06),p(depth-.06,h/2+half-.06),p(0,h/2+half-.06)],width=.12)
            px,py=p(11,h/2);g.dot(px,py,.12)
            theta=math.degrees(math.acos((16.5-11)/9.15))
            pts=[p(11+9.15*math.cos(math.radians(-theta+2*theta*i/180)),h/2+9.15*math.sin(math.radians(-theta+2*theta*i/180))) for i in range(181)]
            g.line(pts,width=.12)
        for cx,cy,start in [(0,0,0),(w,0,90),(w,h,180),(0,h,270)]:g.arc(cx,cy,.94,start,start+90,width=.12)
    return g.finish()


def build(check=False):
    items = {i['name']: i for i in yaml.safe_load((ROOT/'exports/frontend/area.yaml').read_text())['items']}
    entries = []
    OUT.mkdir(parents=True,exist_ok=True)
    for kind,name,w,h,note in SPECS:
        area = source_area(kind,w,h)
        listed = items[name]['value']
        difference = (listed/area-1)*100
        if abs(difference)>10: raise ValueError(f'{name}: {difference}% discrepancy exceeds 10%')
        image = draw(kind,w,h)
        pixels = np.asarray(image)[:,:,3]
        alpha = float(pixels.sum(dtype=np.uint64))/255
        normalizer = math.sqrt(alpha)
        width,height = (n/normalizer for n in image.size)
        stream=io.BytesIO();image.save(stream,format='PNG',optimize=True)
        data=stream.getvalue();slug={'A4 sheet area':'a4-sheet','A5 sheet area':'a5-sheet'}.get(name,kind)
        dest=OUT/(slug+'.png')
        if check:
            if dest.read_bytes()!=data:raise ValueError(f'Stale diagram: {dest}')
        else:dest.write_bytes(data)
        factor=math.sqrt(listed/area)
        calibration=(f' The source footprint is {area:.9g} m²; the listed value is {listed:.9g} m² '
                     f'({difference:+.4f}% in area). The entire diagram is scaled uniformly by {factor:.8f} '
                     f'({(factor-1)*100:+.4f}% in length); source proportions and markings are retained. '
                     'The filled alpha footprint, not the enclosing rectangle, equals the listed area.')
        entry=dict(id='plan-area-'+slug,name=name,src=str(dest.relative_to(ROOT)),projection='Orthographic plan',
                   source=SOURCES[kind],author='Universe Scales contributors (original diagram)',
                   license='CC0-1.0 (original diagram; source documentation retains its own rights)',
                   license_url='https://creativecommons.org/publicdomain/zero/1.0/',note=note+calibration,
                   sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),width=width,height=height,
                   raster=list(image.size),raster_area_ratio=alpha/(image.width*image.height)*width*height,
                   raster_nonzero_area_ratio=float(np.count_nonzero(pixels))/alpha,
                   raster_pixels_per_source_metre=1016/max(w,h),
                   source_raster_area_ratio=alpha/(1016/max(w,h))**2/area,
                   listed_area_m2=listed,source_area_m2=area,source_dimensions_m=[w,h],
                   area_difference_percent=difference,uniform_linear_scale=factor)
        if kind=='card':entry['additional_sources']=[dict(label='ISO dimensions and corner table',url='https://cdn.standards.iteh.ai/samples/70483/f0065b890d324ae781b41708b194326a/ISO-IEC-7810-2019.pdf'),dict(label='ISO chip contact locations',url='https://cdn.standards.iteh.ai/samples/26536/9c62faa19a9e4d128488d698a55905b5/ISO-IEC-7816-2-1999.pdf')]
        if kind=='paper':entry['additional_sources']=[dict(label='ISO 216 Table 1',url='https://cdn.standards.iteh.ai/samples/36631/c0883203ea25445c9992bb09343620c5/ISO-216-2007.pdf')]
        if kind=='phone':
            entry['additional_sources']=[dict(label='Device specification',url='https://support.apple.com/en-us/121030')]
            contour=json.loads((HANDOFF/'phone-outline.json').read_text())
            entry['source_document_sha256']=contour['source_sha256']
        entries.append(entry)
        print(f'{name}: {len(data):,} bytes, alpha area {entry["raster_area_ratio"]:.9f}, source delta {difference:+.4f}%')
    manifest=json.dumps(entries,indent=2,ensure_ascii=False)+'\n'
    file=HANDOFF/'entries.json'
    if check:
        if file.read_text()!=manifest:raise ValueError('Stale diagram entries')
    else:file.write_text(manifest)
    return entries


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    build(parser.parse_args().check)
