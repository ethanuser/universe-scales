const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '../js/experiences/journey.js'), 'utf8');
const sandbox = { globalThis: {}, module: { exports: {} } };
sandbox.globalThis = sandbox;
vm.runInNewContext(source, sandbox);
const { radialLayout, radialPlacement, radialFocus, RADIAL_SIZE } = sandbox.module.exports;
const { radialReturnPan } = sandbox.module.exports;

// A realistic spread: ~4 items per decade over 60 decades, with repeats and wide objects.
const items = [];
for (let i = 0; i < 240; i++) items.push({ name: `Item number ${i}`, value: 10 ** (-35 + i * 0.25 + 0.1 * Math.sin(i)) });
items.push({ name: 'Twin A', value: 8e-4 }, { name: 'Twin B', value: 8e-4 });
const widthFactor = item => (item.name.endsWith('7') ? 2.4 : 1);

test('radial placement is deterministic and keeps smaller objects nearer the center', () => {
    const a = radialPlacement(items, 1, { width: 1000, widthFactor });
    const b = radialPlacement(items.map(item => ({ ...item })), 1, { width: 1000, widthFactor });
    assert.deepEqual(a, b);
    const entries = radialLayout(items, -3, 1, { width: 1000, widthFactor });
    const near = entries.filter(e => e.item.value < 1e-4 && e.item.value > 1e-6);
    const far = entries.filter(e => e.item.value > 1e-2 && e.item.value < 1);
    const radius = e => Math.hypot(e.x - 500, e.center - 250);
    assert.ok(Math.max(...near.map(radius)) < Math.min(...far.map(radius)));
});

test('objects within a factor of 60 in size never overlap (boxes include labels)', () => {
    for (const exponent of [-10, -3.1, 0, 7.4, 21]) {
        const entries = radialLayout(items, exponent, 1, { width: 1000, widthFactor });
        const shown = entries.filter(e => e.size > 4 && e.size < 4000);
        for (let i = 0; i < shown.length; i++) for (let j = i + 1; j < shown.length; j++) {
            const [a, b] = [shown[i], shown[j]];
            if (Math.max(a.size, b.size) / Math.min(a.size, b.size) > 60) continue;
            const apart = a.rightEdge <= b.leftEdge || b.rightEdge <= a.leftEdge ||
                a.center + a.size * 0.5 <= b.center - b.size * 0.5 || b.center + b.size * 0.5 <= a.center - a.size * 0.5;
            assert.ok(apart, `${a.item.name} overlaps ${b.item.name} at zoom ${exponent}`);
        }
    }
});

test('the camera only zooms: screen radius scales with drawn size, focus follows the scale', () => {
    const one = radialLayout(items, 0, 1, { width: 1000 });
    const two = radialLayout(items, 1, 1, { width: 1000 });
    const k = 120;
    const ratio = Math.hypot(one[k].x - 500, one[k].center - 250) / Math.hypot(two[k].x - 500, two[k].center - 250);
    assert.ok(Math.abs(ratio - 10) < 1e-6);
    assert.ok(Math.abs(one[k].size / two[k].size - 10) < 1e-6);
    const index = radialFocus(items, Math.log10(items[150].value), 1, 1);
    assert.equal(index, 150);
    assert.ok(RADIAL_SIZE > 0);
});

test('prepared radial placement reuses dimensions without repeating registry lookups', () => {
    const options = { width: 1000, widthFactor, extentFactor: item => item === items[0] ? 1.2 : 1 };
    const placement = radialPlacement(items, 1, options);
    const expected = radialLayout(items, -3, 1, options);
    const actual = radialLayout(items, -3, 1, { width: 1000, placement,
        widthFactor() { throw new Error('presentation must already be prepared'); },
        extentFactor() { throw new Error('presentation must already be prepared'); } });
    assert.deepEqual(actual, expected);
});

test('inward zoom returns the origin monotonically in screen space and reaches exactly zero', () => {
    for (const exponent of [-35, -6, 7, 25]) {
        const point = { x: 1.8 * 10 ** exponent, y: -0.7 * 10 ** exponent };
        let lastDistance = Infinity;
        for (let step = 0; step <= 120; step++) {
            const current = exponent - step / 100;
            const pan = radialReturnPan(point, current, exponent);
            const distance = Math.hypot(pan.x, pan.y) * RADIAL_SIZE / 10 ** current;
            assert.ok(distance <= lastDistance + 1e-8, `origin moves away at ${current}`);
            lastDistance = distance;
            if (step >= 100) assert.deepEqual({ ...pan }, { x: 0, y: 0 });
        }
        assert.deepEqual({ ...radialReturnPan(point, exponent + 5, exponent) }, point);
    }
});

