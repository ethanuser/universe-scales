#!/usr/bin/env python3
"""Recompute the 102 displayed Area/Volume entries against the pinned baseline.

Run with the repository venv from any directory. This is an audit worksheet,
not a claim that every object is spherical. Incompatible shape comparisons
are explicitly labelled diagnostic_only. No dataset or model files are written.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LY = 9460730472580800
PC = 3.085677581491367e16

BASELINE = json.loads((HERE / 'baseline.json').read_text())
CURRENT = {d: json.loads((ROOT / f'exports/json/dimensions/{d}.json').read_text())['items']
           for d in BASELINE}

# Explicit name matching: generic "Virus" is SARS-CoV-2, never influenza;
# Bacteria is E. coli, whose length cannot specify its rod volume.
MATCH = {
    'Proton': ('Proton Radius', 'radius'),
    'Hydrogen atom': ('Hydrogen Atom', 'diameter'),
    'Water molecule': ('Water Molecule', 'diameter'),
    'DNA helix': ('DNA Helix Width', 'diameter'),
    'SARS-CoV-2 virion': ('Virus', 'diameter'),
    'Red blood cell': ('Red Blood Cell', 'diameter'),
    'Escherichia coli cell': ('Bacteria', 'diameter'),
    'Grain of sand': ('Grain of Sand', 'diameter'),
    'Moon': ('Moon', 'diameter'),
    'Earth': ('Earth Diameter', 'diameter'),
    'Jupiter': ('Jupiter Diameter', 'diameter'),
    'Sun': ('Sun Diameter', 'diameter'),
    'Betelgeuse': ('Betelgeuse Diameter', 'diameter'),
    'Oort Cloud': ('Oort Cloud', 'diameter'),
    'Orion Nebula': ('Orion Nebula', 'diameter'),
    'Milky Way': ('Galaxy Diameter', 'diameter'),
    'Local Group': ('Local Group', 'diameter'),
    'Virgo Supercluster': ('Virgo Supercluster', 'diameter'),
    'Observable universe': ('Observable Universe', 'diameter'),
    'Solar system disk': ('Sun-Neptune Distance', 'radius'),
    **{p: (p, 'diameter') for p in ('Mercury', 'Venus', 'Mars', 'Saturn', 'Uranus', 'Neptune', 'Pluto')},
}


def matching_length(name):
    return next((ref for prefix, ref in MATCH.items() if name.startswith(prefix)), None)


def geometry(dim, item):
    """Use the stated geometry; flag hypothetical sphere checks separately."""
    name = item['name']
    if name.startswith(('Red blood cell', 'Water molecule volume', 'Escherichia coli')):
        return ('cross' if dim == 'area' and name.startswith('Water') else
                'surface' if dim == 'area' else 'sphere'), True
    formula = item['qualifiers'].get('derivation', '')
    if 'pi' in formula:
        if dim == 'volume':
            return ('disk' if 'thickness' in formula else 'sphere'), False
        return ('surface' if formula.startswith('4*') else 'cross'), False
    if dim == 'volume' and name.startswith('Milky Way'):
        return 'disk', False
    if name == 'Human cell volume':
        # A representative cellular volume might use a sphere, but the original
        # record provides neither a diameter nor a specified cell type.
        return 'undocumented cell geometry', False
    if name.startswith(('Earth surface', 'Earth volume', 'Jupiter volume', 'Orion Nebula volume')):
        return ('surface' if dim == 'area' else 'sphere'), False
    return None, False


def evaluate(kind, radius, q):
    if radius is None:
        return None
    if kind == 'cross':
        return math.pi * radius**2
    if kind == 'surface':
        return 4 * math.pi * radius**2
    if kind == 'sphere':
        return 4 * math.pi * radius**3 / 3
    if kind == 'disk' and 'thickness_light_years' in q:
        return math.pi * radius**2 * float(q['thickness_light_years']) * LY
    return None


def recorded_radius(item):
    q = item['qualifiers']
    for key, factor in [('mean_radius_km', 1000), ('radius_m', 1), ('diameter_m', .5),
                        ('diameter_nm', .5e-9), ('diameter_mm', .5e-3),
                        ('diameter_light_years', LY/2), ('outer_radius_au', 149597870700)]:
        if key in q:
            return float(q[key]) * factor, f'qualifier:{key}={q[key]}'
    # These three inputs were in the original summaries, not their qualifiers.
    summary = item['summary_short']
    for phrase, radius in [('1 mm sand', .0005), ('5 mm raindrop', .0025),
                           ('50,000 AU radius', 50000*149597870700), ('1.5 Mpc radius', 1.5e6*PC)]:
        if phrase in summary:
            return radius, f'summary:{phrase}'
    return None, 'no numerical radius/diameter recorded'


def counterpart_expected(dim, item, pool, kind):
    """A second internal check when two quantities assert the same geometry."""
    if not kind or kind == 'disk':
        return None
    prefix = next((p for p in ('Proton', 'Hydrogen atom', 'SARS-CoV-2 virion', 'Influenza virion',
                              'Grain of salt', 'Grain of sand', 'Moon', 'Earth', 'Jupiter', 'Sun',
                              'Local Group', 'Virgo Supercluster', 'Observable universe', 'Mercury',
                              'Venus', 'Mars', 'Saturn', 'Uranus', 'Neptune', 'Pluto')
                   if item['name'].startswith(p)), None)
    if prefix is None:
        return None
    otherdim = 'volume' if dim == 'area' else 'area'
    candidates = [x for x in pool[otherdim] if x['name'].startswith(prefix)
                  and geometry(otherdim, x)[0] in ('sphere', 'surface', 'cross')]
    if len(candidates) != 1:
        return None
    other = candidates[0]
    otherkind, _ = geometry(otherdim, other)
    v = other['value']
    radius = ((3*v/(4*math.pi))**(1/3) if otherkind == 'sphere' else
              math.sqrt(v/(4*math.pi if otherkind == 'surface' else math.pi)))
    return evaluate(kind, radius, {})


def delta(value, expected):
    return (value/expected - 1)*100 if expected else None


def fmt(number):
    return '' if number is None else f'{number:.9g}'


rows = []
for dim in ('area', 'volume'):
    assert len(BASELINE[dim]) == len(CURRENT[dim]) == (47 if dim == 'area' else 55)
    old_by_name = {x['name']: x for x in BASELINE[dim]}
    assert old_by_name.keys() == {x['name'] for x in CURRENT[dim]}
    for item in CURRENT[dim]:
        old = old_by_name[item['name']]
        kind, diagnostic = geometry(dim, item)
        row = dict(dimension=dim, item=item['name'], geometry=kind or 'not radius/diameter-derived',
                   comparison='diagnostic_only: incompatible shape/definition' if diagnostic else 'applicable',
                   before_value=fmt(old['value']), after_value=fmt(item['value']))
        ref = matching_length(item['name'])
        row['length_reference'] = ref[0] + ' (' + ref[1] + ')' if ref else ''
        for phase, entry, pool in [('before', old, BASELINE), ('after', item, CURRENT)]:
            q = entry['qualifiers']
            radius, basis = recorded_radius(entry)
            expected = evaluate(kind, radius, q)
            if 'width_mm' in q and 'height_mm' in q:
                expected = float(q['width_mm'])*float(q['height_mm'])*1e-6
                basis = 'qualifiers:width_mm*height_mm'
            if 'land_area_square_miles' in q:
                expected = float(q['land_area_square_miles'])*1609.344**2
                basis = 'qualifier:land_area_square_miles (NIST conversion)'
            row[f'{phase}_recorded_input'] = basis if kind or expected else 'not applicable'
            row[f'{phase}_from_recorded_input'] = fmt(expected)
            row[f'{phase}_recorded_delta_pct'] = fmt(delta(entry['value'], expected))
            length_radius = None
            if ref:
                length_value = next(x['value'] for x in pool['length'] if x['name'] == ref[0])
                length_radius = length_value * (1 if ref[1] == 'radius' else .5)
            length_expected = evaluate(kind, length_radius, q)
            row[f'{phase}_from_length'] = fmt(length_expected)
            row[f'{phase}_length_delta_pct'] = fmt(delta(entry['value'], length_expected))
            counter = counterpart_expected(dim, entry, pool, kind)
            row[f'{phase}_from_counterpart'] = fmt(counter)
            row[f'{phase}_counterpart_delta_pct'] = fmt(delta(entry['value'], counter))
        rows.append(row)

with (HERE/'geometry.csv').open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

for phase in ('before', 'after'):
    print(f'{phase}: deviations greater than 10% (signed relative to recomputed quantity)')
    for row in rows:
        for basis in ('recorded', 'length', 'counterpart'):
            value = row[f'{phase}_{basis}_delta_pct']
            if value and abs(float(value)) > 10:
                print(row['dimension'], row['item'], basis, value, row['comparison'])
                if phase == 'after' and row['comparison'] == 'applicable':
                    raise AssertionError(f'Remaining geometric inconsistency: {row}')
print(f'Wrote {len(rows)} rows; all applicable post-change comparisons are within 10%.')
