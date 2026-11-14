"""Independent delivered-PNG checks: inspect actual alpha, not just manifest claims."""
import hashlib
import json
import math
from pathlib import Path
import unittest

import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
ENTRIES=json.loads((ROOT/'handoff/area2/entries.json').read_text())


class AreaDiagramTests(unittest.TestCase):
    def test_png_alpha_calibration_and_source_proportions(self):
        for entry in ENTRIES:
            with self.subTest(item=entry['name']):
                file=ROOT/entry['src']
                self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),entry['sha256'])
                with Image.open(file) as image:
                    self.assertEqual(image.mode,'RGBA')
                    self.assertEqual(list(image.size),entry['raster'])
                    alpha=np.asarray(image)[:,:,3]
                pixels=float(alpha.sum(dtype=np.uint64))/255
                area=pixels/alpha.size*entry['width']*entry['height']
                self.assertAlmostEqual(area,1,places=12)
                # Check rasterization against the physical source area before normalization.
                measured_source=pixels/entry['raster_pixels_per_source_metre']**2
                self.assertLess(abs(measured_source/entry['source_area_m2']-1),.002)
                # Independent bounding footprint ratio catches anisotropic image stretching.
                yy,xx=np.where(alpha>=128)
                raster_ratio=(xx.max()-xx.min()+1)/(yy.max()-yy.min()+1)
                w,h=entry['source_dimensions_m']
                self.assertLess(abs(raster_ratio/(w/h)-1),.003)
                self.assertEqual(int(alpha[0].sum()+alpha[-1].sum()+alpha[:,0].sum()+alpha[:,-1].sum()),0)

    def test_card_corners_are_excluded_instead_of_calibrating_rectangle(self):
        entry=next(e for e in ENTRIES if e['name']=='Credit card face area')
        w,h=entry['source_dimensions_m']
        expected=w*h-(4-math.pi)*.00318**2
        self.assertAlmostEqual(entry['source_area_m2'],expected,places=14)
        # The catalog lists the ISO rectangle; only the rounded corners separate it from the footprint.
        self.assertAlmostEqual(entry['area_difference_percent'],(w*h/expected-1)*100,places=6)
        with Image.open(ROOT/entry['src']) as image:
            a=np.asarray(image)[:,:,3]
        yy,xx=np.where(a>=128)
        self.assertEqual(a[yy.min(),xx.min()],0)
        self.assertEqual(a[a.shape[0]//2,a.shape[1]//2],255)

    def test_phone_excludes_sensor_cutout_and_external_bezel(self):
        e=next(e for e in ENTRIES if e['name']=='Smartphone screen area')
        with Image.open(ROOT/e['src']) as image: a=np.asarray(image)[:,:,3]
        # Extracted CAD cutout is centred near x=35.6, y=4.95 mm in the active envelope.
        ppm=e['raster_pixels_per_source_metre']
        x=round(4+.0356*ppm); y=round(4+.00495*ppm)
        self.assertEqual(a[y,x],0)
        self.assertEqual(a[round(4+.02*ppm),x],255)
        self.assertLess(e['source_area_m2'],.07121*.15434)


if __name__=='__main__': unittest.main()