test('origin return is continuous at the selected scale and the end of its return', () => {
    const point = { x: 15, y: -23 }, epsilon = 1e-8;
    const start = radialReturnPan(point, 2 - epsilon, 2);
    const end = radialReturnPan(point, 1 + epsilon, 2);
    assert.ok(Math.hypot(start.x - point.x, start.y - point.y) < 1e-5);
    assert.ok(Math.hypot(end.x, end.y) < 1e-10);
});

test('a pan to an item\'s world point centers that item and shifts everything equally', () => {
    const placement = radialPlacement(items, 1, { width: 1000 });
    const k = 120, exponent = Math.log10(items[k].value);
    const pan = { x: placement[k].u * placement[k].length, y: placement[k].v * placement[k].length };
    const still = radialLayout(items, exponent, 1, { width: 1000, placement });
    const moved = radialLayout(items, exponent, 1, { width: 1000, placement, pan });
    assert.ok(Math.abs(moved[k].x - 500) < 1e-6 && Math.abs(moved[k].center - 250) < 1e-6);
    const dx = moved[110].x - still[110].x, dy = moved[110].center - still[110].center;
    for (const index of [100, 116, 124])
        assert.ok(Math.abs(moved[index].x - still[index].x - dx) < 1e-6 && Math.abs(moved[index].center - still[index].center - dy) < 1e-6);
});

test('culling uses the area actually shown, not just the viewBox', () => {
    const placement = radialPlacement(items, 1, { width: 1000 });
    const narrow = radialLayout(items, 0, 1, { width: 1000, placement });
    const wide = radialLayout(items, 0, 1, { width: 1000, placement,
        bounds: { left: -400, width: 1800, top: -200, height: 900 } });
    // Everything visible in the viewBox stays visible, and objects in the letterbox margins are mounted.
    narrow.forEach((entry, i) => { if (entry.visible) assert.ok(wide[i].visible); });
    assert.ok(wide.filter(e => e.visible).length > narrow.filter(e => e.visible).length);
    assert.ok(wide.some((e, i) => e.visible && !narrow[i].visible && (e.rightEdge < 0 || e.leftEdge > 1000 || e.center < 0 || e.center > 500)));
});

test('a tall stage spreads the ring vertically and a container sits at the origin around the rest', () => {
    const { radialAspect } = sandbox.module.exports;
    assert.equal(radialAspect(1000).key, 'wide');
    assert.equal(radialAspect(560, 0.9).key, 'narrow');
    const [sx, sy] = radialAspect(560, 1.9).stretch;
    assert.ok(sy > 1.2 && sx < 1);
    const largest = items.reduce((a, b) => (b.value > a.value ? b : a));
    const placement = radialPlacement(items, 1, { width: 560, aspectRatio: 1.9, container: item => item === largest });
    const index = items.indexOf(largest);
    assert.equal(placement[index].u, 0);
    assert.equal(placement[index].v, 0);
    assert.ok(placement[index].container);
    assert.equal(placement.filter(p => p.container).length, 1);
});

test('objects near a container\'s size fit, labels included, inside its outline', () => {
    const big = [...items, { name: 'Wide labelled ruler near the container', value: 3.6e25 }, { name: 'Container', value: 1e26 }];
    const container = item => item.name === 'Container';
    const placement = radialPlacement(big, 1, { width: 1000, container });
    const limit = 0.47 * 1e26;
    big.forEach((item, i) => {
        if (item.value < 1e26 / 40 || container(item)) return;
        const o = placement[i], s = o.length, x = o.u * s, y = o.v * s;
        const far = Math.max(...[y + s * o.box.top, y - s * o.box.bottom].map(cy => Math.hypot(Math.abs(x) + s * o.box.halfWidth, cy)));
        assert.ok(far <= limit * 1.0001, `${item.name} reaches ${(far / limit).toFixed(2)} of the container`);
    });
});

test('a container does not move objects far smaller than the ones placed around it', () => {
    const big = [...items, { name: 'Wide labelled ruler near the container', value: 3.6e25 }, { name: 'Container', value: 1e26 }];
    const plain = radialPlacement(big, 1, { width: 1000 });
    const held = radialPlacement(big, 1, { width: 1000, container: item => item.name === 'Container' });
    big.forEach((item, i) => {
        if (item.value > 1e26 / 8 / 60 / 60) return;
        assert.equal(held[i].u, plain[i].u, item.name);
        assert.equal(held[i].v, plain[i].v, item.name);
    });
});
