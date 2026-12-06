import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import test from 'node:test';
import { readScene, measureVolume } from '../scripts/mesh_volume.mjs';

const url = path => new URL('../' + path, import.meta.url);
const json = path => JSON.parse(fs.readFileSync(url(path)));

test('Mediterranean water mesh is closed, retains measured depths, and needs only uniform calibration', async () => {
    const registry = json('content/visualizations/models.json');
    const items = json('exports/json/dimensions/volume.json').items;
    const item = items.find(({ name }) => name === 'Mediterranean Sea volume');
    const entry = registry.models.find(model => model.matches?.volume?.includes(item.name));
    const file = url(entry.src);
    assert.equal(createHash('sha256').update(fs.readFileSync(file)).digest('hex'), entry.sha256);
    const survey = measureVolume(await readScene(file));
    assert.equal(survey.boundaryEdges, 0);
    assert.equal(survey.components, 1);
    assert.equal(survey.triangles, entry.triangle_count);
    assert.ok(entry.bytes < 1_100_000 && survey.triangles < 36_000);
    assert.ok(Math.abs(survey.volume / entry.presentation.reference_size ** 3 - 1) < 1e-9);
    assert.ok(Math.abs(survey.volume / entry.processing.source_grid_volume_m3 - 1) < .01);
    assert.ok(Math.abs(Math.cbrt(item.value / survey.volume) - 1) < .012);
    assert.ok(survey.extent[0] > 3_600_000 && survey.extent[0] < 3_700_000);
    assert.ok(survey.extent[1] > 4_700 && survey.extent[1] < 4_800);
    assert.ok(survey.extent[2] > 1_600_000 && survey.extent[2] < 1_800_000);
});
