"""Replace named Length items (length.yaml block and legacy_overrides entry) with a job branch's versions:
   python scripts/codex_merge/take_items.py <job-id> "Item" ["Item" ...]   (run in the review worktree)"""
import json, subprocess, sys
Y = 'dataset/raw/legacy_yaml/length.yaml'; O = 'dataset/raw/config/legacy_overrides.json'
branch, names = sys.argv[1], sys.argv[2:]
def show(p): return subprocess.run(['git', 'show', f'codex/{branch}:{p}'], capture_output=True, text=True, check=True).stdout
def blocks(text):
    lines = text.split('\n'); out = {}; i = 0
    while i < len(lines):
        if lines[i].startswith('- name: '):
            j = i + 1
            while j < len(lines) and lines[j] and (lines[j][0] == ' '): j += 1
            out[lines[i][8:].strip().strip('"\'')] = (i, j)
            i = j
        else: i += 1
    return lines, out
src_lines, src = blocks(show(Y))
cur_text = open(Y).read()
for n in names:
    lines, cur = blocks(cur_text)
    a, b = cur[n]; c, d = src[n]
    cur_text = '\n'.join(lines[:a] + src_lines[c:d] + lines[b:])
open(Y, 'w').write(cur_text)
ov = json.load(open(O)); bov = json.loads(show(O))
for n in names:
    if n in bov.get('length', {}): ov['length'][n] = bov['length'][n]
    else: ov['length'].pop(n, None)
open(O, 'w').write(json.dumps(ov, indent=2, ensure_ascii=False) + '\n')
print(branch, 'took', names)
