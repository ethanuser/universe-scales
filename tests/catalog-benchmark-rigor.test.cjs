const assert = require('node:assert/strict');
const { existsSync } = require('node:fs');
const path = require('node:path');
const { test } = require('node:test');

function item(dimension, id) {
    const { items } = require(`../exports/json/dimensions/${dimension}.json`);
    const observation = items.find(entry => entry.id === `obs:${dimension}:${id}`);
    assert.ok(observation, `${dimension}: missing ${id}`);
    return observation;
}

const horizonVolume = 3.57e80;
const gravitationalConstant = 6.67430e-11;
const megaparsec = 3.085677581e22;
const criticalDensity = hubble => 3 * (hubble * 1000 / megaparsec) ** 2
    / (8 * Math.PI * gravitationalConstant);
const sig = (value, digits) => Number(value.toPrecision(digits));

test('cosmic counts keep their observation IDs and distinguish baryons from relic particles', () => {
    const baryons = item('counts', 'entity-observable-universe-atoms-count');
    const relics = item('counts', 'entity-observable-universe-total-particles-count');
    assert.equal(baryons.name, 'Baryons in the observable universe');
    assert.equal(relics.name, 'Relic photons and neutrinos in the observable universe');
    assert.equal(baryons.value, sig(0.02237 * criticalDensity(100) * horizonVolume / 1.67262e-27, 1));
    assert.equal(relics.value, sig(411 * (1 + 9 / 11) * 1e6 * horizonVolume, 3));
    for (const entry of [baryons, relics]) {
        const file = `counts_${entry.name.toLowerCase().replaceAll(' ', '_')}.jpg`;
        assert.ok(existsSync(path.join(__dirname, '../images', file)));
        assert.ok(existsSync(path.join(__dirname, '../images/thumbs', file)));
    }
});

test('observable mass uses the matter fraction rather than the baryon fraction or dark energy', () => {
    const matter = item('mass', 'entity-universe');
    assert.equal(matter.value, sig(0.315 * criticalDensity(67.4) * horizonVolume, 2));
    assert.equal(matter.value_type, 'derived');
});

test('PCIe bandwidth uses the link format for each generation, not bidirectional rates', () => {
    const gen5 = item('information-rate', 'entity-pcie-5-x16');
    const gen6 = item('information-rate', 'entity-pcie-6-x16');
    assert.equal(gen5.value, Math.round(32e9 * 16 * (128 / 130)));
    assert.equal(gen6.value, 64e9 * 16 * (236 / 256));
});

test('ALICE temperature converts the direct-photon inverse slope, not a claimed peak', () => {
    const plasma = item('temperature', 'entity-lhc-quark-gluon-plasma-temperature');
    const electronvolt = 1.602176634e-19;
    const boltzmann = 1.380649e-23;
    assert.equal(plasma.value, sig(297e6 * electronvolt / boltzmann, 3));
    assert.equal(plasma.value_type, 'derived');
});

test('carbon dioxide conductivity uses the 300 K column', () => {
    const carbonDioxide = item('thermal-conductivity', 'entity-co2-thermal-conductivity');
    assert.equal(carbonDioxide.value, sig(16.8 / 1000, 3));
    assert.match(carbonDioxide.facts.source_trace.source_basis, /300 K and 100 kPa/);
});
