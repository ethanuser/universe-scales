// Reuse already licensed assets without copying or changing any model geometry.
// node scripts/register_volume_reuse.mjs [--check]
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { measureVolume, readScene } from './mesh_volume.mjs';

const root = new URL('../', import.meta.url);
const registryPath = new URL('content/visualizations/models.json', root);
const originalText = fs.readFileSync(registryPath, 'utf8');
const registry = JSON.parse(originalText);
const original = JSON.stringify(registry);
const reference = 'content/visualizations/models/sources/volume-reuse.md';
const configs = [
    { sourceId: 'sand-atlas-caicos-ooid-80', id: 'volume-sand-atlas-ooid', name: 'Grain of sand volume',
        hash: 'fa38bd147e40a1b3fb36c296f9611701b691b1884c0f9516063e17cbf6643e13', extent: 1.9,
        note: 'A micro-CT-derived Caicos carbonate ooid (Sand Atlas particle 00080), uniformly rescaled to the representative volume listed here. The enclosed volume of the existing smoothed surface, not its longest dimension or bounding box, sets the scale. This is not the original scanned grain\'s measured volume, nor a quartz grain; sand has no universal shape. Original vertices, faces and materials are unchanged from the credited Length asset.' },
    { sourceId: 'sketchfab-red-blood-cell', id: 'volume-educational-rbc', name: 'Red blood cell volume',
        hash: '775b9af388386acab5eec230407e8f4b2771ef442bda21f0072a02b23f6eab2c', extent: 2.3,
        note: 'IMU eLearning\'s existing biconcave red-blood-cell teaching model, not a microscopy reconstruction. The enclosed mesh volume is uniformly scaled to the listed representative 90 femtoliters. No geometry is redrawn; its shape is illustrative and individual cells vary. This uses mesh volume, not the cube of the cell diameter. The separate Length entry remains calibrated by diameter.' },
    { sourceId: 'measured-great-pyramid', id: 'volume-measured-great-pyramid', name: 'Great Pyramid of Giza volume',
        hash: '89e571391fe0b91722b546b16732abd36f5aae81ba263abfcb6c20eda7213b13', extent: 1.9, representation: 'measured_reconstruction',
        note: 'The same surveyed pyramid as the Length entry (base 230.33 m, original height 146.6 m), whose solid encloses one third of base area times height, 2.59 million cubic meters. It is scaled by under 0.1% to the listed 2.6 million. This is the original smooth-cased envelope; it ignores the internal chambers and the casing and capstone since removed.' },
];
// Volume items defined as a sphere of a stated diameter reuse the Length model drawn at that
// diameter: (6V/pi)^(1/3) of the listed volume. Item name -> Length model id.
const spheres = [
    { sourceId: 'nasa-sun-as-betelgeuse', id: 'volume-betelgeuse-sphere', name: 'Betelgeuse volume',
        note: 'Betelgeuse as a sphere of the listed volume, 764 solar radii across its radius (Joyce et al. 2020), the same estimate as the Length entry: about 1.06e12 m across, wide enough to swallow the orbit of Mars. The texture is the Sun recolored; Betelgeuse\'s real surface is dominated by a few giant convection cells, and its size changes as it pulsates.' },
    { sourceId: 'virgo-supercluster-2mrs-galaxies', id: 'volume-virgo-supercluster-sphere', name: 'Virgo Supercluster volume',
        note: 'Galaxies of the Virgo (Local) Supercluster from the 2MASS Redshift Survey, as in the Length entry, drawn so its roughly 100-million-light-year span is the diameter of a sphere holding the listed volume. The real supercluster is flattened and irregular, so the sphere is a size comparison, not its measured boundary.' },
    { sourceId: 'orion-nebula-volume', id: 'volume-orion-nebula-sphere', name: 'Orion Nebula volume',
        note: 'The Orion Nebula emission model from the Length entry, drawn so its 24-light-year extent is the diameter of a sphere holding the listed volume. The listed figure is an order of magnitude: the nebula has no sharp edge and its depth along our line of sight is uncertain.' },
    { sourceId: 'local-group-mcconnachie-3d', id: 'volume-local-group-sphere', name: 'Local Group volume',
        note: 'Local Group galaxies at their catalogued 3D positions (McConnachie 2012), from the Length entry, drawn so the group\'s span is the diameter of a sphere holding the listed characteristic volume. The group has no defined boundary; the spherical volume is a convention.' },
    { sourceId: 'observable-universe-wmap', id: 'volume-observable-universe-sphere', name: 'Observable universe volume',
        note: 'The observable universe as in the Length entry, a sphere 93 billion light-years across with the WMAP microwave sky at its edge, drawn at the diameter of a sphere holding the listed volume. It is a derived cosmological volume, not a surface.' },
];
// Volume items drawn at their true physical size rather than as a sphere: the Milky Way disk is a
// 100,000-ly cylinder, far wider than its V^(1/3) slot. It is alone at that scale, so it overlaps nothing.
const listed = Object.fromEntries(JSON.parse(fs.readFileSync(new URL('exports/json/dimensions/volume.json', root), 'utf8'))
    .items.map(item => [item.name, item.value]));
