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

test('nuclear reference storage counts one reference copy for a haploid set', () => {
    const haploid = item('information', 'entity-human-haploid-genome-information');
    const diploid = item('information', 'entity-human-diploid-genome-information');
    assert.equal(haploid.value, 3054815472 * 2 / 8);
    assert.equal(diploid.value, 2 * haploid.value);
});

test('new reference-span benchmarks do not displace the maize and lungfish comparisons', () => {
    assert.equal(item('information', 'entity-wheat-genome-information').value, 14.5e9 / 4);
    assert.equal(item('information', 'entity-axolotl-genome-information').value, 32.4e9 / 4);
    item('information', 'entity-maize-genome-information');
    const lungfish = item('information', 'entity-lungfish-genome-information');
    assert.equal(lungfish.name, 'Australian lungfish genome');
});

test('pure brine molarity and lake salinity use final solution volume or mass respectively', () => {
    const brine = item('concentration', 'entity-saturated-brine-nacl');
    const lake = item('salinity', 'entity-lake-assal-salinity');
    assert.equal(brine.value, sig(0.2648 * 1197.8 / 58.44 * 1000, 3));
    assert.equal(lake.value, sig(0.350 / 1.25, 2));
});

test('source-defined motion limits retain their legacy observations rather than making duplicates', () => {
    const elevator = item('jerk', 'scenario-jerk-passenger-elevator-start');
    const train = item('jerk', 'scenario-jerk-passenger-train-station-departure');
    const robot = item('jerk', 'scenario-jerk-robot-arm-pick-and-place');
    assert.deepEqual([elevator.value, train.value, robot.value], [0.8, 0.5, 4500]);
    assert.ok([elevator, train, robot].every(entry => entry.value_type === 'derived'));
    assert.equal(require('../exports/json/dimensions/jerk.json').items
        .filter(entry => /robot-arm-pick-and-place/.test(entry.id)).length, 1);
});

test('Flow Rate exports one Amazon basin discharge at the existing ID', () => {
    const { items } = require('../exports/json/dimensions/flow-rate.json');
    assert.deepEqual(items.filter(entry => entry.name === 'Amazon River').map(entry => entry.id),
        ['obs:flow-rate:entity-flow-rate-amazon-river']);
});

test('water warming uses tabulated liquid entropy at the two stated temperatures', () => {
    const kettle = item('entropy', 'scenario-entropy-warm-kettle-water-10c');
    assert.equal(kettle.value, sig((0.43673 - 0.29646) * 1000, 5));
});

test('Scoville displays one Moruga Scorpion using the field-trial mean, not the hottest plant', () => {
    const { items } = require('../exports/json/dimensions/scoville.json');
    const moruga = item('scoville', 'entity-trinidad-moruga-scorpion-scoville');
    assert.equal(moruga.value, 1207764);
    assert.deepEqual(items.filter(entry => entry.name.includes('Trinidad Moruga Scorpion')), [moruga]);
});

test('rotor and station inertia report the defined mass sets and axes', () => {
    const rotor = item('moment-of-inertia', 'entity-helicopter-rotor-moi');
    const station = item('moment-of-inertia', 'entity-iss-moi');
    assert.equal(rotor.value, 4 * 231.7);
    assert.equal(station.value, 1.64e8);
    assert.match(station.qualifiers.axis, /Model z axis/);
});

test('physiological density uses one 2023 definition and preserves duplicated countries\' old IDs', () => {
    const dimension = 'physiological-density';
    const { items } = require('../exports/json/dimensions/physiological-density.json');
    assert.equal(items.length, 20);
    assert.equal(new Set(items.map(entry => entry.name)).size, 20);
    for (const entry of items) {
        const { data_year, population_people, arable_land_hectares } = entry.qualifiers;
        assert.equal(Number(data_year), 2023);
        assert.equal(entry.value, Math.round(100 * population_people / arable_land_hectares));
    }
    assert.equal(item(dimension, 'entity-physiological-density-rwanda:2').value, 1245);
    assert.equal(item(dimension, 'entity-physiological-density-japan:2').value, 3079);
});

test('micromort road comparisons share a passenger distance and use the kilometer rate', () => {
    const dimension = 'micromorts';
    for (const id of ['100-miles-by-car', 'bicycle-commute', 'motorcycle-commute']) {
        const row = item(dimension, 'scenario-micromorts-' + id);
        assert.equal(row.value, sig(row.qualifiers.source_rate_per_billion_passenger_km * 160.9344 / 1000, 3));
    }
});

test('brain cell count includes the separately displayed neuronal population', () => {
    const dimension = 'cell-count';
    const brain = item(dimension, 'entity-cell-count-the-human-brain');
    const neurons = item(dimension, 'scenario-cell-count-human-brain-neurons');
    assert.equal(brain.value, 171e9);
    assert.equal(neurons.value, 86e9);
    assert.equal(brain.value_type, 'derived');
});

test('specified and measured jerk examples preserve the three existing observation IDs', () => {
    const ids = ['city-bus-braking', 'wheelchair-start', 'roller-coaster-transition'];
    const entries = ids.map(id => item('jerk', 'scenario-jerk-' + id));
    assert.deepEqual(entries.map(entry => entry.value), [1, 0.181, 69]);
    assert.ok(entries.every(entry => entry.value_type === 'derived'));
});
