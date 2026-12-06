// 3-way JSON merge for a conflicted file: node json3.cjs <path> (run in the repo). Objects merge key by key,
// lists of {id} objects merge by id; true clashes keep ours and are printed.
// 3-way JSON merge of a conflicted file in the cwd repo: node json3.cjs <path>. Prefers ours on true conflicts.
const { execFileSync } = require('child_process'); const fs = require('fs');
const f = process.argv[2]; const show = s => JSON.parse(execFileSync('git', ['show', `:${s}:${f}`]).toString());
const [base, ours, theirs] = [1, 2, 3].map(show); const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const isObj = v => v && typeof v === 'object' && !Array.isArray(v); let clashes = 0;
function merge(b, o, t, p) {
  if (eq(t, b)) return o; if (eq(o, b) || eq(o, t)) return t;
  if (Array.isArray(o) && Array.isArray(t) && [...o, ...t].every(x => isObj(x) && 'id' in x)) {
    const bm = new Map((Array.isArray(b) ? b : []).map(x => [x.id, x])), tm = new Map(t.map(x => [x.id, x]));
    const out = o.filter(x => tm.has(x.id) || !bm.has(x.id)).map(x => merge(bm.get(x.id), x, tm.get(x.id), `${p}[${x.id}]`));
    const om = new Set(o.map(x => x.id));
    for (const x of t) if (!om.has(x.id) && !bm.has(x.id)) out.push(x);
    return out; }
  if (isObj(o) && isObj(t)) { const out = {}; const bb = isObj(b) ? b : {};
    for (const k of new Set([...Object.keys(o), ...Object.keys(t)])) {
      const v = merge(bb[k], o[k], t[k], `${p}.${k}`); if (v !== undefined) out[k] = v; } return out; }
  clashes++; console.error(`clash at ${p} (kept ours)`); return o;
}
fs.writeFileSync(f, JSON.stringify(merge(base, ours, theirs, ''), null, 2) + '\n'); console.log(`${f}: merged, ${clashes} clashes`);
