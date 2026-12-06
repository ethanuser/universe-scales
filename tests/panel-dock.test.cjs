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
        requestAnimationFrame: fn => fn(), queueMicrotask: fn => fn(),
        setInterval: fn => { timers.push(fn); return timers.length; }, clearInterval() {},
        localStorage: { getItem: k => storage[k] ?? null, setItem: (k, v) => { storage[k] = String(v); } },
        getComputedStyle: () => ({ getPropertyValue: () => '56px' })
    };
    vm.runInNewContext(source, context);
    return { dock: window.PanelDock, body, storage, window, timers };
}

test('new visitors get an unpinned docked card; the old Pinned mode becomes a pinned docked card', () => {
    const fresh = load().dock;
    assert.equal(fresh.mode, 'auto');
    assert.ok(!fresh.pinned);
    assert.ok(!fresh.open);
    const old = load({ 'scale-panel-mode': 'pinned' }).dock;
    assert.equal(old.mode, 'auto');
    assert.ok(old.pinned);
    assert.ok(old.open);
    assert.ok(load({ 'scale-panel-hidden': 'false' }).dock.pinned);
    assert.equal(load({ 'scale-panel-mode': 'float' }).dock.mode, 'float');
});

test('the pin is a flag on the card, docked or floating, and is remembered', () => {
    const { dock, body, storage } = load();
    dock.setPinned(true);
    assert.ok(dock.pinned);
    assert.ok(body.classList.contains('is-panel-pinned'));
    assert.equal(storage['scale-panel-pinned'], 'true');
    dock.setMode('float');
    assert.ok(dock.pinned);
    dock.setPinned(false);
    assert.equal(storage['scale-panel-pinned'], 'false');
});

test('an unpinned card hides when the explorer lets go; a pinned one stays', () => {
    for (const mode of ['auto', 'float']) {
        const { dock, body } = load({ 'scale-panel-mode': mode });
        dock.reveal();
        assert.ok(dock.open);
        assert.ok(body.classList.contains('is-panel-open'));
        dock.conceal();
        assert.ok(!dock.open);
        dock.setPinned(true);
        dock.conceal();
        assert.ok(dock.open);
    }
});

test('closing the card keeps where it is, and the next selection opens it again', () => {
    const { dock } = load({ 'scale-panel-mode': 'float', 'scale-panel-pinned': 'true' });
    assert.ok(dock.open);
    dock.toggle();
    assert.equal(dock.mode, 'float');
    assert.ok(!dock.open);
    dock.reveal();
    assert.ok(dock.open);
    dock.setSide('right');
    assert.equal(dock.side, 'right');
});

test('the card can be glass or solid, remembered', () => {
    const { dock, body, storage } = load();
    assert.ok(dock.glass);
    assert.equal(body.dataset.panelGlass, 'on');
    dock.setGlass(false);
    assert.equal(body.dataset.panelGlass, 'off');
    assert.equal(storage['scale-panel-glass'], 'false');
    assert.ok(!load({ 'scale-panel-glass': 'false' }).dock.glass);
});

test('phones keep their sheet: selections do not slide a panel in', () => {
    const { dock } = load({}, 400);
    dock.reveal();
    assert.ok(!dock.open);
});

test('a popped-out window hides the card in the page; closing it leaves the card closed where it was', () => {
    const { dock, window, timers, storage } = load({ 'scale-panel-mode': 'float' });
    dock.setMode('window');
    assert.equal(dock.mode, 'window');
    assert.equal(window.opened[0].url, 'panel.html');
    assert.equal(storage['scale-panel-mode'], 'float');
    window.opened[0].close();
    timers.forEach(fn => fn());
    assert.equal(dock.mode, 'float');
    assert.ok(!dock.open);
    dock.reveal();
    assert.ok(dock.open);
});

test('where Picture-in-Picture windows exist, the panel gets an always-on-top one', async () => {
    const head = { append() {} };
    const pip = { closed: false, document: { head, createElement: () => ({}) }, addEventListener() {}, close() { this.closed = true; } };
    let setUp = null;
    const { dock, window } = load({}, 1280, {
        documentPictureInPicture: { requestWindow: async () => pip },
        PanelWindowSetup: (win, host) => { setUp = [win, host]; win.PanelWindow = { show() {} }; }
    });
    dock.setMode('window');
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(dock.mode, 'window');
    assert.equal(setUp[0], pip);
    assert.equal(window.opened.length, 0);
});

test('with Any size chosen, the window is a plain pop-up even where Picture-in-Picture exists', () => {
    const { dock, window } = load({ 'scale-panel-window': 'popup' }, 1280, {
        documentPictureInPicture: { requestWindow: async () => { throw new Error('not used'); } }
    });
    dock.setMode('window');
    assert.equal(dock.mode, 'window');
    assert.equal(window.opened.length, 1);
});

test('the panel carries its own controls, so Options has no panel section', () => {
    const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
    assert.doesNotMatch(html, /panel-mode-toggle|panel-side-toggle/);
    for (const act of ['pin', 'side', 'float', 'window']) assert.match(source, new RegExp(`button\\('${act}'`));
});
