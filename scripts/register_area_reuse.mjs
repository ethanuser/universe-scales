// Area items that reuse a Length model, without copying or changing any geometry.
//   node scripts/register_area_reuse.mjs [--check]
//
// In the Area explorer an item's slot is the side of a square of the listed area, sqrt(A).
// Each reuse rescales its Length model through measure_fraction so that what it shows is exact:
// - cross_section: a round object whose listed area is its cross-section, pi D^2 / 4. The model's
//   measured span (its Length diameter) is drawn at D = 2 sqrt(A / pi), so the disk it presents
//   head-on has exactly the listed area.
// - square: a cube seen face-on; its side is drawn at sqrt(A).
// - true_size: a listed surface area. The object is drawn at its real size (its Length value),
//   whose surface is the listed area; its outline is smaller than the square slot.
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const root = new URL('../', import.meta.url);
const registryPath = new URL('content/visualizations/models.json', root);
const originalText = fs.readFileSync(registryPath, 'utf8');
const registry = JSON.parse(originalText);
const listed = dimension => Object.fromEntries(JSON.parse(fs.readFileSync(
    new URL(`exports/json/dimensions/${dimension}.json`, root), 'utf8')).items.map(item => [item.name, item.value]));
const area = listed('area'), length = listed('length');

const reuses = [
    { sourceId: 'sketchfab-dna-helix', id: 'area-dna-helix-cross-section', name: 'DNA helix cross-section', length: 'DNA Helix Width',
        semantics: 'cross_section', pose: { pitch: 90 },
        note: 'The B-DNA segment from the Length entry, seen down its axis so the double helix shows its round cross-section: 2 nm across, an area of π(1 nm)² = 3.1e-18 square meters. The model is drawn at that width; the grooves wind around this circle.' },
    { sourceId: 'coronavirus-sars-cov-2', id: 'area-sars-cov-2-cross-section', name: 'SARS-CoV-2 virion cross-section', length: 'Virus',
        semantics: 'cross_section',
        note: 'NIAID\'s SARS-CoV-2 virion from the Length entry, drawn so its 91 nm envelope presents the listed cross-section, π(45.5 nm)². The spikes stand beyond that circle, so the whole silhouette is larger than the listed area.' },
    { sourceId: 'local-group-mcconnachie-3d', id: 'area-local-group-cross-section', name: 'Local Group cross-sectional area', length: 'Local Group',
        semantics: 'cross_section',
        note: 'The Local Group galaxies from the Length entry at their measured positions, drawn so the group\'s 10-million-light-year span is the diameter of a disk of the listed area. The group has no edge; the area is a characteristic cross-section, not a boundary.' },
    { sourceId: 'virgo-supercluster-2mrs-galaxies', id: 'area-virgo-supercluster-cross-section', name: 'Virgo Supercluster cross-sectional area', length: 'Virgo Supercluster',
        semantics: 'cross_section',
        note: 'The 2MASS Redshift Survey galaxies of the Virgo (Local) Supercluster from the Length entry, drawn so its 100-million-light-year span is the diameter of a disk of the listed area. The supercluster has no sharp edge; the area is a characteristic cross-section.' },
    { sourceId: 'volume-salt-grain', id: 'area-salt-grain-face', name: 'Grain of salt cross-section', semantics: 'square',
        pose: { pitch: 0, yaw: 0 },
        note: 'A salt crystal as a cube seen face-on, its face drawn with exactly the listed area: 1.963e-7 square meters, the cross-section of a 0.5 mm canning-salt grain, is a square 443 micrometers on a side. Real grains are chipped and rounded.' },
    { sourceId: 'sketchfab-red-blood-cell', id: 'area-red-blood-cell-surface', name: 'Red blood cell surface area', length: 'Red Blood Cell',
        semantics: 'true_size',
        note: 'The biconcave red blood cell from the Length entry at its true 8-micrometer diameter. Its membrane, both dimpled faces and the rim, totals the listed 140 square micrometers, about 40% more than a sphere of the same volume, which is why its outline looks much smaller than the area square.' },
    { sourceId: 'sand-atlas-caicos-ooid-80', id: 'area-sand-grain-surface', name: 'Grain of sand surface area', length: 'Grain of Sand',
        semantics: 'true_size',
        note: 'The micro-CT-derived Caicos ooid from the Length entry at the 1 mm grain size listed there. The listed 3 square millimeters is about the surface of a 1 mm sphere, πd²; the scanned grain\'s own surface differs with its shape. Its outline is smaller than the area square because the area wraps all the way around it.' },
    { sourceId: 'sketchfab-human-dennis-posed', id: 'area-human-skin', name: 'Human skin area', length: 'Human Height',
        semantics: 'true_size',
        note: 'The scanned adult man from the Length entry at his true 1.7 m height. An adult this size has about 1.7 square meters of skin (the listed value; formulas such as Mosteller\'s give 1.7-1.9 m² from height and weight), wrapped around the whole body, so his outline is far smaller than the area square.' },
];

