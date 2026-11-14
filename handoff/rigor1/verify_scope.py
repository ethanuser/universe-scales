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

CHANGED = {'length', 'area', 'volume'}


def original(path):
    return subprocess.check_output(['git', 'show', f'HEAD:{path}'], cwd=ROOT)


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

with tempfile.TemporaryDirectory(prefix='rigor1-verification-') as tmp:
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
        print('Canonical observation, content, qualifier and source-link rows reproduce for all three dimensions')

assert (ROOT/'dataset/universe_scales.sqlite').read_bytes() == (ROOT/'exports/sqlite/universe_scales.sqlite').read_bytes()
print('Canonical and exported SQLite copies are byte-identical')
