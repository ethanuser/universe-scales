const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const { existsSync, readFileSync } = require('node:fs');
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

test('radiographic and background values report dose in the named absorber', () => {
    const chest = item('absorbed-dose', 'scenario-absorbed-dose-chest-x-ray');
    const outdoor = item('absorbed-dose', 'scenario-absorbed-dose-natural-background-in-one-year');
    const abdomen = item('absorbed-dose', 'scenario-absorbed-dose-abdominal-ct-scan');
    assert.equal(chest.value, 46e-6);
    assert.match(chest.qualifiers.scope, /Lungs/);
    assert.equal(outdoor.value, sig(49e-9 * 8760, 2));
    assert.match(outdoor.qualifiers.scope, /^Air/);
    assert.equal(abdomen.value, 12.01e-3);
    assert.match(JSON.stringify(abdomen.qualifiers), /liver/i);
});

test('entropy reports signed changes in the notes and avoids a duplicate salt sample', () => {
    const salt = item('entropy', 'scenario-entropy-dissolve-1mol-of-sodium-chloride');
    const perMole = item('entropy', 'entity-mole-protein-folding-entropy');
    const perMolecule = item('entropy', 'entity-single-protein-folding-entropy');
    assert.equal(salt.value, sig((3853 + 9041) / 298.15, 4));
    assert.ok(+perMole.qualifiers.signed_change_j_per_k < 0);
    assert.equal(perMolecule.value, sig(perMole.value / 6.02214076e23, 3));
    assert.ok(!require('../exports/json/dimensions/entropy.json').items
        .some(entry => entry.id === 'obs:entropy:scenario-entropy-dissolve-table-salt'));
});

test('Artemis I sound entry matches the historical measurement and credited asset', () => {
    const artemis = item('sound-intensity', 'entity-rocket-launch-pad-intensity');
    const assets = require('../content/visualizations/assets.json');
    const clip = assets.audio[artemis.name];
    assert.equal(artemis.name, 'Artemis I launch at 1.48 km');
    assert.equal(artemis.value, sig(1e-12 * 10 ** (136.1 / 10), 3));
    assert.equal(Number(artemis.qualifiers.receiver_distance_m), 1480);
    assert.match(clip.title, /NASA broadcast audio.*not the study/);
    const audio = readFileSync(path.join(__dirname, '..', clip.src));
    assert.equal(createHash('sha256').update(audio).digest('hex'), clip.sha256);
    const file = 'sound_intensity_artemis_i_launch_at_148_km.jpg';
    assert.ok(existsSync(path.join(__dirname, '../images', file)));
    assert.ok(existsSync(path.join(__dirname, '../images/thumbs', file)));
});

test('radiant power distinguishes incidence, emission, and receiving geometry', () => {
    const microwave = item('intensity', 'entity-cosmic-microwave-background-irradiance');
    const whiteDwarf = item('intensity', 'entity-sirius-b-surface-radiation');
    const outgoing = item('intensity', 'entity-earth-outgoing-thermal-radiation');
    const sigma = 5.670374419e-8;
    assert.equal(microwave.value, sig(sigma * 2.72548 ** 4, 4));
    assert.match(microwave.qualifiers.measurement, /one-sided incident/);
    assert.equal(whiteDwarf.value, sig(sigma * 25193 ** 4, 3));
    assert.match(whiteDwarf.qualifiers.measurement, /emitted flux/);
    assert.equal(outgoing.value, 240.2);
});

test('scale bias and uncertainty use reference load and certified mass fraction', () => {
    for (const id of ['analog-bathroom-scale', 'digital-bathroom-scale-on-a-70-kg-person']) {
        const scale = item('precision', 'scenario-precision-' + id);
        const { reference_load_kg, mean_reading_kg } = scale.qualifiers;
        assert.equal(Number(reference_load_kg), 25);
        assert.equal(scale.value, sig((reference_load_kg - mean_reading_kg) / reference_load_kg, 2));
    }
    const lead = item('precision', 'scenario-precision-parts-per-billion-laboratory-chemical-assay');
    assert.equal(lead.value, sig(0.081 / 18.303, 3));
    assert.equal(Number(lead.qualifiers.coverage_factor), 2);
    const overlay = item('precision', 'scenario-precision-semiconductor-overlay-accuracy');
    const timing = item('precision', 'scenario-precision-stopwatch-timing-a-100-m-sprint');
    assert.equal(overlay.value, sig(1.1e-9 / 0.033, 3));
    assert.equal(timing.value, sig((5.16 - 4.85) / 5.16, 2));
});

