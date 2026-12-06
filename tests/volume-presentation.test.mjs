import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';
import { readScene } from '../scripts/mesh_volume.mjs';
import { Box3, Vector3 } from '../js/vendor/three/three.module.min.js';

const url = path => new URL('../' + path, import.meta.url);
const read = path => JSON.parse(fs.readFileSync(url(path)));
const models = read('content/visualizations/models.json').models;
const items = read('exports/json/dimensions/volume.json').items;
const matching = name => models.filter(entry => entry.matches?.volume?.includes(name));

async function displayedExtent(name) {
    const matches = matching(name);
    assert.equal(matches.length, 1, name);
    const entry = matches[0];
    const scene = await readScene(url(entry.src));
    const extent = new Box3().setFromObject(scene, true).getSize(new Vector3());
    const pose = entry.presentation;
    const referenceSize = pose.reference_size || extent[pose.measure_axis];
    const baseSize = Math.cbrt(items.find(item => item.name === name).value);
    return extent.multiplyScalar(baseSize / (referenceSize * (pose.measure_fraction || 1)));
}

function within(actual, expected, tolerance) {
    assert.ok(Math.abs(actual - expected) < tolerance, `${actual} not within ${tolerance} of ${expected}`);
}

test('drink containers use exterior dimensions, not the cube roots of their fill capacities', async () => {
    const can = await displayedExtent('Soda can volume');
    const bottle = await displayedExtent('Wine bottle');
    within(can.y, 0.12222, 1e-5);
    within(can.x, 0.066, 1e-5);
    within(can.z, 0.066, 1e-5);
    within(bottle.y, 0.298, 1e-3);
    within(bottle.x, 0.075, 1e-3);
    assert.ok(bottle.y > can.y * 2 && bottle.x > can.x);
});

test('Volume uses the Length human scan at a 1.7 metre standing height', async () => {
    const entry = matching('Human body volume')[0];
    const length = models.find(model => model.matches?.length?.includes('Human Height'));
    assert.equal(entry.src, length.src);
    assert.equal(entry.closed_volume_checked, false);
    within((await displayedExtent('Human body volume')).y, 1.7, 1e-4);
});

test('only the canonical bathtub is selectable and mapped to a model', () => {
    assert.deepEqual(items.filter(({ name }) => /bathtub/i.test(name)).map(({ name }) => name), ['Bathtub']);
    assert.equal(matching('Bathtub').length, 1);
    assert.equal(matching('Bathtub volume').length, 0);
});

test('golf ball volume is shown at the minimum regulation exterior diameter', async () => {
    const diameter = 1.68 * 0.0254;
    const extent = await displayedExtent('Golf ball volume');
    for (const axis of ['x', 'y', 'z']) within(extent[axis], diameter, 0.00001);
    const item = items.find(item => item.name === 'Golf ball volume');
    within(item.value, Math.PI * diameter ** 3 / 6, 0.00000001);
});
