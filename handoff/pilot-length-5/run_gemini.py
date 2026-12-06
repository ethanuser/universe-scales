"""Gemini (agy, Neon XHigh) reviews each Codex fact sheet and writes the prose from it."""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
guide = (REPO / 'DESCRIPTION_STYLE_GUIDE.md').read_text()
current = {c['name']: c for c in json.loads((HERE / 'current.json').read_text())}
only = set(sys.argv[1:])
for sheet in sorted((HERE / 'facts').glob('*.json')):
    slug = sheet.stem
    if only and slug not in only:
        continue
    facts = json.loads(sheet.read_text())
    item = facts.get('item')
    prompt = f"""You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "{item}", and the item's current description.

Step 1, review: check every citation, fact and derivation line in the sheet for accuracy against
your own knowledge of the physics and of the named sources. Mark each "ok", "wrong" (say what is
wrong) or "unclear". Be strict: a wrong number or a misattributed quote is "wrong".

Step 2, write the prose (the item's main description) from the sheet only:
- Follow the style guide below: a concise museum plaque, 3 to 5 sentences, about 70 to 120 words.
- Every factual claim must come from a fact marked ok in your review; add nothing from outside
  the sheet. Put the citation marker [^n] (the sheet's citation id) right after the sentence or
  clause the source supports, after punctuation, like "...across.[^1]". Several: "[^1][^2]".
- Do not restate the value's digits more than once; the page already shows the value.
- Plain words first; explain any technical term in context. At most one markdown link, only
  for a term worth a deeper look, and never to a cited source.
- Never use the middle dot or bullet characters. No em dashes.

Return JSON matching the schema.

STYLE GUIDE
{guide}

CURRENT DESCRIPTION
{current.get(item, {}).get('description', '')}

FACT SHEET
{json.dumps(facts, indent=1, ensure_ascii=False)}
"""
    (HERE / 'prose' / f'{slug}.prompt.md').write_text(prompt)
    print(f'{slug}: running', flush=True)
    result = subprocess.run(['agy', '-p', prompt, '--model', 'Gemini 4 Neon (XHigh)', '--output-format', 'json',
                             '--json-schema', str(HERE / 'schema.json'), '--print-timeout', '0s'],
                            cwd=HERE / 'prose', capture_output=True, text=True)
    (HERE / 'prose' / f'{slug}.raw.txt').write_text(result.stdout + '\n--- stderr ---\n' + result.stderr)
    print(f'{slug}: exit {result.returncode}', flush=True)
