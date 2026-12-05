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

function load(stored = {}, width = 1280, extra = {}) {
    const storage = { ...stored };
    const body = element();
    const document = {
        body, documentElement: { style: { setProperty() {} } },
        createElement: element,
        querySelector: () => null, querySelectorAll: () => [],
        getElementById: () => null, addEventListener() {}
    };
    const timers = [];
    const window = {
        innerWidth: width, innerHeight: 800, addEventListener() {}, opened: [],
        Icons: { svg: name => `<svg>${name}</svg>` },
        ...extra,
        open(url) { const popup = { url, closed: false, close() { this.closed = true; }, addEventListener() {} }; this.opened.push(popup); return popup; }
    };
    const context = {
        window, document, JSON, timers,
        MutationObserver: class { observe() {} },
        requestAnimationFrame: fn => fn(),
        setInterval: fn => { timers.push(fn); return timers.length; }, clearInterval() {},
        localStorage: { getItem: k => storage[k] ?? null, setItem: (k, v) => { storage[k] = String(v); } },
        getComputedStyle: () => ({ getPropertyValue: () => '56px' })
    };
    vm.runInNewContext(source, context);
    return { dock: window.PanelDock, body, storage, window, timers };
}

test('new visitors start in auto-hide; an older shown panel becomes pinned', () => {
    assert.equal(load().dock.mode, 'auto');
    assert.equal(load({ 'scale-panel-hidden': 'false' }).dock.mode, 'pinned');
    assert.equal(load({ 'scale-panel-hidden': 'true' }).dock.mode, 'auto');
    assert.equal(load({ 'scale-panel-mode': 'float' }).dock.mode, 'float');
});

test('the pin in the panel swaps pinned and auto-hide, and remembers it', () => {
    const { dock, body, storage } = load({ 'scale-panel-mode': 'pinned' });
    dock.setPinned(false);
    assert.equal(dock.mode, 'auto');
    assert.equal(body.dataset.panelMode, 'auto');
    assert.equal(storage['scale-panel-mode'], 'auto');
    assert.ok(dock.open);
    dock.setPinned(true);
    assert.equal(dock.mode, 'pinned');
    assert.equal(storage['scale-panel-hidden'], 'false');
});

test('closing a pinned panel unpins it, and it reopens as auto-hide', () => {
    const { dock, storage } = load({ 'scale-panel-mode': 'pinned' });
    assert.ok(dock.open);
    dock.toggle();
    assert.equal(dock.mode, 'auto');
    assert.ok(!dock.open);
    assert.equal(storage['scale-panel-mode'], 'auto');
    dock.toggle();
    assert.ok(dock.open);
    assert.equal(dock.mode, 'auto');
    dock.setMode('side');
    assert.equal(dock.mode, 'auto');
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

test('a popped-out window hides the panel in the page and gives it back when closed', () => {
    const { dock, window, timers, storage } = load({ 'scale-panel-mode': 'pinned' });
    dock.setMode('window');
    assert.equal(dock.mode, 'window');
    assert.equal(window.opened[0].url, 'panel.html');
    assert.equal(storage['scale-panel-mode'], 'pinned');
    window.opened[0].close();
    timers.forEach(fn => fn());
    assert.equal(dock.mode, 'pinned');
});

test('where Picture-in-Picture windows exist, the panel gets an always-on-top one', async () => {
    const head = { append() {} };
    const pip = { closed: false, document: { head, createElement: () => ({}) }, addEventListener() {}, close() { this.closed = true; } };
    let setUp = null;
    const { dock, window } = load({ 'scale-panel-mode': 'auto' }, 1280, {
        documentPictureInPicture: { requestWindow: async () => pip },
        PanelWindowSetup: (win, host) => { setUp = [win, host]; win.PanelWindow = { show() {} }; }
    });
    dock.setMode('window');
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(dock.mode, 'window');
    assert.equal(setUp[0], pip);
    assert.equal(window.opened.length, 0);
});

test('the panel carries its own controls, so Options has no panel section', () => {
    const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
    assert.doesNotMatch(html, /panel-mode-toggle|panel-side-toggle/);
    for (const act of ['pin', 'side', 'float', 'window']) assert.match(source, new RegExp(`button\\('${act}'`));
});