const KPC = 3.0856775814913673e19;
const trueScale = [
    { sourceId: 'milky-way-nasa-concept', id: 'volume-milky-way-disk', name: 'Milky Way disk volume', unit: KPC, extent: 6,
        note: 'The Milky Way map from the Length entry, drawn at its true size: the listed volume is a cylinder 100,000 light-years across and 1,000 light-years thick, so the disk is about six times wider than the cube root of its volume, the span other items use. The thickness is a representative value for the thin disk of stars; the bulge, halo and dark matter are not included.' },
];
const measurements = [];
for (const c of configs) {
    const source = registry.models.find(m => m.id === c.sourceId);
    if (!source) throw new Error(`Missing source ${c.sourceId}`);
    const file = new URL(source.src, root);
    if (createHash('sha256').update(fs.readFileSync(file)).digest('hex') !== c.hash || source.sha256 !== c.hash)
        throw new Error(`Source changed: re-audit ${c.sourceId}`);
    const stats = measureVolume(await readScene(file));
    const entry = structuredClone(source);
    entry.id = c.id;
    entry.matches = { volume: [c.name] };
    entry.reference = reference;
    entry.note = c.note;
    entry.representation = c.representation ?? (c.sourceId.startsWith('sand') ? 'data-derived' : 'illustration');
    entry.volume_semantics = 'closed_mesh_volume_scaled_to_representative_quantity';
    entry.closed_volume_checked = true;
    entry.presentation = { ...source.presentation, reference_size: stats.referenceSize,
        layout_width_factor: c.extent, display_extent_factor: c.extent, focus_scale_factor: c.extent };
    delete entry.presentation.measure_axis;
    delete entry.presentation.measure_fraction;
    entry.processing = { ...entry.processing };
    entry.processing.operations = (entry.processing.operations || []).filter(op => !op.startsWith('Normalize scanned maximum extent'));
    entry.processing.operations.push('Uniformly normalize the enclosed source mesh volume to the representative Volume datum at render time');
    entry.processing.volume_calibration = { script: 'scripts/register_volume_reuse.mjs',
        source_model_id: c.sourceId, source_glb_sha256: c.hash, ...stats,
        method: 'Signed tetrahedral sum after source node transforms; one connected, consistently oriented closed shell; seam copies welded only for topology. No geometry edits. Self-intersection is not certified by this topology check.' };
    const index = registry.models.findIndex(m => m.id === c.id);
    if (index === -1) registry.models.push(entry); else registry.models[index] = entry;
    measurements.push({ id: c.id, ...stats });
}
for (const c of spheres) {
    const source = registry.models.find(m => m.id === c.sourceId);
    if (!source || (source.geometry !== 'sphere' && !source.presentation?.reference_size))
        throw new Error(`Missing source or reference size ${c.sourceId}`);
    const entry = structuredClone(source);
    Object.assign(entry, { id: c.id, matches: { volume: [c.name] }, reference, note: c.note,
        volume_semantics: 'sphere_of_listed_volume', closed_volume_checked: false });
    // reference_size spans V^(1/3); a sphere of volume V is (6/pi)^(1/3) times wider. Sphere
    // geometry already gets that factor from the renderer.
    entry.presentation = source.geometry === 'sphere' ? { ...source.presentation } : { ...source.presentation,
        measure_fraction: (source.presentation.measure_fraction ?? 1) * Math.cbrt(Math.PI / 6) };
    if (source.geometry === 'sphere') entry.volume_semantics = 'analytic_sphere';
    const index = registry.models.findIndex(m => m.id === c.id);
    if (index === -1) registry.models.push(entry); else registry.models[index] = entry;
}
for (const c of trueScale) {
    const source = registry.models.find(m => m.id === c.sourceId);
    if (!source || !listed[c.name]) throw new Error(`Missing source or value ${c.sourceId}`);
    const entry = structuredClone(source);
    Object.assign(entry, { id: c.id, matches: { volume: [c.name] }, reference, note: c.note,
        volume_semantics: 'true_scale_cylinder', closed_volume_checked: false });
    // reference_size spans V^(1/3) in model units, so the model keeps its physical scale.
    entry.presentation = { ...source.presentation, reference_size: Math.cbrt(listed[c.name]) / c.unit,
        layout_width_factor: c.extent, display_extent_factor: c.extent, focus_scale_factor: c.extent * 1.1, pitch: 70 };
    delete entry.presentation.measure_fraction;
    const index = registry.models.findIndex(m => m.id === c.id);
    if (index === -1) registry.models.push(entry); else registry.models[index] = entry;
}
const jupiter = registry.models.find(m => m.id === 'nasa-jupiter');
if (!jupiter || jupiter.geometry !== 'sphere' || jupiter.volume_semantics !== 'analytic_sphere')
    throw new Error('Jupiter spherical calibration changed');
