const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '../js/script.js'), 'utf8');
const context = { document: { addEventListener() {} } };
vm.runInNewContext(`${source}\nglobalThis.TestApp = UniversalScales;`, context);

function appFor(dimension, units) {
    const app = Object.create(context.TestApp.prototype);
    app.currentDimension = dimension;
    app.currentUnit = units[0].name;
    app.dimensionData = { units, items: [{ value: 1 }] };
    app.notationMode = 'scientific';
    app.formatNumber = value => String(value);
    app.formatter = { formatLinearNumber: value => String(value) };
    return app;
}

test('conversion list excludes the selected and deleted units', () => {
    const units = [
        { name: 'meters', conversion_factor: 1 },
        { name: 'centimeters', conversion_factor: 100 },
        { name: 'kilometers', conversion_factor: 0.001 }
    ];
    const app = appFor('length', units);
    app.editor = { unitOverrides: { length: { 2: { isDeleted: true } } } };
    assert.deepEqual(Array.from(app.getAvailableUnits(), unit => unit.name), ['meters', 'centimeters']);
    assert.equal(app.formatValueInUnit(1.7, units[1]), '170');
});

test('decibel entries convert intensity rather than using a linear factor', () => {
    const units = [
        { name: 'watts per square meter', conversion_factor: 1 },
        { name: 'decibels', special_conversion: 'sound_intensity_db' }
    ];
    const app = appFor('sound-intensity', units);
    assert.equal(app.formatValueInUnit(1e-6, units[1]), '60');
});

test('mathematical notation remains markup when the selected unit is decibels', () => {
    const units = [
        { name: 'decibels', special_conversion: 'sound_intensity_db', symbol: 'dB' },
        { name: 'watts per square meter', conversion_factor: 1, symbol: 'W/m^2' }
    ];
    const app = appFor('sound-intensity', units);
    app.notationMode = 'mathematical';
    app.formatNumber = () => '1\u00d710<sup>-6</sup>';
    assert.match(app.formatValueInUnitHTML(1e-6, units[1]), /10<sup>-6<\/sup>/);
    assert.doesNotMatch(app.formatValueInUnitHTML(1e-6, units[1]), /&lt;sup&gt;/);
});

function fakeElement(tag) {
    return {
        tag, className: '', hidden: false, children: [], attrs: {}, parentNode: {},
        classList: { set: new Set(), add(c) { this.set.add(c); }, remove(c) { this.set.delete(c); } },
        setAttribute(k, v) { this.attrs[k] = String(v); }, removeAttribute(k) { delete this.attrs[k]; },
        querySelector() { return null; }, contains(node) { return node === this; },
        append(child) { this.children.push(child); }, after(node) { this.next = node; }, remove() { this.removed = true; }
    };
}

test('other units open in place under the value, on a click, and stay open for the next item', () => {
    context.document.createElement = fakeElement;
    context.window = {};
    const app = appFor('length', [
        { name: 'meters', conversion_factor: 1 },
        { name: 'centimeters', conversion_factor: 100 },
        { name: 'kilometers', conversion_factor: 0.001 }
    ]);
    app.typesetMathIfReady = () => {};
    const anchor = fakeElement('div');
    const list = app.enableUnitConversions(anchor, 2);
    const toggle = anchor.children[0];
    assert.equal(anchor.next, list);
    assert.equal(list.hidden, true);
    assert.equal(toggle.attrs['aria-expanded'], 'false');
    assert.match(list.innerHTML, /centimeters/);
    assert.doesNotMatch(list.innerHTML, />meters</);
    anchor.onclick({ target: toggle, stopPropagation() {} });
    assert.equal(list.hidden, false);
    assert.equal(toggle.attrs['aria-expanded'], 'true');
    // The next item's value opens with its list already showing; a second call replaces the first list.
    const next = app.enableUnitConversions(anchor, 3);
    assert.equal(list.removed, true);
    assert.equal(next.hidden, false);
});
