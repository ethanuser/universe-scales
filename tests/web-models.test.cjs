const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const { existsSync, readFileSync } = require('node:fs');
const path = require('node:path');
const test = require('node:test');

// Compressed copies from scripts/compress_web_models.mjs. A copy built from an older source is
// skipped by the loader (it falls back to the source GLB), so only integrity is required here;
// `node scripts/compress_web_models.mjs --check` reports stale copies.
const root = path.resolve(__dirname, '..');
const registry = JSON.parse(readFileSync(path.join(root, 'content/visualizations/models.json')));
const copies = JSON.parse(readFileSync(path.join(root, 'content/visualizations/models-web.json'))).models;
const glbJson = bytes => JSON.parse(bytes.subarray(20, 20 + bytes.readUInt32LE(12)));

test('web model copies exist, match their recorded hash and use meshopt', () => {
    const sources = new Map(registry.models.map(entry => [entry.src, entry]));
    let count = 0;
    for (const [src, web] of Object.entries(copies)) {
        assert.ok(sources.has(src), `${src} is not registered`);
        if (!web) continue;
        count++;
        assert.equal(web.src, src.replace('content/visualizations/models/', 'content/visualizations/models-web/'));
        assert.ok(existsSync(path.join(root, web.src)), `${web.src} is missing`);
        const bytes = readFileSync(path.join(root, web.src));
        assert.equal(bytes.length, web.bytes, web.src);
        assert.equal(createHash('sha256').update(bytes).digest('hex'), web.sha256, web.src);
        assert.ok(glbJson(bytes).extensionsUsed.includes('EXT_meshopt_compression'), web.src);
        assert.ok(bytes.length < sources.get(src).bytes, `${web.src} is not smaller than its source`);
    }
    assert.ok(count > 200);
});

test('copies keep the material extensions of their sources', () => {
    for (const id of ['wine-bottle', 'sketchfab-housefly-v2']) {
        const entry = registry.models.find(model => model.id === id);
        const json = glbJson(readFileSync(path.join(root, copies[entry.src].src)));
        assert.ok(json.extensionsUsed.includes('KHR_materials_transmission'), id);
    }
});

test('the site ships the meshopt decoder the loader imports', () => {
    const loader = readFileSync(path.join(root, 'js/experiences/models.js'), 'utf8');
    assert.match(loader, /setMeshoptDecoder\(MeshoptDecoder\)/);
    assert.ok(existsSync(path.join(root, 'js/vendor/three/addons/libs/meshopt_decoder.module.js')));
});
