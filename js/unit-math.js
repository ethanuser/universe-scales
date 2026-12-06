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

    const decode = text => String(text).replace(/&nbsp;/g, ' ').replace(/&#(\d+);/g, (_, n) => String.fromCharCode(n))
        .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
    // A formatted number, as text or the app's HTML, in LaTeX: '1.62×10<sup>-35</sup>' ->
    // 1.62\times 10^{-35}; '6.12e+9' -> 6.12\mathrm{e}{+}9 (the sign stays tight, never a
    // binary +); '27,000' -> 27{,}000; '1.5 billion' -> 1.5\ \text{billion}.
    function numberLatex(value) {
        let text = String(value).replace(/<sup>([\s\S]*?)<\/sup>/g, '^{$1}').replace(/<[^>]+>/g, '');
        text = decode(text).trim().replace(/[\u2212\u2013]/g, '-');
        const pieces = text.split(/(\s+)/).map(piece => {
            if (/^\s+$/.test(piece)) return '\\ ';
            if (/^[A-Za-z]+$/.test(piece)) return `\\text{${piece}}`;
            return piece
                .replace(/(\d)e([+-]?)(\d+)/g, (_, d, sign, exp) => `${d}\\mathrm{e}{${sign}}${exp}`)
                .replace(/[×x](?=10)/g, '\\times ')
                .replace(/,/g, '{,}')
                // Letters after a number (M, K, B in Words notation) are upright, never italic math.
                .replace(/(?<![\\A-Za-z{])([A-Za-z]+)/g, '\\mathrm{$1}');
        });
        return pieces.join('');
    }
    function quantityLatex(value, symbol) {
        const number = numberLatex(value);
        return symbol ? `${number}\\ ${latex(symbol)}` : number;
    }
    // A whole value (number and unit) as one placeholder; the fallback is shown until typeset.
    function quantity(valueHTML, symbol, fallbackHTML) {
        const fallback = fallbackHTML ?? (symbol ? `${valueHTML} ${plainHTML(symbol)}` : valueHTML);
        return `<span class="unit-math" data-tex="${escape(quantityLatex(valueHTML, symbol))}">${fallback}</span>`;
    }

    const cache = new Map();
    let mathJaxWait = null;
    function mathJaxReady() {
        const now = () => {
            const mj = root.MathJax;
            return mj?.startup?.promise || (mj?.typesetPromise ? Promise.resolve() : null);
        };
        const ready = now();
        if (ready) return ready;
        mathJaxWait ||= new Promise((resolve, reject) => {
            let tries = 0;
            const check = () => {
                const later = now();
                if (later) { mathJaxWait = null; resolve(later); return; }
                if ((tries += 1) > 150) { mathJaxWait = null; reject(new Error('MathJax not loaded')); return; }
                const timer = setTimeout(check, 100);
                timer?.unref?.();
            };
            check();
        });
        return mathJaxWait;
    }
    let stage = null;
    // Keyed by the TeX; the scale bar adds a value per zoom step, so the oldest are dropped.
    function typeset(tex) {
        let entry = cache.get(tex);
        if (entry) return entry;
        entry = { node: null, ready: null };
        cache.set(tex, entry);
        if (cache.size > 600) {
            const [oldest, old] = cache.entries().next().value;
            cache.delete(oldest);
            old.holder?.remove();
        }
        // MathJax loads deferred: an early request waits for it rather than caching a blank.
        entry.ready = mathJaxReady().then(() => {
            stage ||= Object.assign(document.body.appendChild(document.createElement('div')), {
                className: 'unit-math-stage', ariaHidden: 'true'
            });
            const holder = document.createElement('span');
            holder.textContent = `\\(${tex}\\)`;
            entry.holder = holder;
            stage.append(holder);
            return batch(holder).then(() => {
                entry.node = holder.querySelector('mjx-container');
            });
        }).catch(() => { if (cache.get(tex) === entry) cache.delete(tex); });
        return entry;
    }
    // Everything asked for in one task is typeset in one MathJax pass, not one pass each.
    let pending = null;
    function batch(holder) {
        if (!pending) {
            const holders = [];
            pending = { holders, done: Promise.resolve().then(() => {
                pending = null;
                return root.MathJax.typesetPromise(holders);
            }) };
        }
        pending.holders.push(holder);
        return pending.done;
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
    const texOf = span => span.dataset.tex ?? latex(span.dataset.unit);
    function hydrate(rootEl) {
        if (!rootEl?.querySelectorAll) return;
        for (const span of rootEl.querySelectorAll('.unit-math:not([data-typeset])')) {
            const entry = typeset(texOf(span));
            if (entry.node) fill(span, entry);
            else entry.ready?.then(() => fill(span, entry));
        }
    }
    // For a label redrawn often (the scale bar). Typesetting a new value every zoom frame is too
    // slow, so the leading number is set as text in MathJax's own font, and only the rest (the
    // ×10ⁿ part and the unit, which change rarely) is typeset and cached. Until a new rest is
    // ready the last one stays (plain text only the very first time). Other shapes of TeX (roots)
    // are typeset whole, at most a few times a second.
    const LEAD = /^(-?\d[\d.]*(?:\{,\}\d+)*)(?![\d^])/;
    let throttleAt = 0;
    function show(el, tex, fallbackHTML) {
        if (el.dataset.tex === tex) return;
        el.dataset.tex = tex;
        const lead = tex.match(LEAD);
        const rest = lead ? tex.slice(lead[0].length) : tex;
        const restTex = lead ? (/^\\times/.test(rest) ? `{}${rest}` : rest) : tex;
        const put = entry => {
            if (el.dataset.tex !== tex || !entry.node) return;
            const clone = entry.node.cloneNode(true);
            clone.removeAttribute('tabindex');
            clone.removeAttribute('ctxtmenu_counter');
            if (lead) {
                const num = document.createElement('span');
                num.className = 'unit-math-num';
                num.style.fontSize = entry.node.style.fontSize || '123.5%';
                num.textContent = lead[1].replace(/\{,\}/g, ',').replace(/^-/, '\u2212');
                el.replaceChildren(num, clone);
            } else el.replaceChildren(clone);
            el.dataset.typeset = 'true';
        };
        const cached = cache.get(restTex);
        if (cached?.node) return put(cached);
        if (!el.dataset.typeset) el.innerHTML = fallbackHTML;
        if (!lead) {
            // Whole-value TeX: wait out a burst of zoom frames, then typeset the latest one.
            clearTimeout(el._unitMathTimer);
            const wait = Math.max(0, throttleAt - performance.now());
            el._unitMathTimer = setTimeout(() => {
                if (el.dataset.tex !== tex) return;
                throttleAt = performance.now() + 150;
                const entry = typeset(restTex);
                entry.ready?.then(() => put(entry));
            }, wait);
            return;
        }
        const entry = typeset(restTex);
        entry.ready?.then(() => put(entry));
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
    const proseUnit = new RegExp(`((?<![\\w.,])[-\u2212]?\\d[\\d,]*(?:\\.\\d+)?(?:[eE][-+\u2212]?\\d+)?)([ \\u00a0])(${PROSE_UNITS.map(u => u.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&'))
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
                // The number and its unit are typeset together, so both are in the math font.
                frag.append(node.nodeValue.slice(last, m.index));
                const span = document.createElement('span');
                span.className = 'unit-math';
                const sci = m[1].match(/^(.*?)[eE]([-+\u2212]?\d+)$/);
                const number = sci ? `${sci[1]}\u00d710<sup>${Number(sci[2].replace('\u2212', '-'))}</sup>` : m[1];
                span.dataset.tex = quantityLatex(number, m[3]);
                span.innerHTML = `${escape(m[1])} ${plainHTML(m[3])}`;
                frag.append(span);
                last = m.index + m[0].length;
            }
            frag.append(node.nodeValue.slice(last));
            node.replaceWith(frag);
        }
        hydrate(rootEl);
    }

    root.UnitMath = { latex, html, plainHTML, numberLatex, quantityLatex, quantity, hydrate, show, markProse };
})(typeof window !== 'undefined' ? window : globalThis);
