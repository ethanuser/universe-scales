// Depth treatment for the radial size explorers (Length, Area, Volume). The owner's chosen look (mild lens,
// studio light, drop shadows; no parallax, focus ring or haze) is always on. ?depth adds
// a lab panel to try the other options; its choices persist in localStorage('depthLab').
// The Options drawer's "3D quality" (localStorage 'scale-quality': auto, high, low) turns
// the shadows off on Low, and on Auto while models.js has lowered the resolution for speed.
// models.js reads the lens, eye and lighting; spatial.js reports the radial origin
// and ring so the haze and focus-ring overlays stay centered on the layout.
(() => {
    const panelOn = /[?&]depth\b/.test(location.search);
    const DEFAULTS = { lens: 'mild', anchor: 'screen', parallax: false, light: 'studio', shadow: true, focus: false, haze: false };
    const PRESETS = {
        default: { ...DEFAULTS },
        before: { lens: 'flat', anchor: 'screen', parallax: false, light: 'flat', shadow: false, focus: false, haze: false },
    };
    // Camera distance in viewBox units (the stage is 500 tall): 8000 is today's near-orthographic view.
    const LENS = { flat: 8000, mild: 700, wide: 320 };
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem('depthLab') || '{}'); } catch {}
    const state = panelOn ? { ...DEFAULTS, ...saved, anchor: 'screen' } : { ...DEFAULTS };
    const target = { x: 0, y: 0 }, eye = { x: 0, y: 0 };
    let frame = 0;
    const changed = () => window.dispatchEvent(new Event('depth-lab-change'));
    const lab = globalThis.DepthLab = {
        active: true, state, eye,
        distance: () => LENS[state.lens] || LENS.flat,
        // Eye offset as a fraction of the camera distance: about 22 degrees at full pointer travel.
        swing: 0.4,
        overlay,
    };
    function ease() {
        frame = 0;
        const k = 0.12;
        eye.x += (target.x - eye.x) * k; eye.y += (target.y - eye.y) * k;
        const moving = Math.abs(target.x - eye.x) + Math.abs(target.y - eye.y) > 0.002;
        if (!moving) { eye.x = target.x; eye.y = target.y; }
        shadowOffset();
        changed();
        if (moving) frame = requestAnimationFrame(ease);
    }
    window.addEventListener('pointermove', e => {
        if (!state.parallax) return;
        const frameEl = document.querySelector('.experience-stage')?.parentElement;
        const box = frameEl?.getBoundingClientRect();
        if (!box?.width) return;
        target.x = Math.max(-1, Math.min(1, ((e.clientX - box.left) / box.width) * 2 - 1));
        target.y = Math.max(-1, Math.min(1, ((e.clientY - box.top) / box.height) * 2 - 1));
        if (!frame) frame = requestAnimationFrame(ease);
    });

    function shadowOffset() {
        // The key light sits up and to the left; the shadow moves against the eye.
        const root = document.documentElement.style;
        root.setProperty('--depth-shadow-x', `${(8 - eye.x * 10).toFixed(2)}px`);
        root.setProperty('--depth-shadow-y', `${(12 - eye.y * 8).toFixed(2)}px`);
    }

    // Haze and focus ring sit between the stage (models and photos) and the label layer.
    let haze, focus;
    function overlay(stage, info) {
        if (!stage?.parentElement) return;
        if (!haze || haze.parentElement !== stage.parentElement) {
            haze?.remove(); focus?.remove();
            haze = document.createElement('div'); haze.className = 'depth-lab-haze';
            focus = document.createElement('div'); focus.className = 'depth-lab-focus';
            stage.after(focus, haze);
        }
        const show = info && info.ring > 0;
        haze.hidden = !(show && state.haze);
        focus.hidden = !(show && state.focus);
        if (!show) return;
        const at = `${info.x.toFixed(1)}px ${info.y.toFixed(1)}px`, r = info.ring;
        if (state.haze) {
            const c = info.sky.join(',');
            haze.style.background = `radial-gradient(circle at ${at}, rgba(${c},.92) 0, rgba(${c},.85) ${r * 0.3}px, rgba(${c},.45) ${r * 0.55}px, rgba(${c},0) ${r * 0.8}px)`;
        }
        if (state.focus) {
            const mask = `radial-gradient(circle at ${at}, #000 0, #000 ${r * 0.45}px, transparent ${r * 0.75}px, transparent ${r * 1.5}px, #000 ${r * 2.3}px)`;
            focus.style.maskImage = focus.style.webkitMaskImage = mask;
        }
    }

    function applyClasses() {
        document.documentElement.classList.toggle('depth-lab-shadow', state.shadow);
        shadowOffset();
    }
    function applyQuality(mode) {
        const quality = ['high', 'low'].includes(mode) ? mode : 'auto';
        document.documentElement.classList.toggle('scale-quality-low', quality === 'low');
    }
    try { applyQuality(localStorage.getItem('scale-quality')); } catch { applyQuality('auto'); }
    window.addEventListener('scale-quality', event => applyQuality(event.detail));

    const style = document.createElement('style');
    style.textContent = `
      .depth-lab-shadow:not(.scale-quality-low):not(.scale-quality-reduced) .depth-radial > .experience-model-stage,
      .depth-lab-shadow:not(.scale-quality-low):not(.scale-quality-reduced) .depth-radial > .experience-stage { filter: drop-shadow(var(--depth-shadow-x, 8px) var(--depth-shadow-y, 12px) 8px rgba(20, 30, 45, .34)); }
      .depth-lab-haze, .depth-lab-focus { position: absolute; inset: 0; pointer-events: none; }
      .depth-lab-focus { backdrop-filter: blur(7px); -webkit-backdrop-filter: blur(7px); }
      .depth-lab-panel { position: fixed; right: 14px; bottom: 64px; z-index: 50; display: grid; gap: 6px; padding: 10px;
        background: var(--surface, #fff); color: var(--text, #1f2328); border-radius: 12px; font: 12px/1.2 Inter, system-ui, sans-serif;
        box-shadow: 0 1px 2px rgba(0,0,0,.08), 0 6px 24px rgba(0,0,0,.12); }
      .depth-lab-panel h2 { margin: 0 0 2px; font-size: 12px; font-weight: 600; }
      .depth-lab-row { display: grid; grid-template-columns: 64px auto; align-items: center; gap: 8px; }
      .depth-lab-row > span { color: #6a717b; }
      .depth-lab-seg { display: flex; gap: 2px; padding: 2px; background: rgba(0,0,0,.05); border-radius: 8px; }
      .depth-lab-seg button { flex: 1; border: 0; background: none; font: inherit; color: #59606a; padding: 4px 8px;
        border-radius: 6px; cursor: pointer; white-space: nowrap; }
      .depth-lab-seg button:hover { color: #1f2328; }
      .depth-lab-hold { margin-top: 2px; border: 0; border-radius: 8px; padding: 7px; font: inherit; cursor: pointer;
        background: #1f2328; color: #fff; user-select: none; touch-action: none; }
      .depth-lab-hold:active { background: #4a515b; }
      .depth-lab-seg button[aria-pressed="true"] { background: #fff; color: #1f2328; box-shadow: 0 1px 2px rgba(0,0,0,.12); }`;
    document.head.append(style);
    applyClasses();
    if (!panelOn) return;

    const ROWS = [
        ['Preset', null, [['default', 'Default'], ['before', 'Before']]],
        ['Lens', 'lens', [['flat', 'Flat'], ['mild', 'Mild'], ['wide', 'Wide']]],
        ['Parallax', 'parallax', [[false, 'Off'], [true, 'On']]],
        ['Light', 'light', [['flat', 'Flat'], ['studio', 'Studio']]],
        ['Shadows', 'shadow', [[false, 'Off'], [true, 'On']]],
        ['Focus ring', 'focus', [[false, 'Off'], [true, 'On']]],
        ['Haze', 'haze', [[false, 'Off'], [true, 'On']]],
    ];
    function build() {
        const panel = document.createElement('section');
        panel.className = 'depth-lab-panel';
        panel.setAttribute('aria-label', 'Depth lab');
        panel.innerHTML = '<h2>Depth lab</h2>';
        const sync = () => {
            for (const button of panel.querySelectorAll('button[data-value]')) {
                const { key, value } = button.dataset;
                const v = JSON.parse(value);
                const pressed = key ? state[key] === v
                    : Object.entries(PRESETS[v]).every(([k, x]) => state[k] === x);
                button.setAttribute('aria-pressed', pressed);
            }
        };
        for (const [label, key, options] of ROWS) {
            const row = document.createElement('div'); row.className = 'depth-lab-row';
            const name = document.createElement('span'); name.textContent = label;
            const seg = document.createElement('div'); seg.className = 'depth-lab-seg';
            for (const [value, text] of options) {
                const b = document.createElement('button');
                b.type = 'button'; b.textContent = text;
                b.dataset.value = JSON.stringify(value);
                if (key) b.dataset.key = key;
                b.addEventListener('click', e => {
                    e.stopPropagation();
                    Object.assign(state, key ? { [key]: value } : PRESETS[value]);
                    if (!state.parallax) { target.x = target.y = eye.x = eye.y = 0; }
                    localStorage.setItem('depthLab', JSON.stringify(state));
                    applyClasses(); sync(); changed();
                });
                seg.append(b);
            }
            row.append(name, seg); panel.append(row);
        }
        // Hold to see the old flat look, release to return to the chosen options.
        const hold = document.createElement('button');
        hold.type = 'button'; hold.className = 'depth-lab-hold'; hold.textContent = 'Hold to compare with Before';
        let kept = null;
        const press = e => { e.preventDefault(); if (kept) return; kept = { ...state }; Object.assign(state, PRESETS.before); applyClasses(); changed(); };
        const release = () => { if (!kept) return; Object.assign(state, kept); kept = null; applyClasses(); changed(); };
        hold.addEventListener('pointerdown', press);
        for (const type of ['pointerup', 'pointerleave', 'pointercancel']) hold.addEventListener(type, release);
        panel.append(hold);
        for (const type of ['pointerdown', 'wheel']) panel.addEventListener(type, e => e.stopPropagation());
        document.body.append(panel);
        sync(); applyClasses();
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build); else build();
})();
