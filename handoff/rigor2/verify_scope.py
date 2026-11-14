#!/usr/bin/env python3
"""Verify scoped exports reproduce and unrelated JSONL observations stay intact."""
import json
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.dataset.rebuild_dimension import build_staged_dimension

BASELINE = '81516e9'
CHANGED = {'area', 'volume'}


def original(path):
    return subprocess.check_output(['git', 'show', f'{BASELINE}:{path}'], cwd=ROOT)


def rows(data):
    return [json.loads(line) for line in data.splitlines() if line]


for path in ('exports/json/observations.jsonl', 'exports/json/observation_content.jsonl',
             'exports/json/writer_packets.jsonl'):
    old, new = rows(original(path)), rows((ROOT/path).read_bytes())

    def unaffected(row):
        # Content export has no dimension column; its observation ID carries it.
        observation_id = row.get('observation_id', row.get('id', ''))
        dimension = row.get('dimension')
        if isinstance(dimension, dict):
            dimension = dimension.get('slug')
        if isinstance(row.get('observation'), dict):
            dimension = row['observation'].get('dimension', dimension)
        return dimension not in CHANGED and not any(f'obs:{d}:' in observation_id for d in CHANGED)

    old_unaffected = [x for x in old if unaffected(x)]
    new_unaffected = [x for x in new if unaffected(x)]
    assert old_unaffected == new_unaffected, f'Unrelated rows changed in {path}'
    print(f'Unrelated rows preserved: {path} ({len(old_unaffected)})')

with tempfile.TemporaryDirectory(prefix='rigor2-verification-') as tmp:
    stage = Path(tmp)
    build_staged_dimension(ROOT, stage)
    for dim in sorted(CHANGED):
        for path in (f'exports/frontend/{dim}.yaml', f'exports/json/dimensions/{dim}.json'):
            assert (stage/path).read_bytes() == (ROOT/path).read_bytes(), f'Not reproducible: {path}'
        assert (stage/f'exports/frontend/{dim}.yaml').read_bytes() == (ROOT/f'data/{dim}.yaml').read_bytes()
        print(f'Staged rebuild exactly reproduces {dim} JSON, frontend YAML and site YAML')

    # Compare canonical relational content without depending on SQLite page layout.
    with sqlite3.connect(ROOT/'dataset/universe_scales.sqlite') as current, sqlite3.connect(stage/'dataset/universe_scales.sqlite') as built:
        for dim in sorted(CHANGED):
            for table, query in {
                'observations': 'SELECT * FROM observations WHERE dimension_id=? ORDER BY id',
                'content': 'SELECT c.* FROM observation_content c JOIN observations o ON o.id=c.observation_id WHERE o.dimension_id=? ORDER BY c.observation_id',
                'qualifiers': 'SELECT q.* FROM observation_qualifiers q JOIN observations o ON o.id=q.observation_id WHERE o.dimension_id=? ORDER BY q.observation_id,q.key',
                'sources': 'SELECT s.* FROM observation_sources s JOIN observations o ON o.id=s.observation_id WHERE o.dimension_id=? ORDER BY s.observation_id,s.source_id,s.role',
            }.items():
                dimension_id = current.execute('SELECT id FROM dimensions WHERE slug=?', (dim,)).fetchone()[0]
                assert current.execute(query,(dimension_id,)).fetchall() == built.execute(query,(dimension_id,)).fetchall(), (dim,table)
        print('Canonical observation, content, qualifier and source-link rows reproduce for Area and Volume')

assert (ROOT/'dataset/universe_scales.sqlite').read_bytes() == (ROOT/'exports/sqlite/universe_scales.sqlite').read_bytes()
print('Canonical and exported SQLite copies are byte-identical')

# No selection promotion, identity rename, or unrelated item facts/prose changes.
TARGETS = {
    'area': {'Influenza virion surface area', 'Laptop screen area', 'Postage stamp face area'},
    'volume': {'Influenza virion volume', 'Water molecule volume',
               'Escherichia coli cell volume', 'Human cell volume'},
}
for dim, names in TARGETS.items():
    path = f'exports/json/dimensions/{dim}.json'
    old = json.loads(original(path))
    new = json.loads((ROOT/path).read_bytes())
    old_items = {x['id']: x for x in old['items']}
    new_items = {x['id']: x for x in new['items']}
    assert old_items.keys() == new_items.keys(), f'Display selection changed: {dim}'
    changed = {old_items[k]['name'] for k in old_items if old_items[k] != new_items[k]}
    assert changed == names, (dim, changed)
    print(f'Exactly the requested items changed in {dim}; same {len(new_items)} display IDs')

    path = f'dataset/raw/curated/{dim}.json'
    old = json.loads(original(path))
    new = json.loads((ROOT/path).read_bytes())
    assert len(old) == len(new)
    for a, b in zip(old, new):
        assert a['subject_key'] == b['subject_key']
        if dim == 'volume' and a['subject_key'] == 'entity:water':
            expected = dict(a, display_eligible=False)
            assert b == expected  # Undocumented alternate stays undisplayed; no value/prose change.
        elif a['canonical_name'] not in names:
            assert a == b, f'Unrelated raw entry changed: {a["canonical_name"]}'

# Recompute only the seven changed quantities from their recorded inputs.
import math
from decimal import Decimal

def item(dim, name):
    matches = [x for x in json.loads((ROOT/f'exports/json/dimensions/{dim}.json').read_text())['items']
               if x['name'] == name]
    assert len(matches) == 1
    return matches[0]

def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-14), (actual, expected)

for name in ('Laptop screen area', 'Postage stamp face area'):
    x = item('area', name)
    q = x['qualifiers']
    close(x['value'], float(Decimal(q['width_mm']) * Decimal(q['height_mm']) * Decimal('1e-6')))
x = item('volume', 'Water molecule volume')
q = x['qualifiers']
close(x['value'], float(q['molar_mass_kg_mol']) /
      (float(q['density_kg_m3']) * float(q['avogadro_constant_mol_inverse'])))
x = item('volume', 'Escherichia coli cell volume')
q = x['qualifiers']
w, length = float(q['width_um'])*1e-6, float(q['total_length_um'])*1e-6
close(x['value'], math.pi*w*w*(length-w)/4 + math.pi*w**3/6)
close(float(q['cylinder_length_um']), float(q['total_length_um']) - float(q['width_um']))
close(float(q['cap_radius_um']), float(q['width_um'])/2)
x = item('volume', 'Human cell volume')
q = x['qualifiers']
close(x['value'], float(q['reported_mean_volume_um3'])*1e-18)
close(x['value'], math.pi*(float(q['equivalent_sphere_diameter_um'])*1e-6)**3/6)
for dim, name in [('area', 'Influenza virion surface area'), ('volume', 'Influenza virion volume')]:
    x = item(dim, name)
    q = x['qualifiers']
    radius = float(q['radius_nm'])*1e-9
    close(float(q['diameter_nm']), 2*float(q['radius_nm']))
    close(x['value'], 4*math.pi*radius**2 if dim == 'area' else 4*math.pi*radius**3/3)
print('All seven quantities reproduce from their qualifiers; equivalent cell geometry also agrees')