test('pressure distinguishes gauge readings and modeled central absolute pressure', () => {
    const pool = item('pressure', 'scenario-pressure-swimming-pool');
    const venus = item('pressure', 'scenario-pressure-venus-surface');
    const solar = item('pressure', 'scenario-pressure-sun-s-core');
    assert.equal(pool.value, sig(998.2 * 9.80665 * 2, 4));
    assert.match(pool.qualifiers.pressure_kind, /relative to the surface/);
    assert.equal(venus.value, sig(89.5 * 101325, 3));
    assert.match(venus.qualifiers.pressure_kind, /^absolute/);
    assert.equal(solar.value, sig(2.3492475e17 / 10, 4));
    assert.match(solar.qualifiers.pressure_kind, /centre/);
});

test('utility uses stated model coefficients for one-year population weights', () => {
    const row = item('utility', 'scenario-utility-england-eq5d5l-23245-one-year');
    assert.equal(row.value, sig(1 - (0.058 + 0.080 + 0.050 + 0.276 + 0.289), 3));
    assert.match(row.description, /one year/i);
});

test('disease rarity keeps named population and birth denominators separate', () => {
    const cf = item('disease-rarity', 'scenario-disease-rarity-cystic-fibrosis');
    const huntington = item('disease-rarity', 'scenario-disease-rarity-huntington-disease');
    const type1 = item('disease-rarity', 'scenario-disease-rarity-type-1-diabetes');
    const type2 = item('disease-rarity', 'scenario-disease-rarity-type-2-diabetes');
    assert.equal(cf.value, (345 + 28) / 2573293);
    assert.match(cf.qualifiers.measure, /birth prevalence/);
    assert.equal(huntington.value, 12.3 / 1e5);
    assert.match(huntington.qualifiers.measure, /diagnosed point prevalence/);
    assert.deepEqual([type1.value, type2.value], [0.0055, 0.086]);
    assert.equal(type1.qualifiers.population, type2.qualifiers.population);
    assert.equal(type1.qualifiers.reference_period, type2.qualifiers.reference_period);
});

test('Earth orbital acceleration and jerk use the same circular heliocentric reference', () => {
    const mu = 1.3271244e20;
    const au = 149597870700;
    const a = mu / au ** 2;
    const accel = item('acceleration', 'scenario-acceleration-earth-s-orbit-centripetal-around-sun');
    const j = item('jerk', 'scenario-jerk-earth-s-orbital-jerk-at-one-astronomical-unit');
    assert.equal(accel.value, sig(a, 4));
    assert.equal(j.value, sig(a * Math.sqrt(mu / au ** 3), 4));
    const g = item('acceleration', 'scenario-acceleration-earth-surface-gravity-1-g');
    assert.equal(g.value, 9.80665);
    const planck = item('acceleration', 'scenario-acceleration-planck-acceleration-theoretical-maximum');
    assert.equal(planck.name, 'Planck Acceleration');
    assert.match(planck.facts.source_trace.source_basis, /not .* upper bound/);
});

test('visual angle uses the angular side of one NIRCam module, not area', () => {
    const module = item('visual-angle', 'entity-jwst-nircam-module-field-of-view');
    assert.equal(module.value, 2.2 * Math.PI / (60 * 180));
    assert.match(module.qualifiers.measurement, /single-module side angle/);
    assert.ok(!require('../exports/json/dimensions/visual-angle.json').items
        .some(entry => entry.name === 'Car windshield from driver seat'));
});

test('area uses the chosen reference footprint, not an incidental silhouette', () => {
    const proton = item('area', 'entity-proton');
    const hydrogen = item('area', 'entity-hydrogen-atom');
    const field = item('area', 'scenario-football-field');
    const manhattan = item('area', 'entity-manhattan');
    assert.equal(proton.value, sig(Math.PI * (8.4075e-16) ** 2, 2));
    assert.match(proton.qualifiers.measurement, /not a cross section for scattering/);
    assert.equal(hydrogen.value, sig(Math.PI * (5.29177210544e-11) ** 2, 2));
    assert.equal(field.value, Math.round(360 * 160 * 0.3048 ** 2));
    assert.equal(manhattan.value, sig(22.66 * 1609.344 ** 2, 3));
});

test('counts keeps the cube orientation convention and the catalogue threshold', () => {
    const { items } = require('../exports/json/dimensions/counts.json');
    assert.ok(items.some(entry => entry.value === 5040 * 3 ** 6 && /2×2|2x2/.test(entry.name)));
    const starCut = item('counts', 'scenario-counts-naked-eye-stars');
    assert.equal(starCut.value, 5080);
    assert.match(starCut.name, /Bright Star Catalogue/);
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
