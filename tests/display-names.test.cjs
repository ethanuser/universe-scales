const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');

test('model and item names never use middle dots or bullets as separators', () => {
    const registry = JSON.parse(fs.readFileSync(path.join(root, 'content/visualizations/models.json')));
    for (const model of registry.models) {
        for (const label of [model.display_label, model.presentation?.display_label].filter(Boolean))
            assert.doesNotMatch(label, /[·•]/, model.id);
    }
    for (const file of fs.readdirSync(path.join(root, 'exports/frontend')).filter(f => f.endsWith('.yaml'))) {
        const names = fs.readFileSync(path.join(root, 'exports/frontend', file), 'utf8').match(/^\s*-?\s*name: .*$/gm) || [];
        for (const name of names) assert.doesNotMatch(name, /[·•]/, `${file}: ${name}`);
    }
});

test('2.5 and 25 Gigabit Ethernet use different catalog image pairs in the chart and editor', () => {
    const appSource = fs.readFileSync(path.join(root, 'js/script.js'), 'utf8');
    const editorSource = fs.readFileSync(path.join(root, 'js/editor.js'), 'utf8');
    const context = { document: { addEventListener() {} }, window: {} };
    vm.runInNewContext(`${appSource}\n${editorSource}\nglobalThis.app = Object.create(UniversalScales.prototype);\nglobalThis.editor = Object.create(ItemEditor.prototype);`, context);
    context.app.currentDimension = 'information-rate';
    context.editor.app = context.app;
    for (const [name, stem] of [
        ['2.5 Gigabit Ethernet', 'information_rate_2_5_gigabit_ethernet'],
        ['25 Gigabit Ethernet', 'information_rate_25_gigabit_ethernet']
    ]) {
        assert.equal(context.app.getImagePath(name), `images/${stem}`);
        assert.equal(context.editor.getCurrentImagePath({ name }), `images/${stem}`);
        assert.ok(fs.existsSync(path.join(root, 'images', `${stem}.jpg`)));
        assert.ok(fs.existsSync(path.join(root, 'images/thumbs', `${stem}.jpg`)));
    }
});
