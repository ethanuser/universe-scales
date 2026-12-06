// Small interactive figures shown under an item's prose. An item opts in with
// `facts.interactive: <key>` in its description front matter; each key is a module registered
// below (or in js/interactives/*.js). A figure explains what the number means, how it arises or
// how it varies, never just its size: the explorer already shows size and comparison.
// Each module gets an empty <figure> and builds an SVG plus one control and a readout.
(function (root) {
    'use strict';
    const registry = new Map();
    const NS = 'http://www.w3.org/2000/svg';

    function register(key, mount) { registry.set(key, mount); }
    const keyOf = item => item?.facts?.interactive || null;

    // The figure for an item, or null when it has none.
    function figure(item, app) {
        const key = keyOf(item);
        const mount = registry.get(key);
        if (!mount) return null;
        const fig = document.createElement('figure');
        fig.className = 'item-interactive';
        fig.dataset.interactive = key;
        try { mount(fig, { item, app, ...helpers }); } catch (error) { console.error(error); return null; }
        root.UnitMath?.hydrate(fig);
        // The sources behind the figure's caption: facts.interactive_sources, same fields as citations.
        const sources = (item.facts?.interactive_sources || []).filter(c => /^https?:/.test(c.url || ''));
        if (sources.length) {
            const row = document.createElement('div');
            row.className = 'item-interactive__sources';
            // A sources icon, then one link per work: its name and, quieter, its year.
            const mark = document.createElement('span');
            mark.className = 'item-interactive__sources-icon';
            mark.innerHTML = root.Icons?.svg?.('library') || '';
            mark.title = 'Sources for this figure';
            mark.setAttribute('aria-label', 'Sources for this figure');
            row.append(mark);
            // One link per work: entries that differ only in page share a label.
            const seen = new Map();
            for (const c of sources) {
                const label = [c.author || c.publisher, c.year].filter(Boolean).join(' ');
                if (seen.has(label)) {
                    if (c.locator) seen.get(label).title += `; ${c.locator}`;
                    continue;
                }
                const a = document.createElement('a');
                a.href = c.url; a.target = '_blank'; a.rel = 'noopener noreferrer';
                const name = document.createElement('span');
                name.textContent = c.author || c.publisher || label;
                a.append(name);
                if (c.year && (c.author || c.publisher)) {
                    const year = document.createElement('span');
                    year.className = 'item-interactive__sources-year';
                    year.textContent = c.year;
                    a.append(' ', year);
                }
                a.title = [c.title, c.locator].filter(Boolean).join(', ');
                seen.set(label, a);
                row.append(a);
            }
            fig.append(row);
        }
        return fig;
    }

    // --- Helpers shared by the modules -----------------------------------------------------------
    const SUP = { '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' };
    // 1.23 × 10⁻²⁰ (three figures), or a plain number between 0.01 and 10000.
    function sci(value, digits = 3) {
        if (!Number.isFinite(value) || value === 0) return String(value);
        const exp = Math.floor(Math.log10(Math.abs(value)));
        if (exp >= -2 && exp <= 4) return String(Number(value.toPrecision(digits)));
        let mant = value / 10 ** exp;
        let e = exp;
        if (Math.abs(Number(mant.toFixed(digits - 1))) >= 10) { mant /= 10; e += 1; }
        return `${mant.toFixed(digits - 1)} × 10${String(e).split('').map(c => SUP[c]).join('')}`;
    }
    function svg(width, height, label) {
        const node = document.createElementNS(NS, 'svg');
        node.setAttribute('viewBox', `0 0 ${width} ${height}`);
        node.setAttribute('role', 'img');
        node.setAttribute('aria-label', label);
        node.classList.add('item-interactive__svg');
        return node;
    }
    function s(parent, tag, attrs = {}, text) {
        const node = document.createElementNS(NS, tag);
        for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
        if (text != null) node.textContent = text;
        parent?.append(node);
        return node;
    }
    // A labelled slider row; returns the input.
    function slider(fig, { label, min, max, step, value, onInput, format, texFormat }) {
        // The name and current value on one line, the slider full width under them.
        const row = document.createElement('label');
        row.className = 'item-interactive__control';
        const name = document.createElement('span');
        name.className = 'item-interactive__label';
        name.textContent = label;
        const input = document.createElement('input');
        Object.assign(input, { type: 'range', min, max, step, value });
        input.setAttribute('aria-label', label);
        const out = document.createElement('output');
        out.className = 'item-interactive__value';
        row.append(name, out, input);
        fig.append(row);
        // texFormat(v) gives [tex, plain]: the value is typeset like the card's other numbers.
        const update = () => {
            const v = Number(input.value);
            if (texFormat) math(out, ...texFormat(v));
            else out.textContent = format ? format(v) : v;
            onInput(v);
        };
        input.addEventListener('input', update);
        requestAnimationFrame(update);
        return input;
    }
    function caption(fig, html) {
        const cap = document.createElement('figcaption');
        cap.className = 'item-interactive__caption';
        cap.innerHTML = html;
        fig.append(cap);
        return cap;
    }
    function readout(fig) {
        const node = document.createElement('div');
        node.className = 'item-interactive__readout';
        node.setAttribute('aria-live', 'polite');
        fig.append(node);
        return node;
    }
    // Math in the figure, in MathJax like the rest of the card. math() is for values that change
    // (only the ×10ⁿ part and unit are typeset; digits are set in the math font); tex() is a
    // placeholder for fixed labels, typeset once by hydrate(fig).
    const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
    function math(el, texString, plain) {
        if (root.UnitMath) root.UnitMath.show(el, texString, esc(plain ?? texString));
        else el.textContent = plain ?? texString;
    }
    const tex = (texString, plain) => `<span class="unit-math" data-tex="${esc(texString)}">${esc(plain ?? texString)}</span>`;
    // 1.23 × 10⁻²⁰ as TeX, three figures.
    function sciTex(value, digits = 3) {
        if (!Number.isFinite(value) || value === 0) return String(value);
        let e = Math.floor(Math.log10(Math.abs(value)));
        let mant = value / 10 ** e;
        if (Math.abs(Number(mant.toFixed(digits - 1))) >= 10) { mant /= 10; e += 1; }
        if (e >= -2 && e <= 4) return String(Number(value.toPrecision(digits)));
        return `${mant.toFixed(digits - 1)}\\times 10^{${e}}`;
    }
    const helpers = { sci, sciTex, svg, s, slider, caption, readout, math, tex };

    root.ItemInteractives = { register, figure, keyOf, helpers };
})(typeof window !== 'undefined' ? window : globalThis);
