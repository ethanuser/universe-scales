const test = require('node:test');
const assert = require('node:assert/strict');
const { rank } = require('../js/item-search.js');

const items = [
    { name: 'Large Hadron Collider Ring', description: 'A particle accelerator ring near Geneva.' },
    { name: 'International Space Station', description: 'Crewed orbital laboratory.' },
    { name: 'Tyrannosaurus Rex SUE', description: 'A famous fossil skeleton.' },
    { name: 'Galaxy Diameter', description: 'The span of the Milky Way.' },
    { name: 'Burj Khalifa', description: 'The tallest building in the world.' },
    { name: 'Bennu', description: 'A near-Earth asteroid, roughly round but with a ridge at its equator.' }
];
const top = query => rank(items, query)[0]?.item.name;

test('names, initials, synonyms, plurals and descriptions all find items', () => {
    assert.equal(top('lhc'), 'Large Hadron Collider Ring');
    assert.equal(top('iss'), 'International Space Station');
    assert.equal(top('t rex'), 'Tyrannosaurus Rex SUE');
    assert.equal(top('dinosaur'), 'Tyrannosaurus Rex SUE');
    assert.equal(top('galaxies'), 'Galaxy Diameter');
    assert.equal(top('tallest building'), 'Burj Khalifa');
    assert.equal(top('Space-Station'), 'International Space Station');
});

test('description matches need word starts and rank below name matches', () => {
    assert.ok(!rank(items, 't rex').some(result => result.item.name === 'Bennu'));
    const results = rank(items, 'milky way');
    assert.equal(results[0].item.name, 'Galaxy Diameter');
    assert.equal(rank(items, 'zzz').length, 0);
});

test('scale bands name length, area and volume by equivalent length', () => {
    const { band } = require('../js/item-search.js');
    assert.equal(band(1.7, 'length').label, 'Human scale');
    assert.equal(band(1.4e9, 'length').label, 'Stars and solar systems');
    assert.equal(band(1e21, 'length').label, 'Galactic');
    assert.equal(band(1.8, 'area').label, 'Human scale');
    assert.equal(band(1e-27, 'volume').label, 'Atoms and molecules');
    assert.equal(band(0, 'length').label, 'No value yet');
});

test('other dimensions group by powers of a thousand', () => {
    const { band, groups } = require('../js/item-search.js');
    assert.equal(band(2.5e6, 'energy').label, 'Millions');
    assert.equal(band(0.5, 'energy').label, 'Thousandths');
    assert.equal(band(1e40, 'energy').label, '10³⁹ to 10⁴²');
    const runs = groups([{ value: 2 }, { value: 900 }, { value: 4000 }, { value: 5e6 }], 'energy');
    assert.deepEqual(runs.map(run => [run.label, run.indices]), [['Ones to hundreds', [0, 1]], ['Thousands', [2]], ['Millions', [3]]]);
});

test('sweet bell pepper exports as a sourced zero and has a picker band', () => {
    const { items } = require('../exports/json/dimensions/scoville.json');
    const { band } = require('../js/item-search.js');
    const { itemLevel } = require('../js/item-status.js');
    const bell = items.find(item => item.name === 'Sweet bell pepper');
    assert.equal(bell.value, 0);
    assert.equal(itemLevel(bell), 1);
    assert.deepEqual(band(bell.value, 'scoville'), { key: 'zero', label: 'No heat', range: '0 SHU' });
});

test('the shoe size and IQ model exports as a sourced, zero correlation', () => {
    const { items } = require('../exports/json/dimensions/correlation.json');
    const { band } = require('../js/item-search.js');
    const { itemLevel } = require('../js/item-status.js');
    const model = items.find(item => item.id === 'obs:correlation:scenario-correlation-shoe-size-and-iq');
    assert.equal(model.value, 0);
    assert.equal(model.value_type, 'derived');
    assert.equal(itemLevel(model), 1);
    assert.deepEqual(band(model.value, 'correlation'), { key: 'zero', label: 'No linear correlation', range: '|r| = 0' });
});

test('powers of ten render with superscript digits, and one for ten to the zero', () => {
    const { power } = require('../js/item-search.js');
    assert.equal(power(-35), '10⁻³⁵');
    assert.equal(power(16), '10¹⁶');
    assert.equal(power(0), '1');
});

test('item completeness rises with description, source, model and review', () => {
    const { itemLevel } = require('../js/item-status.js');
    const full = 'x'.repeat(200), source = 'https://example.org/a';
    assert.equal(itemLevel({ description: 'Short.', source }), 0);
    assert.equal(itemLevel({ description: full }), 0);
    assert.equal(itemLevel({ description: full, sources: [{ url: 'repo://dataset/raw/a.yaml' }] }), 0);
    assert.equal(itemLevel({ description: full, source }), 1);
    assert.equal(itemLevel({ description: full, sources: [{ url: source }] }, true), 2);
    assert.equal(itemLevel({ description: 'Short.', owner_reviewed: true }), 3);
});

test('dimension completeness needs breadth for Complete and review for Reviewed', () => {
    const { dimensionLevel } = require('../js/item-status.js');
    assert.equal(dimensionLevel({ items: 50, drafted: 5, reviewed: 0 }), 0);
    assert.equal(dimensionLevel({ items: 50, drafted: 50, reviewed: 0 }), 1);
    assert.equal(dimensionLevel({ items: 258, drafted: 258, reviewed: 0 }), 2);
    assert.equal(dimensionLevel({ items: 258, drafted: 258, reviewed: 258 }), 3);
});

test('dimension status file matches the dataset', () => {
    require('node:child_process').execFileSync('node', ['scripts/build_status.cjs', '--check'], { cwd: require('node:path').join(__dirname, '..') });
});
