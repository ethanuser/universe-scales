// Interactive figures for the first five Length items rewritten through the evidence pipeline
// (handoff/pilot-length-5). Constants: CODATA 2022 and PDG 2024, as cited in each item's
// description front matter.
(function (root) {
    'use strict';
    const IX = root.ItemInteractives;
    if (!IX) return;
    const C = {
        h: 6.62607015e-34, hbar: 1.054571817e-34, c: 299792458, G: 6.67430e-11,
        hbarcMeVfm: 197.3269804, GeV: 1.602176634e-10,
        mTauMeV: 1776.93, mWMeV: 80369.2
    };
    const log10 = Math.log10;

    // A log axis along the bottom of a figure; returns x(value).
    function logAxis(svg, s, { x0, x1, y, from, to, every, label }) {
        const x = v => x0 + (log10(v) - from) / (to - from) * (x1 - x0);
        s(svg, 'line', { x1: x0, x2: x1, y1: y, y2: y, class: 'ix-axis' });
        for (let e = Math.ceil(from); e <= to; e += 1) {
            const major = e % every === 0;
            s(svg, 'line', { x1: x(10 ** e), x2: x(10 ** e), y1: y, y2: y + (major ? 5 : 3), class: 'ix-axis' });
            if (major) s(svg, 'text', { x: x(10 ** e), y: y + 16, class: 'ix-tick', 'text-anchor': 'middle' }, `10${sup(e)}`);
        }
        if (label) s(svg, 'text', { x: x1, y: y - 6, class: 'ix-tick', 'text-anchor': 'end' }, label);
        return x;
    }
    const SUP = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
    const sup = n => String(n).split('').map(c => SUP[c]).join('');
    const cells = pairs => pairs.map(([k, v]) => `<span class="ix-k">${k}</span><span class="ix-v">${v}</span>`).join('');

    // Planck length: why looking closer stops working. Seeing a size takes light whose wave is
    // that short, and shorter waves carry more energy. The black hole that energy would make grows
    // as the wave shrinks; the two sizes meet near the Planck length. The figure sits inside the
    // prose and uses only its words (wave, energy, black hole). The two dots on the number line
    // are the controls: drag either one, or use the arrow keys on it. It plays one sweep the
    // first time it scrolls into view (not with reduced motion). All text is HTML over the SVG,
    // so it stays the card's size however wide the card is.
    const paused = new Set();   // items whose figure the reader paused, for this page view
    IX.register('planck-probe', (fig, { item, app, svg, s, readout, math, tex, sciTex, sci }) => {
        const W = 260, H = 118;
        const stage = document.createElement('div');
        stage.className = 'ix-stage';
        const view = svg(W, H, 'A light wave in a window above a number line of sizes. A blue dot marks the size you want to see and a red dot the black hole its energy would make; they meet at the Planck length.');
        stage.append(view);
        fig.append(stage);
        const label = (x, y, html, cls = '', place = 'above') => {
            const node = document.createElement('span');
            node.className = `ix-label ${cls}`.trim();
            node.dataset.place = place;
            node.style.left = `${(x / W * 100).toFixed(2)}%`;
            node.style.top = `${(y / H * 100).toFixed(2)}%`;
            node.innerHTML = html;
            stage.append(node);
            return node;
        };

        // a. The window: one wave of the light, drawn the same size at every step, so the black
        // hole is shown at its true size relative to the wave (invisible until the last steps).
        const fw = 92, fh = 42, fx = (W - fw) / 2, fy = 2;
        const id = `ix-clip-${Math.random().toString(36).slice(2, 8)}`;
        s(s(s(view, 'defs'), 'clipPath', { id }), 'rect', { x: fx, y: fy, width: fw, height: fh });
        s(view, 'rect', { x: fx, y: fy, width: fw, height: fh, class: 'ix-window' });
        const inner = s(view, 'g', { 'clip-path': `url(#${id})` });
        let d = '';
        for (let i = 0; i <= 80; i += 1) {
            const t = i / 80;
            d += `${i ? 'L' : 'M'}${(fx + t * fw).toFixed(1)} ${(fy + fh / 2 - Math.sin(t * 2 * Math.PI) * fh * 0.3).toFixed(1)}`;
        }
        s(inner, 'path', { d, class: 'ix-wave-line' });
        const hole = s(inner, 'circle', { cx: fx + fw / 2, cy: fy + fh / 2, r: 0, class: 'ix-hole' });
        s(view, 'path', { d: `M${fx} ${fy + fh + 4}v3H${fx + fw}v-3`, class: 'ix-bracket' });
        const windowLabel = label(W / 2, fy + fh + 9, 'one wave of the light', 'ix-window-label', 'below');

        // Every number follows the number format chosen in Options.
        const notation = app?.notationMode;
        const quantity = (value, symbol, precision) => app?.formatQuantity?.(value, symbol, precision)
            || { html: tex(`${sciTex(value, precision + 1)}\\ \\mathrm{${symbol}}`), tex: `${sciTex(value, precision + 1)}\\ \\mathrm{${symbol}}`, plain: `${sci(value, precision + 1)} ${symbol}` };
        // Tick labels: powers of ten as 10ⁿ in Powers notation, else the notation's own form
        // (prefixed units in Prefixes, where the axis title then drops the unit).
        const tickHTML = e => notation === 'mathematical' || !app?.formatQuantity
            ? tex(`10^{${e}}`, `10^${e}`)
            : quantity(10 ** e, notation === 'si' ? 'm' : '', 0).html;

        // b. The number line of sizes.
        const from = -55, to = -15, L = 12, R = W - 12, ay = 96;
        const X = e => L + (e - from) / (to - from) * (R - L);
        const E = x => from + (x - L) / (R - L) * (to - from);
        s(view, 'line', { x1: L, x2: R, y1: ay, y2: ay, class: 'ix-axis' });
        // Prefixes labels are wider ("1e-26 ym"), so that notation labels fewer ticks.
        const labelled = notation === 'si' ? [-50, -35, -20] : [-50, -40, -30, -20];
        for (let e = -50; e <= to; e += 5) {
            const major = labelled.includes(e);
            s(view, 'line', { x1: X(e), x2: X(e), y1: ay, y2: ay + (major ? 4 : 2.5), class: 'ix-axis' });
            if (major) label(X(e), ay + 7, tickHTML(e), 'ix-tick-label', 'below');
        }
        const lP = log10(Math.sqrt(C.hbar * C.G / C.c ** 3));
        const lhc = log10(C.h * C.c / (13.6e3 * C.GeV));
        for (const [e, text, key] of [[lP, 'Planck length', 'planck'], [lhc, 'LHC', 'lhc']]) {
            s(view, 'line', { x1: X(e), x2: X(e), y1: ay - 6, y2: ay, class: 'ix-landmark' });
            label(X(e), ay - 8, text, 'ix-landmark-label').dataset.citeFor = key;
        }
        const title = document.createElement('div');
        title.className = 'ix-axis-title';
        title.textContent = notation === 'si' ? 'Size' : 'Size in meters';
        fig.append(title);

        // The two dots are the controls.
        const k = log10(2 * C.G * C.h / C.c ** 3);       // log of the black hole = k - log of the wave
        const eMin = -36, eMax = -15;
        const handle = (kind, name) => {
            const g = s(view, 'g', { class: `ix-handle ix-handle--${kind}`, tabindex: 0, role: 'slider', 'aria-label': name });
            s(g, 'circle', { cy: ay, r: 11, class: 'ix-handle__hit' });
            s(g, 'circle', { cy: ay, r: 5.5, class: `ix-dot ix-dot--${kind}` });
            return g;
        };
        const hHole = handle('hole', 'Black hole it would make');
        const hWave = handle('wave', 'Size you want to see');

        const controls = document.createElement('div');
        controls.className = 'ix-controls';
        const playButton = document.createElement('button');
        playButton.type = 'button';
        playButton.className = 'ix-play';
        const hint = document.createElement('span');
        hint.className = 'ix-hint';
        hint.textContent = 'or drag either dot along the line';
        controls.append(playButton, hint);
        fig.append(controls);
        const out = readout(fig);
        out.innerHTML = '<span class="ix-k" data-cite-for="wave"><i class="ix-swatch ix-swatch--wave"></i>Size you want to see</span><span class="ix-v"></span>'
            + '<span class="ix-k" data-cite-for="hole"><i class="ix-swatch ix-swatch--hole"></i>Black hole it would make</span><span class="ix-v"></span>';
        out.removeAttribute('aria-live');
        const [waveOut, holeOut] = out.querySelectorAll('.ix-v');

        let current = -19;
        const set = e => {
            current = Math.min(eMax, Math.max(eMin, e));
            const lambda = 10 ** current;
            const rs = 2 * C.G * (C.h * C.c / lambda) / C.c ** 4;
            const ratio = rs / lambda;
            hole.setAttribute('r', Math.min(ratio * fw, fw).toFixed(2));
            const past = ratio >= 0.5;
            fig.classList.toggle('is-past', past);
            windowLabel.textContent = past ? 'swallowed by its own black hole' : 'one wave of the light';
            for (const [g, at] of [[hWave, current], [hHole, k - current]]) {
                g.querySelectorAll('circle').forEach(c => c.setAttribute('cx', X(at).toFixed(1)));
            }
            const qWave = quantity(lambda, 'm', 1), qHole = quantity(rs, 'm', 1);
            hWave.setAttribute('aria-valuetext', qWave.plain);
            hHole.setAttribute('aria-valuetext', qHole.plain);
            math(waveOut, qWave.tex || qWave.plain, qWave.plain);
            math(holeOut, qHole.tex || qHole.plain, qHole.plain);
        };

        // The sweep: the wave shrinks until its black hole swallows it, holds, then returns to
        // the LHC. The button plays or pauses it; dragging or a key on a dot stops it.
        let anim = 0, playing = false;
        const icon = name => root.Icons?.svg?.(name) || '';
        const showButton = () => {
            playButton.innerHTML = icon(playing ? 'pause' : 'play');
            const name = playing ? 'Pause' : 'Play';
            playButton.setAttribute('aria-label', name);
            playButton.title = name;
            fig.classList.toggle('is-playing', playing);
        };
        const stop = () => { playing = false; cancelAnimationFrame(anim); showButton(); };
        const ease = t => t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
        const play = () => {
            cancelAnimationFrame(anim);
            playing = true;
            showButton();
            const begin = current <= -35 ? -19 : current;
            // In from where it is, hold at the black hole, back out to the LHC, rest, and again.
            const loop = [[-19, -35.4, 4200], [-35.4, -35.4, 1400], [-35.4, -19, 1800], [-19, -19, 900]];
            const legs = [[begin, -35.4, 4200 * (begin + 35.4) / 16.4], ...loop.slice(1)];
            let leg = 0, t0 = performance.now();
            const tick = now => {
                if (!playing) return;
                const [a, b, ms] = legs[leg];
                const t = Math.min(1, (now - t0) / Math.max(ms, 1));
                set(a + (b - a) * ease(t));
                if (t < 1) { anim = requestAnimationFrame(tick); return; }
                leg += 1; t0 = now;
                if (leg >= legs.length) { legs.splice(0, legs.length, ...loop); leg = 0; }
                anim = requestAnimationFrame(tick);
            };
            anim = requestAnimationFrame(tick);
        };
        // A pause by the reader (the button, a drag or a key) holds for this item until they
        // press play again; otherwise it plays whenever it is in view.
        const pauseByReader = () => { paused.add(item?.name); stop(); };
        playButton.addEventListener('click', () => {
            if (playing) pauseByReader();
            else { paused.delete(item?.name); play(); }
        });
        showButton();

        const toView = event => {
            const pt = view.createSVGPoint();
            pt.x = event.clientX; pt.y = event.clientY;
            return pt.matrixTransform(view.getScreenCTM().inverse()).x;
        };
        for (const [g, wave] of [[hWave, true], [hHole, false]]) {
            g.addEventListener('pointerdown', event => {
                pauseByReader();
                event.preventDefault();
                g.setPointerCapture(event.pointerId);
                g.classList.add('is-dragging');
                const move = ev => { const e = E(toView(ev)); set(wave ? e : k - e); };
                const up = () => {
                    g.classList.remove('is-dragging');
                    g.removeEventListener('pointermove', move);
                    g.removeEventListener('pointerup', up);
                    g.removeEventListener('pointercancel', up);
                };
                g.addEventListener('pointermove', move);
                g.addEventListener('pointerup', up);
                g.addEventListener('pointercancel', up);
            });
            g.addEventListener('keydown', event => {
                const step = event.shiftKey ? 2 : 0.5;
                const dir = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }[event.key];
                if (dir) { pauseByReader(); event.preventDefault(); set(current + (wave ? dir : -dir) * step); }
                if (event.key === 'Home' || event.key === 'End') {
                    pauseByReader(); event.preventDefault();
                    set((event.key === 'Home') === wave ? eMin : eMax);
                }
            });
        }
        set(current);

        // It plays and loops by default while it is in view (not with reduced motion), and rests
        // while scrolled away.
        const reduce = root.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
        if (!reduce && 'IntersectionObserver' in root) {
            const seen = new IntersectionObserver(entries => {
                if (!fig.isConnected) { seen.disconnect(); stop(); return; }
                const visible = entries.some(entry => entry.isIntersecting);
                if (visible && !playing && !paused.has(item?.name)) play();
                else if (!visible && playing) stop();
            }, { threshold: 0.25 });
            requestAnimationFrame(() => seen.observe(fig));
        }
    });

    // Weak force range: a force carried by a massive particle (the W boson) dies off
    // exponentially beyond about hbar/(m_W c); the photon is massless, so electromagnetism does not.
    IX.register('weak-yukawa', (fig, { svg, s, slider, caption, readout, sci }) => {
        const lambda = C.hbarcMeVfm / C.mWMeV * 1e-15;
        const view = svg(320, 168, 'Strength against distance for electromagnetism and the weak force');
        fig.append(view);
        const from = -19.5, to = -15;
        const x = logAxis(view, s, { x0: 30, x1: 306, y: 132, from, to, every: 1, label: 'distance (m)' });
        const y = decades => 18 + Math.min(14, Math.max(0, -decades)) / 14 * 108;
        const relEM = r => log10(10 ** from / r);
        const relWeak = r => relEM(r) - (r - 10 ** from) / lambda / Math.LN10;
        let em = '', weak = '';
        for (let i = 0; i <= 200; i += 1) {
            const r = 10 ** (from + (to - from) * i / 200);
            em += `${i ? 'L' : 'M'}${x(r).toFixed(1)} ${y(relEM(r)).toFixed(1)}`;
            if (relWeak(r) > -14.2) weak += `${i ? 'L' : 'M'}${x(r).toFixed(1)} ${y(relWeak(r)).toFixed(1)}`;
        }
        s(view, 'path', { d: em, class: 'ix-line ix-teal-line' });
        s(view, 'path', { d: weak, class: 'ix-line ix-amber-line' });
        s(view, 'line', { x1: x(lambda), x2: x(lambda), y1: 18, y2: 132, class: 'ix-mark' });
        s(view, 'text', { x: x(lambda) + 4, y: 26, class: 'ix-tick' }, 'range λ');
        s(view, 'text', { x: 300, y: y(relEM(10 ** to)) - 12, class: 'ix-tag ix-teal', 'text-anchor': 'end' }, 'electromagnetic');
        s(view, 'text', { x: x(lambda * 5) + 6, y: 112, class: 'ix-tag ix-amber' }, 'weak');
        s(view, 'text', { x: 30, y: 12, class: 'ix-tick' }, 'strength (powers of ten)');
        const cursor = s(view, 'line', { y1: 18, y2: 132, class: 'ix-cursor' });
        const dot = s(view, 'circle', { r: 3.5, class: 'ix-amber-dot' });
        const out = readout(fig);
        slider(fig, {
            label: 'Distance', min: from, max: to, step: 0.01, value: -17.6,
            format: v => `${sci(10 ** v, 2)} m`,
            onInput: v => {
                const r = 10 ** v;
                cursor.setAttribute('x1', x(r)); cursor.setAttribute('x2', x(r));
                dot.setAttribute('cx', x(r)); dot.setAttribute('cy', y(relWeak(r)));
                const ratio = Math.exp(-r / lambda);
                out.innerHTML = cells([
                    ['Distance in ranges (r/λ)', sci(r / lambda, 2)],
                    ['Weak relative to electromagnetic', ratio > 1e-3 ? sci(ratio, 2) : `10${sup(Math.round(log10(ratio)))}`]
                ]);
            }
        });
        caption(fig, 'Both curves share one strength at the shortest distances, where the weak and electromagnetic couplings are comparable. '
            + 'W boson exchange, which carries the charged weak force (the Z carries the neutral one), gives a potential proportional to e<sup>−r/λ</sup>/r with λ = ħ/(m<sub>W</sub>c), so it fades away beyond a few λ. '
            + 'The massless photon gives a Coulomb potential that keeps falling as 1/r, a straight line on these log axes.');
    });

    // Tau Compton wavelength: confine a tau in a box; below about its reduced Compton
    // wavelength the confinement energy reaches the energy needed to make a new tau pair.
    IX.register('tau-squeeze', (fig, { svg, s, slider, caption, readout, sci }) => {
        const lbar = C.hbarcMeVfm / C.mTauMeV * 1e-15;
        const threshold = 2 * C.mTauMeV / 1000;
        const view = svg(320, 168, 'A tau confined in a box, and its confinement energy against the pair threshold');
        fig.append(view);
        const cx = 110, cy = 76;
        const left = s(view, 'rect', { y: 22, height: 108, width: 6, class: 'ix-wall' });
        const right = s(view, 'rect', { y: 22, height: 108, width: 6, class: 'ix-wall' });
        const wave = s(view, 'path', { class: 'ix-wave' });
        const pairs = s(view, 'g', { class: 'ix-pairs' });
        const glyphs = [];
        for (const [dx, dy, t] of [[-1, -32, 'τ⁺'], [1, -32, 'τ⁻'], [-1, 36, 'τ⁻'], [1, 36, 'τ⁺']]) {
            const g = s(pairs, 'g');
            glyphs.push([g, dx, dy]);
            s(g, 'circle', { r: 9, class: t === 'τ⁺' ? 'ix-pair-plus' : 'ix-pair-minus' });
            s(g, 'text', { y: 4, 'text-anchor': 'middle', class: 'ix-pair-label' }, t);
        }
        // The energy meter: confinement energy on a log scale against the pair threshold.
        const mx = 262, top = 22, bottom = 130, eMin = 0.1, eMax = 100;
        const my = e => bottom - (log10(e) - log10(eMin)) / (log10(eMax) - log10(eMin)) * (bottom - top);
        s(view, 'rect', { x: mx, y: top, width: 14, height: bottom - top, class: 'ix-meter' });
        const fill = s(view, 'rect', { x: mx, width: 14, class: 'ix-meter-fill' });
        s(view, 'line', { x1: mx - 6, x2: mx + 20, y1: my(threshold), y2: my(threshold), class: 'ix-mark' });
        s(view, 'text', { x: mx - 8, y: my(threshold) + 4, class: 'ix-tag ix-amber', 'text-anchor': 'end' }, 'pair threshold');
        s(view, 'text', { x: mx + 7, y: 14, class: 'ix-tick', 'text-anchor': 'middle' }, 'energy');
        const out = readout(fig);
        slider(fig, {
            label: 'Box width', min: -1.2, max: 1.2, step: 0.01, value: 0.6,
            format: v => `${sci(lbar * 10 ** v, 2)} m`,
            onInput: v => {
                const L = lbar * 10 ** v;
                const energy = C.hbarcMeVfm / (L * 1e15) / 1000;
                const half = 20 + (v + 1.2) / 2.4 * 70;
                left.setAttribute('x', cx - half - 6); right.setAttribute('x', cx + half);
                // New pairs appear inside the walls, wherever they are.
                for (const [g, dx, dy] of glyphs) g.setAttribute('transform', `translate(${cx + dx * Math.max(10, half - 12)} ${cy + dy})`);
                let d = '';
                for (let i = 0; i <= 60; i += 1) {
                    const t = i / 60;
                    d += `${i ? 'L' : 'M'}${(cx - half + t * 2 * half).toFixed(1)} ${(cy - Math.sin(Math.PI * t) * 22).toFixed(1)}`;
                }
                wave.setAttribute('d', d);
                const yE = my(Math.min(eMax, Math.max(eMin, energy)));
                fill.setAttribute('y', yE); fill.setAttribute('height', bottom - yE);
                fig.classList.toggle('is-past', energy >= threshold);
                out.innerHTML = cells([
                    ['Confinement energy, ħc/L', `${sci(energy, 2)} GeV`],
                    ['New tau pair needs', `${sci(threshold, 3)} GeV`]
                ]);
            }
        });
        caption(fig, 'Locating a particle within a width L takes probes with momentum of about ħ/L. '
            + 'Around the tau\'s reduced Compton wavelength, ħ/(mc), that energy becomes comparable to the tau\'s rest energy; squeezing further supplies enough energy to make new tau and antitau pairs, '
            + 'so pinning down a single tau more tightly stops making sense. The stored length is the full Compton wavelength, h/(mc), 2π times larger.');
    });

    // Quark: how finely a collision can look. A probe with momentum transfer Q resolves about
    // hbar c / Q; HERA's hardest collisions still saw quarks as points, which bounds their size.
    IX.register('quark-resolution', (fig, { svg, s, slider, caption, readout, sci }) => {
        const bound = 0.43e-18, protonR = 0.84e-15;
        const view = svg(320, 176, 'A proton seen at increasing resolution, and a close-up of one quark');
        fig.append(view);
        const defs = s(view, 'defs');
        for (const [id, color] of [['ixBlobTeal', 'var(--ix-teal)'], ['ixBlobAmber', 'var(--ix-amber)'], ['ixBlobInk', 'var(--ix-ink)']]) {
            const g = s(defs, 'radialGradient', { id });
            // CSS variables work in style, not in presentation attributes.
            s(g, 'stop', { offset: '0', style: `stop-color: ${color}; stop-opacity: 0.95` });
            s(g, 'stop', { offset: '0.45', style: `stop-color: ${color}; stop-opacity: 0.55` });
            s(g, 'stop', { offset: '1', style: `stop-color: ${color}; stop-opacity: 0` });
        }
        const px = 92, py = 80, PR = 62;
        s(view, 'circle', { cx: px, cy: py, r: PR, class: 'ix-ring' });
        s(view, 'text', { x: px, y: py + PR + 16, class: 'ix-tick', 'text-anchor': 'middle' }, 'proton');
        const smear = s(view, 'circle', { cx: px, cy: py, fill: 'url(#ixBlobInk)' });
        const spots = [[-22, -18, 'Teal'], [24, -12, 'Amber'], [0, 26, 'Ink']].map(([dx, dy, c]) =>
            s(view, 'circle', { cx: px + dx, cy: py + dy, fill: `url(#ixBlob${c})` }));
        // Close-up of one quark: 44 px is 2 attometers.
        const ix = 252, iy = 74, IR = 46, scale = IR / 2e-18;
        s(view, 'line', { x1: px + 24, y1: py - 12, x2: ix - IR, y2: iy, class: 'ix-mark' });
        s(view, 'circle', { cx: ix, cy: iy, r: IR, class: 'ix-ring' });
        s(view, 'circle', { cx: ix, cy: iy, r: bound * scale, class: 'ix-bound' });
        const res = s(view, 'circle', { cx: ix, cy: iy, class: 'ix-res' });
        s(view, 'circle', { cx: ix, cy: iy, r: 1.6, class: 'ix-amber-dot' });
        s(view, 'text', { x: ix, y: iy + IR + 16, class: 'ix-tick', 'text-anchor': 'middle' }, 'close-up, 4 am across');
        s(view, 'text', { x: ix + 14, y: iy - 16, class: 'ix-tag ix-amber' }, 'limit');
        const out = readout(fig);
        slider(fig, {
            label: 'Collision hardness Q', min: -1, max: 2.7, step: 0.01, value: 0,
            format: v => `${sci(10 ** v, 2)} GeV`,
            onInput: v => {
                const Q = 10 ** v;
                const d = C.hbarcMeVfm / (Q * 1000) * 1e-15;
                const blurPx = d / protonR * PR;
                const sharp = d < protonR * 0.5;
                smear.setAttribute('r', Math.max(PR * 0.9, blurPx).toFixed(1));
                smear.style.opacity = sharp ? Math.max(0, (d / (protonR * 0.5) - 0.2)).toFixed(2) : 1;
                for (const spot of spots) {
                    spot.setAttribute('r', Math.max(3, Math.min(PR * 0.6, blurPx * 1.6)).toFixed(1));
                    spot.style.opacity = sharp ? 1 : Math.max(0, 1 - d / protonR).toFixed(2);
                }
                const r = d * scale;
                res.setAttribute('r', Math.min(IR, r).toFixed(1));
                res.style.opacity = r > IR ? 0.25 : 1;
                out.innerHTML = cells([
                    ['Smallest detail resolved, ħc/Q', `${sci(d, 2)} m`],
                    ['What it shows', d > protonR ? 'a smooth ball' : d > bound * 1.05 ? 'three pointlike quarks' : 'quarks still pointlike']
                ]);
            }
        });
        caption(fig, 'A collision with momentum transfer Q resolves details down to about ħc/Q. '
            + 'Gentle probes see the proton as a smooth ball; harder ones reveal pointlike quarks. '
            + 'ZEUS found no sign of quark size in HERA\'s hardest collisions and, within the model it used, set an upper limit of 0.43 attometers on an effective quark radius (the dashed circle).');
    });

    // Proton radius: the puzzle as it unfolded. Each measurement (facts.measurements: label, year,
    // value_fm, sigma_fm, method, cite) appears once the year slider reaches it; CODATA's
    // recommended value at that time is the shaded band.
    IX.register('proton-radius-history', (fig, { item, svg, s, slider, caption, readout, sci }) => {
        const all = (item?.facts?.measurements || []).filter(m => Number.isFinite(m.value_fm)).sort((a, b) => a.year - b.year);
        if (!all.length) throw new Error('proton-radius-history needs facts.measurements');
        const points = all.filter(m => m.method !== 'codata'), codata = all.filter(m => m.method === 'codata');
        const lo = 0.80, hi = 0.91;
        const view = svg(320, 40 + points.length * 14, 'Proton radius measurements by year and method');
        fig.append(view);
        const x = v => 16 + (v - lo) / (hi - lo) * 290;
        const band = s(view, 'rect', { y: 20, height: points.length * 14 + 6, class: 'ix-band' });
        const bandLabel = s(view, 'text', { y: 14, class: 'ix-tick', 'text-anchor': 'middle' });
        const rows = points.map((m, i) => {
            const y = 32 + i * 14;
            const g = s(view, 'g', { class: `ix-meas ix-${m.method}` });
            s(g, 'line', { x1: x(m.value_fm - m.sigma_fm), x2: x(m.value_fm + m.sigma_fm), y1: y, y2: y, class: 'ix-err' });
            s(g, 'circle', { cx: x(m.value_fm), cy: y, r: 3.2 });
            s(g, 'text', { x: m.value_fm > 0.865 ? x(m.value_fm - m.sigma_fm) - 5 : x(m.value_fm + m.sigma_fm) + 5, y: y + 3.5, class: 'ix-tick',
                'text-anchor': m.value_fm > 0.865 ? 'end' : 'start' }, `${m.year} ${m.label}`);
            return [m, g];
        });
        const axisY = 32 + points.length * 14;
        for (const v of [0.82, 0.84, 0.86, 0.88, 0.90]) {
            s(view, 'line', { x1: x(v), x2: x(v), y1: axisY, y2: axisY + 4, class: 'ix-axis' });
            s(view, 'text', { x: x(v), y: axisY + 15, class: 'ix-tick', 'text-anchor': 'middle' }, v.toFixed(2));
        }
        s(view, 'line', { x1: 16, x2: 306, y1: axisY, y2: axisY, class: 'ix-axis' });
        s(view, 'text', { x: 306, y: axisY - 4, class: 'ix-tick', 'text-anchor': 'end' }, 'femtometers');
        const legend = document.createElement('div');
        legend.className = 'ix-legend';
        legend.innerHTML = '<span class="ix-key ix-electron">electron scattering</span><span class="ix-key ix-hydrogen">hydrogen spectra</span><span class="ix-key ix-muonic">muonic hydrogen</span>';
        fig.append(legend);
        const out = readout(fig);
        const years = all.map(m => m.year);
        slider(fig, {
            label: 'As of', min: Math.min(...years), max: Math.max(...years), step: 1, value: Math.max(...years),
            format: v => String(v),
            onInput: year => {
                for (const [m, g] of rows) g.style.opacity = m.year <= year ? 1 : 0.08;
                const rec = codata.filter(m => m.year <= year).pop();
                band.style.opacity = rec ? 1 : 0;
                if (rec) {
                    band.setAttribute('x', Math.min(x(rec.value_fm - rec.sigma_fm), x(rec.value_fm) - 1.5)); band.setAttribute('width', Math.max(3, x(rec.value_fm + rec.sigma_fm) - x(rec.value_fm - rec.sigma_fm)));
                    bandLabel.setAttribute('x', x(rec.value_fm)); bandLabel.textContent = rec.label;
                }
                out.innerHTML = cells([
                    ['Recommended value then', rec ? `${rec.value_fm} ± ${rec.sigma_fm} fm` : 'none yet'],
                    ['Measurements known', String(points.filter(m => m.year <= year).length)]
                ]);
            }
        });
        caption(fig, 'Drag back in time. Muonic hydrogen gave a smaller radius than the electron-based results of its day, opening the proton radius puzzle. '
            + 'Most later hydrogen and scattering results agree with the smaller value, and the recommended value (shaded band) moved to it with CODATA 2018.');
    });
})(typeof window !== 'undefined' ? window : globalThis);