if (!jupiter.matches.volume.includes('Jupiter volume')) jupiter.matches.volume.push('Jupiter volume');
const matches = new Set();
for (const entry of registry.models) for (const name of entry.matches?.volume || []) {
    if (matches.has(name)) throw new Error(`Duplicate Volume mapping: ${name}`);
    matches.add(name);
}
if (process.argv.includes('--check')) {
    if (original !== JSON.stringify(registry)) throw new Error('Volume calibration registry is stale');
} else {
    // Preserve unrelated entry formatting and escaped prose. Only update this batch.
    const updated = new Map(registry.models.filter(m => [...configs, ...spheres, ...trueScale].some(c => c.id === m.id) || m.id === 'nasa-jupiter')
        .map(m => [m.id, m]));
    const serialize = entry => JSON.stringify(entry, null, 2).split('\n').map(line => '    ' + line).join('\n');
    let text = originalText.replace(/^    \{\n[\s\S]*?^    \}(,?)/gm, (block, comma) => {
        let entry;
        try { entry = JSON.parse(comma ? block.slice(0, -1) : block); } catch { return block; }
        const next = updated.get(entry.id);
        if (!next) return block;
        updated.delete(entry.id);
        return JSON.stringify(entry) === JSON.stringify(next) ? block : serialize(next) + comma;
    });
    if (updated.size) text = text.replace(/\n  \],\n  "coverage_gaps"/, ',\n' + [...updated.values()].map(serialize).join(',\n') + '\n  ],\n  "coverage_gaps"');
    if (JSON.stringify(JSON.parse(text)) !== JSON.stringify(registry)) throw new Error('Registry formatting merge failed');
    fs.writeFileSync(registryPath, text);
}
console.log(JSON.stringify(measurements, null, 2));
