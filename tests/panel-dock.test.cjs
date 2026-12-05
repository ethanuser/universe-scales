const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '..', 'js', 'panel-dock.js'), 'utf8');

class Classes {
    values = new Set();
    add(...v) { v.forEach(x => this.values.add(x)); }
    remove(...v) { v.forEach(x => this.values.delete(x)); }
    contains(v) { return this.values.has(v); }
    toggle(v, on) { (on ?? !this.values.has(v)) ? this.values.add(v) : this.values.delete(v); }
}
function element() {
    return {
        classList: new Classes(), dataset: {}, style: { setProperty() {} }, attributes: {},
        set innerHTML(v) {}, title: '', textContent: '',
        setAttribute(k, v) { this.attributes[k] = String(v); },
        addEventListener() {}, append() {}, setPointerCapture() {},
        querySelector() { return element(); }
    };
}

function load(stored = {}, width = 1280) {
    const storage = { ...stored };
    const body = element();
    const document = {
        body, documentElement: { style: { setProperty() {} } },
        createElement: element,
        querySelector: () => null, querySelectorAll: () => [],
        getElementById: () => null, addEventListener() {}
    };
    const window = { innerWidth: width, innerHeight: 800, addEventListener() {} };
    const context = {
        window, document, JSON,
        localStorage: { getItem: k => storage[k] ?? null, setItem: (k, v) => { storage[k] = String(v); } },
        getComputedStyle: () => ({ getPropertyValue: () => '56px' })
    };
    vm.runInNewContext(source, context);
    return { dock: window.PanelDock, body, storage };
}

test('new visitors start in auto-hide; an older shown panel becomes pinned', () => {
    assert.equal(load().dock.mode, 'auto');
    assert.equal(load({ 'scale-panel-hidden': 'false' }).dock.mode, 'pinned');
    assert.equal(load({ 'scale-panel-hidden': 'true' }).dock.mode, 'auto');
    assert.equal(load({ 'scale-panel-mode': 'float' }).dock.mode, 'float');
});

test('the panel button swaps pinned and auto-hide, and remembers it', () => {
    const { dock, body, storage } = load({ 'scale-panel-mode': 'pinned' });
    dock.toggle();
    assert.equal(dock.mode, 'auto');
    assert.equal(body.dataset.panelMode, 'auto');
    assert.equal(storage['scale-panel-mode'], 'auto');
    dock.toggle();
    assert.equal(dock.mode, 'pinned');
    assert.equal(storage['scale-panel-hidden'], 'false');
});

test('auto-hide opens on a selection and closes while the view moves', () => {
    const { dock, body } = load();
    dock.reveal();
    assert.ok(dock.open);
    assert.ok(body.classList.contains('is-panel-open'));
    dock.conceal();
    assert.ok(!dock.open);
});

test('a hidden card stays hidden until asked for, and docking returns to the last docked mode', () => {
    const { dock } = load({ 'scale-panel-mode': 'pinned' });
    dock.setMode('float');
    assert.ok(dock.open);
    dock.toggle();
    assert.ok(!dock.open);
    dock.reveal();
    assert.ok(!dock.open);
    dock.setSide('right');
    assert.equal(dock.side, 'right');
});

test('phones keep their sheet: selections do not slide a panel in', () => {
    const { dock } = load({}, 400);
    dock.reveal();
    assert.ok(!dock.open);
});

test('Options lists every panel mode and both sides', () => {
    const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
    for (const value of ['pinned', 'auto', 'float']) assert.match(html, new RegExp(`id="panel-mode-toggle"[\\s\\S]*data-value="${value}"`));
    for (const value of ['left', 'right']) assert.match(html, new RegExp(`id="panel-side-toggle"[\\s\\S]*data-value="${value}"`));
});
