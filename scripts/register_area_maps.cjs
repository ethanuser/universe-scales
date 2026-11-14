const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { createHash } = require('node:crypto');
const root = path.resolve(__dirname, '..');

// Probe the actual loader in isolation: older loaders overwrite every raster's
// calibrated dimensions with the planetary projection's rectangle. Never publish
// diagrams into that runtime. The lead can fix the loader, then run this script.
async function supportsDiagramDimensions(diagrams) {
    const context = { module: { exports: {} }, console,
        fetch: async () => ({ ok: true, json: async () => ({ entries: diagrams }) }) };
    vm.createContext(context);
    vm.runInContext(fs.readFileSync(path.join(root,'js/experiences/area-maps.js'),'utf8'),context);
    const catalog = new context.module.exports.Catalog();
    await catalog.ready;
    return diagrams.every(entry => {
        const loaded = catalog.entry({ name: entry.name });
        return loaded?.width === entry.width && loaded?.height === entry.height;
    });
}

async function main() {
const planets = JSON.parse(fs.readFileSync(path.join(root,'content/visualizations/area-maps/manifest.json')));
const entries = [...planets.entries];
const geographyPath = path.join(root,'handoff/area-gis/entries.json');
if (!process.argv.includes('--planets-only') && fs.existsSync(geographyPath)) {
    for (const entry of JSON.parse(fs.readFileSync(geographyPath))) {
        if (!entry.id || !entry.name || !/^https:\/\//.test(entry.source) || !entry.license ||
            !entry.license_url || !entry.author || !entry.note || !entry.geojson)
            throw Error('Incomplete map provenance: ' + entry.name);
        entries.push(entry);
    }
}
const diagramsPath = path.join(root,'handoff/area2/entries.json');
if (!process.argv.includes('--planets-only') && fs.existsSync(diagramsPath)) {
    const diagrams = JSON.parse(fs.readFileSync(diagramsPath));
    for (const entry of diagrams) {
        if (!entry.id || !entry.name || !/^https:\/\//.test(entry.source) || !entry.license ||
            !entry.license_url || !entry.author || !entry.note || !entry.src ||
            !(entry.width > 0 && entry.height > 0) ||
            Math.abs(entry.raster_area_ratio-1) > .005 ||
            Math.abs(entry.area_difference_percent) > 10)
            throw Error('Incomplete diagram calibration/provenance: ' + entry.name);
        const bytes = fs.readFileSync(path.join(root,entry.src));
        if (bytes.length !== entry.bytes || createHash('sha256').update(bytes).digest('hex') !== entry.sha256)
            throw Error('Diagram hash/size mismatch: ' + entry.name);
    }
    if (await supportsDiagramDimensions(diagrams)) entries.push(...diagrams);
    else console.warn(diagrams.length+' diagrams staged but NOT registered: the Area loader overwrites PNG dimensions. See handoff/area2/REPORT.md.');
}
// The microwave sky (scripts/build_cmb_area_map.py) uses the planet maps' Equal Earth frame.
// So do the plan-view disks of scripts/build_disk_area_maps.py, which carry their own dimensions.
for (const skyPath of ['handoff/area-cmb/entries.json', 'handoff/area-disks/entries.json'].map(p => path.join(root, p))) {
    if (process.argv.includes('--planets-only') || !fs.existsSync(skyPath)) continue;
    for (const entry of JSON.parse(fs.readFileSync(skyPath))) {
        const bytes = fs.readFileSync(path.join(root,entry.src));
        if (!/^https:\/\//.test(entry.source) || !entry.license || !entry.author || !entry.note ||
            Math.abs(entry.raster_area_ratio-1) > .005 || bytes.length !== entry.bytes ||
            createHash('sha256').update(bytes).digest('hex') !== entry.sha256)
            throw Error('Incomplete sky map calibration/provenance: ' + entry.name);
        entries.push(entry);
    }
}
if (new Set(entries.map(e=>e.name)).size !== entries.length) throw Error('Duplicate map names');
const output = JSON.stringify({schema_version:1,entries},null,2)+'\n';
const file = path.join(root,'content/visualizations/area-maps.json');
if (process.argv.includes('--check')) {
    if (fs.readFileSync(file,'utf8') !== output) throw Error('Area map catalog is stale');
} else fs.writeFileSync(file,output);
console.log(entries.length+' sourced area maps');
}
if (require.main === module) main().catch(error => { console.error(error); process.exitCode=1; });
module.exports = { supportsDiagramDimensions };
