// Unit symbols drawn as LaTeX (upright \mathrm, like the unit selector) wherever a unit is shown:
// values, the other-units list, the scale bar and unit symbols written after numbers in prose.
// Each symbol is typeset once by MathJax off screen and cached; every later use clones the result,
// so a label redrawn every frame (the scale bar) never waits on MathJax or flashes raw TeX.
// Until a symbol's first typesetting finishes, its plain HTML form shows.
(function (root) {
    'use strict';
    const escape = text => String(text).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);

    // 'kJ/(kg*K)' -> \mathrm{kJ}/(\mathrm{kg}\cdot\mathrm{K}); 'm^2' -> \mathrm{m}^{2};
    // 'deg C' -> {}^{\circ}\mathrm{C}; 'uA' -> \mu\mathrm{A}; 'M_sun' -> \mathrm{M}_{\mathrm{sun}}.
    function latex(symbol) {
        if (!symbol) return '';
        let tex = String(symbol).trim();
        if (/\\[A-Za-z]/.test(tex)) return tex;
        tex = tex.replace(/^deg ([CF])$/, '°$1').replace(/^deg$/, '°').replace(/^deg\//, '°/');
        // A leading u is the micro prefix when the rest is itself a unit (uA, ug, uW/m^2).
        tex = tex.replace(/^u(?=[A-Za-z])/, 'µ');
        tex = tex.replace(/[µμ]/g, '\\mu ');
        tex = tex.replace(/°/g, '{}^{\\circ}');
        tex = tex.replace(/\^\{([^}]+)\}/g, '^{$1}').replace(/_\{([^}]+)\}/g, '_{$1}');
        tex = tex.replace(/\^([A-Za-z0-9+\-]+)/g, '^{$1}').replace(/_([A-Za-z0-9+\-]+)/g, '_{$1}');
        tex = tex.replace(/\*/g, '\\cdot ');
        tex = tex.replace(/\\[A-Za-z]+|[A-Za-z]+/g, token => token.startsWith('\\') ? token : `\\mathrm{${token}}`);
        // Words in a unit keep their space (B cells, t TNT); math mode would drop it.
        return tex.replace(/\} (?=\\mathrm)/g, '}\\ ');
    }

    // The plain form, used until (or instead of) the typeset one.
    function plainHTML(symbol) {
        let html = escape(symbol);
        html = html.replace(/\^\{([^}]+)\}/g, '<sup>$1</sup>').replace(/_\{([^}]+)\}/g, '<sub>$1</sub>');
        html = html.replace(/\^([A-Za-z0-9+\-]+)/g, '<sup>$1</sup>').replace(/_([A-Za-z0-9+\-]+)/g, '<sub>$1</sub>');
        return html;
    }

    // A placeholder that hydrate() swaps for the typeset unit.
    function html(symbol) {
        if (!symbol) return '';
        return `<span class="unit-math" data-unit="${escape(symbol)}">${plainHTML(symbol)}</span>`;
    }

    const cache = new Map();
    let stage = null;
    function typeset(symbol) {
        let entry = cache.get(symbol);
        if (entry) return entry;
        entry = { node: null, ready: null };
        cache.set(symbol, entry);
        const mj = root.MathJax;
        const startup = mj?.startup?.promise || (mj?.typesetPromise ? Promise.resolve() : null);
        if (!startup) { entry.ready = Promise.resolve(); return entry; }
        entry.ready = startup.then(() => {
            stage ||= Object.assign(document.body.appendChild(document.createElement('div')), {
                className: 'unit-math-stage', ariaHidden: 'true'
            });
            const holder = document.createElement('span');
            holder.textContent = `\\(${latex(symbol)}\\)`;
            stage.append(holder);
            return root.MathJax.typesetPromise([holder]).then(() => {
                entry.node = holder.querySelector('mjx-container');
            });
        }).catch(() => {});
        return entry;
    }

    function fill(span, entry) {
        if (!entry.node || span.dataset.typeset) return;
        const clone = entry.node.cloneNode(true);
        // A unit is text, not a control: no Tab stop or MathJax menu on each copy.
        clone.removeAttribute('tabindex');
        clone.removeAttribute('ctxtmenu_counter');
        span.replaceChildren(clone);
        span.dataset.typeset = 'true';
    }
    // Swap every placeholder under root for its typeset unit, now if cached, else once ready.
    function hydrate(rootEl) {
        if (!rootEl?.querySelectorAll) return;
        for (const span of rootEl.querySelectorAll('.unit-math:not([data-typeset])')) {
            const entry = typeset(span.dataset.unit);
            if (entry.node) fill(span, entry);
            else entry.ready?.then(() => fill(span, entry));
        }
    }

    // Unit symbols written after a number in prose ("27,000 N", "200 m^2", "15 °C"). Symbols that
    // are also common words or letters (in, A, a, at, T for trillion) are left alone.
    const PROSE_UNITS = [
        'km/h', 'km/s', 'm/s^2', 'm/s', 'ft/s', 'MJ/kg', 'kJ/kg', 'g/cm^3', 'kg/m^3', 'W/m^2', 'mm^2', 'cm^2', 'km^2',
        'm^2', 'm^3', 'cm^3', 'km^3', 'nm', 'µm', 'μm', 'mm', 'cm', 'km', 'm', 'ng', 'µg', 'mg', 'kg', 'g',
        'ns', 'µs', 'ms', 's', 'min', 'kHz', 'MHz', 'GHz', 'THz', 'Hz', 'kPa', 'MPa', 'GPa', 'Pa', 'kN', 'MN', 'N',
        'kJ', 'MJ', 'GJ', 'TJ', 'PJ', 'EJ', 'J', 'kWh', 'MWh', 'Wh', 'mW', 'kW', 'MW', 'GW', 'TW', 'W',
        'mA', 'kA', 'mK', 'K', '°C', '°F', 'keV', 'MeV', 'GeV', 'TeV', 'eV', 'kV', 'mV', 'V', 'mT', 'µT',
        'mGy', 'Gy', 'mSv', 'µSv', 'Sv', 'dB', 'ppm', 'ppb', 'mL', 'L', 'mol', 'AU', 'ly', 'pc', 'kpc', 'Mpc',
        'rpm', 'mph', 'psi', 'lb', 'oz', 'ft', 'mi', 'kcal', 'cal'
    ];
    const proseUnit = new RegExp(`(\\d)([ \\u00a0])(${PROSE_UNITS.map(u => u.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&'))
        .join('|')})(?![\\w/^])`, 'g');
    const SKIP = 'a, code, pre, q, mjx-container, .unit-math, .evidence-quote, .MathJax';
    function markProse(rootEl) {
        if (!rootEl) return;
        const walker = document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT);
        const hits = [];
        for (let node = walker.nextNode(); node; node = walker.nextNode()) {
            if (node.parentElement?.closest(SKIP)) continue;
            // Math still waiting for MathJax ($...$) is left for it.
            if (/\$|\\\(|\\\[/.test(node.nodeValue)) continue;
            proseUnit.lastIndex = 0;
            if (proseUnit.test(node.nodeValue)) hits.push(node);
        }
        for (const node of hits) {
            const frag = document.createDocumentFragment();
            let last = 0;
            proseUnit.lastIndex = 0;
            for (let m = proseUnit.exec(node.nodeValue); m; m = proseUnit.exec(node.nodeValue)) {
                const unitStart = m.index + m[1].length + m[2].length;
                frag.append(node.nodeValue.slice(last, unitStart));
                const span = document.createElement('span');
                span.className = 'unit-math';
                span.dataset.unit = m[3];
                span.innerHTML = plainHTML(m[3]);
                frag.append(span);
                last = unitStart + m[3].length;
            }
            frag.append(node.nodeValue.slice(last));
            node.replaceWith(frag);
        }
        hydrate(rootEl);
    }

    root.UnitMath = { latex, html, plainHTML, hydrate, markProse };
})(typeof window !== 'undefined' ? window : globalThis);
