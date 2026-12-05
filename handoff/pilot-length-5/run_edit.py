"""Gemini edit pass: turn the first draft into a museum plaque, keeping only sourced claims."""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
for raw in sorted((HERE / 'prose').glob('*.raw.txt')):
    slug = raw.name.removesuffix('.raw.txt')
    draft = json.loads(json.loads(raw.read_text().split('\n--- stderr ---')[0])['response'])
    facts = json.loads((HERE / 'facts' / f'{slug}.json').read_text())
    prompt = f"""Edit this museum-plaque description of "{facts['item']}" for Universe Scales, a site that places
things on a scale of lengths. The reader is curious but not a physicist.

Rules:
- At most 4 sentences and at most 95 words.
- Open with the most vivid, concrete idea: what this length is and why it is interesting, not
  bookkeeping (uncertainties, analysis method details, which data set, PDG editions).
- Explain every technical term in plain words or leave it out. At most one markdown link, kept
  from the draft or none.
- Use only claims present in the draft or the fact sheet, and keep a [^n] marker (the sheet's
  citation id) after each claim it supports, after the punctuation.
- No middle dots, bullets or em dashes. Do not repeat the value's digits more than once.

Also write summary_short: one plain sentence, no markers, at most 25 words.

DRAFT
{draft['prose']}

FACT SHEET
{json.dumps(facts, ensure_ascii=False)}
"""
    print(slug, 'editing', flush=True)
    r = subprocess.run(['agy', '-p', prompt, '--model', 'Gemini 4 Neon (XHigh)', '--output-format', 'json',
                        '--json-schema', str(HERE / 'schema-edit.json'), '--print-timeout', '0s'],
                       cwd=HERE / 'prose', capture_output=True, text=True)
    out = json.loads(json.loads(r.stdout)['response'])
    merged = dict(draft, prose=out['prose'], summary_short=out['summary_short'], first_draft=draft['prose'])
    payload = json.loads(raw.read_text().split('\n--- stderr ---')[0])
    payload['response'] = json.dumps(merged, ensure_ascii=False)
    (HERE / 'prose' / f'{slug}.raw.txt').write_text(json.dumps(payload, ensure_ascii=False))
    print(slug, 'done', len(out['prose'].split()), 'words', flush=True)
