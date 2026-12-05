"""Write content/descriptions/length/<slug>.md from a fact sheet (Codex) and its prose (Gemini).
Citations Gemini marked wrong are dropped, and prose citing them is refused."""
import json, pathlib, re, sys, yaml
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
INTERACTIVE = {'planck-length': 'planck-probe', 'quark': 'quark-resolution', 'weak-force-range': 'weak-yukawa',
               'tau-compton-wavelength': 'tau-squeeze', 'proton-radius': 'proton-radius-history'}
KEYS = ('id', 'tier', 'publisher', 'year', 'title', 'url', 'locator', 'quote', 'figure')

def parse_prose(raw):
    text = raw.split('\n--- stderr ---')[0].strip()
    data = json.loads(text)
    for key in ('result', 'response', 'output', 'text'):
        if isinstance(data, dict) and key in data and 'prose' not in data:
            inner = data[key]
            data = json.loads(inner) if isinstance(inner, str) else inner
    return data

FIGURE = {'Planck length': 'planck-length', 'weak force': 'weak-force-range', 'tau': 'tau-compton-wavelength',
          'quark': 'quark', 'proton': 'proton-radius'}
extra = json.loads((HERE / 'extra/interactive-sources.json').read_text())
fig_sources = {}
def add_source(slug, c):
    if c and c.get('url') and c['url'] not in {x['url'] for x in fig_sources.setdefault(slug, [])}:
        fig_sources[slug].append({k: c[k] for k in KEYS if k != 'id' and c.get(k) not in (None, '')})
for claim in extra['claims']:
    add_source(FIGURE.get(claim.get('figure')), claim.get('citation'))
for name, cites in extra['background_sources'].items():
    for c in (cites if isinstance(cites, list) else [cites]):
        add_source(FIGURE.get(name, name), c)
meas = json.loads((HERE / 'extra/proton-measurements.json').read_text())
meas = meas if isinstance(meas, list) else meas.get('measurements', [])
SHORT = {'Jefferson Lab recoil polarimetry': 'JLab', 'Mainz initial-state radiation': 'Mainz ISR', 'Maisenbacher and Wirthl': 'Maisenbacher'}
measurements = [{'label': SHORT.get(re.sub(r'\s*\(.*\)$', '', m['label']), re.sub(r'\s*\(.*\)$', '', m['label'])), 'year': m['year'], 'value_fm': m['value_fm'],
                 'sigma_fm': m['sigma_fm'], 'method': m['method'], 'url': (m.get('citation') or {}).get('url')}
                for m in meas]

problems = []
for sheet in sorted((HERE / 'facts').glob('*.json')):
    slug = sheet.stem
    facts = json.loads(sheet.read_text())
    raw = HERE / 'prose' / f'{slug}.raw.txt'
    if not raw.exists():
        problems.append(f'{slug}: no prose yet'); continue
    prose = parse_prose(raw.read_text())
    wrong = {int(m.group(1)) for r in prose['review'] if r['verdict'] == 'wrong'
             for m in [re.match(r'citation\s+(\d+)', r['target'], re.I)] if m}
    cites = [{k: c[k] for k in KEYS if c.get(k) not in (None, '')} for c in facts['citations'] if c['id'] not in wrong]
    used = {int(n) for n in re.findall(r'\[\^(\d+)\]', prose['prose'])}
    missing = used - {c['id'] for c in cites}
    if missing:
        problems.append(f'{slug}: prose cites {sorted(missing)} which are missing or marked wrong'); continue
    if re.search('[·•—]', prose['prose']):
        problems.append(f'{slug}: prose has a middle dot, bullet or em dash'); continue
    front = {'dimension': 'length', 'item_name': facts['item'], 'summary_short': prose['summary_short'],
             'content_status': 'curated',
             'facts': {'citations': cites, 'derivation': facts.get('derivation', []),
                       'assumptions': facts.get('assumptions', []), 'interactive': INTERACTIVE.get(slug),
                       'interactive_sources': fig_sources.get(slug, [])}}
    if slug == 'proton-radius':
        front['facts']['measurements'] = measurements
    text = '---\n' + yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=1000) + '---\n\n' + prose['prose'].strip() + '\n'
    (REPO / 'content/descriptions/length' / f'{slug}.md').write_text(text)
    print(f'{slug}: written ({len(cites)} citations, {len(wrong)} dropped)')
for p in problems:
    print('PROBLEM', p)
sys.exit(1 if problems else 0)
