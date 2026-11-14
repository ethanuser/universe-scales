const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const path = require('node:path');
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
