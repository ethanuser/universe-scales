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
        // The sources behind the figure, as superscripts that open in place (numbered after the
        // item's own citations). An entry's `for:` names the part it supports, an element marked
        // data-cite-for in the figure; the rest go after the figure's last label.
        const evidence = root.ItemEvidence;
        const sources = (item.facts?.interactive_sources || []).filter(c => /^https?:/.test(c.url || ''));
        if (sources.length && evidence) {
            const spots = new Map();
            for (const c of sources) {
                const id = evidence.citationIdFor(item, c);
                if (id == null) continue;
                const spot = (c.for && fig.querySelector(`[data-cite-for="${c.for}"]`)) ||
                    [...fig.querySelectorAll('.ix-k, .item-interactive__label, .ix-hint')].pop() || fig.lastElementChild;
                if (!spot) continue;
                const ids = spots.get(spot) || [];
                if (!ids.includes(id)) ids.push(id);
                spots.set(spot, ids);
            }
            for (const [spot, ids] of spots) spot.append(ids.map(id => `[^${id}]`).join(''));
            evidence.linkCitations(fig, item, { nested: true });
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