const errors = [];
for (const c of reuses) {
    const source = registry.models.find(m => m.id === c.sourceId);
    if (!source) { errors.push(`Missing source ${c.sourceId}`); continue; }
    const A = area[c.name];
    if (!(A > 0)) { errors.push(`Missing Area value ${c.name}`); continue; }
    const presentation = { ...(source.presentation || {}) };
    let ratio;   // slot units per drawn source reference span
    if (c.semantics === 'cross_section') ratio = Math.sqrt(A) / (2 * Math.sqrt(A / Math.PI));
    else if (c.semantics === 'square') ratio = 1;
    else {
        if (!(length[c.length] > 0)) { errors.push(`Missing Length value ${c.length}`); continue; }
        ratio = Math.sqrt(A) / length[c.length];
    }
    // For sources whose reference_size spans their Length value (not the slot), keep that span.
    presentation.measure_fraction = (presentation.measure_fraction ?? 1) * ratio;
    for (const key of ['layout_width_factor', 'display_extent_factor', 'focus_scale_factor'])
        presentation[key] = Number(((presentation[key] ?? 1) / ratio).toFixed(4));
    Object.assign(presentation, c.pose || {});
    delete presentation.container;
    const entry = structuredClone(source);
    Object.assign(entry, { id: c.id, matches: { area: [c.name] }, note: c.note, presentation,
        reference: 'content/visualizations/models/sources/area-reuse.md',
        license_files: [...new Set([...(source.license_files || []), 'sources/area-reuse.md'])],
        area_semantics: c.semantics, volume_semantics: 'not_a_volume_measurement', closed_volume_checked: false });
    delete entry.replaces;
    entry.processing = { ...(entry.processing || {}), area_calibration: { script: 'scripts/register_area_reuse.mjs',
        source_model_id: c.sourceId, listed_area_m2: A, semantics: c.semantics, slot_per_reference_span: ratio } };
    const index = registry.models.findIndex(m => m.id === c.id);
    if (index === -1) registry.models.push(entry); else registry.models[index] = entry;
}
const names = new Set();
for (const entry of registry.models) for (const name of entry.matches?.area || []) {
    if (names.has(name)) errors.push(`Duplicate Area mapping: ${name}`);
    names.add(name);
}
if (errors.length) throw new Error(errors.join('\n'));
// Same text as the Python registry writers (json.dumps indent 2, ASCII escapes).
const text = JSON.stringify(registry, null, 2).replace(/[\u007f-\uffff]/g,
    c => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0')) + '\n';
if (process.argv.includes('--check')) {
    if (JSON.stringify(JSON.parse(originalText)) !== JSON.stringify(registry))
        throw new Error('Area reuse registry is stale: run node scripts/register_area_reuse.mjs');
} else {
    fs.writeFileSync(registryPath, text);
    // Let Python write the final text so numbers match the other registry writers (1e-08, not 1e-8).
    execFileSync('python3', ['-c', 'import json,sys;p=sys.argv[1];d=json.load(open(p));open(p,"w").write(json.dumps(d,indent=2)+"\\n")',
        registryPath.pathname]);
}
console.log(`${reuses.length} Area model reuses`);
