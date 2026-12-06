import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';
import { createHash } from 'node:crypto';
import { readScene, measureVolume } from '../scripts/mesh_volume.mjs';

const read = relative => JSON.parse(fs.readFileSync(new URL('../' + relative, import.meta.url)));

test('Lake Tahoe is a closed surveyed basin, not vertically exaggerated to reach the listed volume', async () => {
    const entries = read('content/visualizations/models.json').models.filter(
        model => model.matches?.volume?.includes('Lake Tahoe volume'));
    assert.equal(entries.length, 1);
    const [entry] = entries;
    const file = new URL('../' + entry.src, import.meta.url);
    assert.equal(createHash('sha256').update(fs.readFileSync(file)).digest('hex'), entry.sha256);
    const mesh = measureVolume(await readScene(file));
    assert.equal(mesh.components, 1);
    assert.equal(mesh.boundaryEdges, 0);
    assert.equal(mesh.triangles, entry.triangle_count);
    assert.ok(Math.abs(mesh.volume / entry.presentation.reference_size ** 3 - 1) < 1e-9);
    assert.ok(Math.abs(mesh.volume / entry.processing.source_grid_volume_m3 - 1) < .01);
    assert.ok(mesh.extent[1] > 490 && mesh.extent[1] < 501, 'surveyed depth, in metres');
    assert.ok(mesh.extent[2] > 33000 && mesh.extent[2] < 35000, 'north-south extent, in metres');
    const observation = read('exports/json/dimensions/volume.json').items.find(item => item.name === 'Lake Tahoe volume');
    assert.ok(Math.abs(Math.cbrt(observation.value / mesh.volume) - 1) < .01, 'only a small uniform adjustment');
    assert.match(observation.source, /^https:\/\/pubs\.usgs\.gov\//);
    assert.match(observation.description, /multibeam sonar survey/);
});
