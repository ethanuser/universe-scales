const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const path = require('node:path');
const {createHash} = require('node:crypto');
const {supportsDiagramDimensions} = require('../scripts/register_area_maps.cjs');
const root = path.resolve(__dirname,'..');
const entries = JSON.parse(fs.readFileSync(path.join(root,'handoff/area2/entries.json')));

test('Flat Area diagrams pin assets, standard dimensions and explicit catalog corrections', () => {
    assert.equal(entries.length,11);
    assert.equal(new Set(entries.map(e=>e.name)).size,11);
    for (const e of entries) {
        const data=fs.readFileSync(path.join(root,e.src));
        assert.equal(createHash('sha256').update(data).digest('hex'),e.sha256,e.name);
        assert.equal(data.length,e.bytes);
        assert.ok(e.bytes<100000);
        assert.ok(e.source_dimensions_m.every(v=>v>0));
        assert.ok(Math.abs(e.raster_area_ratio-1)<1e-12,e.name);
        assert.ok(Math.abs(e.source_raster_area_ratio-1)<.002,e.name);
        assert.ok(Math.abs(e.area_difference_percent)<=10,e.name);
        assert.ok(Math.abs(e.uniform_linear_scale**2*e.source_area_m2/e.listed_area_m2-1)<1e-12);
        assert.match(e.source,/^https:\/\//);
        assert.ok(e.author && e.license_url && e.note.includes('scaled uniformly'));
    }
    // A5 shipped once rigor1 corrected its area to ISO 216; the laptop and stamp once rigor2 named them.
    for (const name of ['A5 sheet area','Laptop screen area','Postage stamp face area'])
        assert.ok(entries.some(e=>e.name===name),name);
});

test('Registration publishes diagrams only when the runtime retains their calibrated dimensions', async () => {
    const published=JSON.parse(fs.readFileSync(path.join(root,'content/visualizations/area-maps.json'))).entries;
    const supported=await supportsDiagramDimensions(entries);
    for (const e of entries) assert.equal(published.some(p=>p.id===e.id),supported,e.name);
});
