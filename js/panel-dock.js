// Where the description panel lives: pinned beside the explorer, auto-hidden over it, or a
// floating card. The mode and the docked side are kept per browser. Phones keep their sheet.
(function () {
    'use strict';
    const KEYS = { mode: 'scale-panel-mode', side: 'scale-panel-side', dock: 'scale-panel-dock', rect: 'scale-panel-card' };
    const MODES = ['pinned', 'auto', 'float'];
    const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
    const write = (key, value) => { try { localStorage.setItem(key, value); } catch {} };
    const desktop = () => window.innerWidth > 700;
    const body = document.body;
    const listeners = new Set();

    // Older browsers stored only "hidden": a hidden panel becomes auto-hide, a shown one pinned.
    // New visitors start in auto-hide so the explorer has the whole window.
    let mode = read(KEYS.mode);
    if (!MODES.includes(mode)) mode = read('scale-panel-hidden') === 'false' ? 'pinned' : 'auto';
    let side = read(KEYS.side) === 'right' ? 'right' : 'left';
    let dock = read(KEYS.dock) === 'pinned' ? 'pinned' : (mode === 'pinned' ? 'pinned' : 'auto');
    let open = mode === 'float';
    let itemName = '';
    let rect = null;
    try { rect = JSON.parse(read(KEYS.rect) || 'null'); } catch {}

    const icon = path => `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${path}</svg>`;
    const ICONS = {
        grip: icon('<circle cx="9" cy="7" r="1"/><circle cx="15" cy="7" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="17" r="1"/><circle cx="15" cy="17" r="1"/>'),
        float: icon('<rect x="3" y="4" width="18" height="16"/><rect x="11" y="10" width="7" height="6"/>'),
        dock: icon('<rect x="3" y="4" width="18" height="16"/><path d="M9 4v16"/>'),
        close: icon('<path d="M6 6l12 12M18 6 6 18"/>'),
        chevron: icon('<path d="M9 6l6 6-6 6"/>')
    };

    // Chrome that survives the panel's content being rebuilt on every selection.
    const bar = document.createElement('div');
    bar.className = 'panel-dock-bar';
    bar.innerHTML = `<span class="panel-dock-bar__grip" title="Drag to move the panel">${ICONS.grip}</span>
        <button type="button" class="panel-dock-bar__button" data-act="float" aria-label="Float as a card" title="Float as a card">${ICONS.float}</button>
        <button type="button" class="panel-dock-bar__button" data-act="dock" aria-label="Dock to the side" title="Dock to the side">${ICONS.dock}</button>
        <button type="button" class="panel-dock-bar__button" data-act="close" aria-label="Hide the card" title="Hide the card (P)">${ICONS.close}</button>`;
    const corner = document.createElement('div');
    corner.className = 'panel-dock-corner';
    corner.title = 'Drag to resize';
    const handle = document.createElement('button');
    handle.type = 'button';
    handle.className = 'panel-dock-handle';
    handle.innerHTML = `${ICONS.chevron}<span class="panel-dock-handle__name"></span>`;
    const preview = document.createElement('div');
    preview.className = 'panel-dock-preview';
    body.append(bar, corner, handle, preview);

    const host = () => document.querySelector('.app-main > .experience');
    const chart = () => body.dataset.experience === 'log';
    const barHeight = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--app-bar-height')) || 56;

    function clampRect(r) {
        const top = barHeight() + 8, w = window.innerWidth, h = window.innerHeight;
        const width = Math.min(Math.max(r?.w || 340, 260), w - 16);
        const height = Math.min(Math.max(r?.h || 420, 200), h - top - 8);
        const x = Math.min(Math.max(r?.x ?? (side === 'left' ? 16 : w - width - 16), 8), w - width - 8);
        const y = Math.min(Math.max(r?.y ?? top + 8, top), h - height - 8);
        return { x, y, w: width, h: height };
    }
    function placeCard() {
        rect = clampRect(rect);
        const root = document.documentElement.style;
        root.setProperty('--panel-card-x', `${rect.x}px`);
        root.setProperty('--panel-card-y', `${rect.y}px`);
        root.setProperty('--panel-card-w', `${rect.w}px`);
        root.setProperty('--panel-card-h', `${rect.h}px`);
    }

    function apply() {
        body.dataset.panelMode = mode;
        body.dataset.panelSide = side;
        body.classList.toggle('is-panel-open', open);
        const experience = host();
        // The grid keeps a panel column only when pinned; the other modes draw over the stage.
        experience?.classList.toggle('is-panel-hidden', mode !== 'pinned');
        body.classList.toggle('chart-panel-hidden', mode !== 'pinned');
        if (mode === 'float') placeCard();
        handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description';
        const label = mode === 'float' ? 'Show the card' : 'Show the description';
        handle.title = `${label} (P)`;
        handle.setAttribute('aria-label', `${label}: ${itemName}`);
        document.querySelectorAll('.experience-panel-button').forEach(button => {
            button.setAttribute('aria-pressed', String(mode === 'pinned' || (mode === 'float' && open)));
            button.title = mode === 'pinned' ? 'Panel pinned: switch to auto-hide (P)'
                : mode === 'auto' ? 'Panel auto-hides: pin it open (P)' : (open ? 'Hide the card (P)' : 'Show the card (P)');
        });
        document.querySelectorAll('#panel-mode-toggle button').forEach(button =>
            button.setAttribute('aria-checked', String(button.dataset.value === mode)));
        document.querySelectorAll('#panel-side-toggle button').forEach(button =>
            button.setAttribute('aria-checked', String(button.dataset.value === side)));
        listeners.forEach(fn => fn());
    }

    function setMode(next, { reveal = false } = {}) {
        if (!MODES.includes(next)) return;
        mode = next;
        if (mode !== 'float') { dock = mode; write(KEYS.dock, dock); }
        open = mode === 'float' ? true : reveal;
        write(KEYS.mode, mode);
        write('scale-panel-hidden', String(mode !== 'pinned'));
        apply();
    }
    function setSide(next) {
        side = next === 'right' ? 'right' : 'left';
        write(KEYS.side, side);
        apply();
    }
    // The toolbar button and P: pinned and auto-hide swap; a card shows or hides.
    function toggle() {
        if (mode === 'float') { open = !open; apply(); return; }
        setMode(mode === 'pinned' ? 'auto' : 'pinned');
    }
    function reveal() {
        // Only auto-hide slides in on its own; a card the visitor hid stays hidden until asked for.
        if (!desktop() || mode !== 'auto' || open) return;
        open = true;
        apply();
    }
    function conceal() {
        if (mode !== 'auto' || !open) return;
        open = false;
        apply();
    }

    // --- Auto-hide: zooming or panning the view puts the panel away ------------------------
    const onStage = target => target?.closest?.('.experience-stage-frame, .plot-container');
    let press = null;
    document.addEventListener('wheel', event => { if (onStage(event.target)) conceal(); }, { capture: true, passive: true });
    document.addEventListener('pointerdown', event => {
        press = onStage(event.target) && event.button === 0 ? { x: event.clientX, y: event.clientY } : null;
    }, true);
    document.addEventListener('pointermove', event => {
        if (press && event.buttons && Math.hypot(event.clientX - press.x, event.clientY - press.y) > 6) { press = null; conceal(); }
    }, true);
    document.addEventListener('pointerup', () => { press = null; }, true);
    document.addEventListener('touchmove', event => { if (event.touches.length === 2 && onStage(event.target)) conceal(); }, { capture: true, passive: true });

    handle.addEventListener('click', () => { open = true; apply(); });

    // --- Moving and docking ---------------------------------------------------------------
    // Drag the bar: a docked panel tears off into a card; a card dropped on a side edge docks there.
    const EDGE = 32;
    let drag = null;
    bar.addEventListener('pointerdown', event => {
        if (event.button !== 0 || event.target.closest('button') || !desktop()) return;
        const panel = document.querySelector(chart() ? '#tooltip' : '.app-main > .experience .experience-detail');
        const box = mode === 'float' ? rect : panel?.getBoundingClientRect();
        if (!box) return;
        const x = box.x ?? box.left, y = box.y ?? box.top;
        drag = { dx: event.clientX - x, dy: event.clientY - y, startX: event.clientX, startY: event.clientY, torn: mode === 'float', w: box.w ?? box.width };
        bar.setPointerCapture(event.pointerId);
        event.preventDefault();
    });
    bar.addEventListener('pointermove', event => {
        if (!drag) return;
        if (!drag.torn) {
            if (Math.hypot(event.clientX - drag.startX, event.clientY - drag.startY) < 8) return;
            drag.torn = true;
            rect = { x: event.clientX - drag.dx, y: event.clientY - drag.dy, w: Math.min(drag.w, 380), h: rect?.h || 440 };
            mode = 'float'; open = true;
            apply();
        }
        rect = { ...rect, x: event.clientX - drag.dx, y: event.clientY - drag.dy };
        placeCard();
        const target = event.clientX < EDGE ? 'left' : event.clientX > window.innerWidth - EDGE ? 'right' : null;
        preview.dataset.side = target || '';
        body.classList.toggle('is-panel-dragging', true);
    });
    const endDrag = event => {
        if (!drag) return;
        const target = preview.dataset.side;
        drag = null;
        preview.dataset.side = '';
        body.classList.remove('is-panel-dragging');
        if (target) {
            // Docking by drag keeps the card's last resting place for the next time it floats.
            try { rect = JSON.parse(read(KEYS.rect) || 'null'); } catch { rect = null; }
            side = target; write(KEYS.side, side); setMode(dock, { reveal: true }); return;
        }
        if (mode === 'float') { write(KEYS.rect, JSON.stringify(rect)); write(KEYS.mode, 'float'); }
        apply();
    };
    bar.addEventListener('pointerup', endDrag);
    bar.addEventListener('pointercancel', endDrag);
    bar.addEventListener('dblclick', event => { if (!event.target.closest('button') && mode === 'float') setMode(dock, { reveal: true }); });
    bar.addEventListener('click', event => {
        const act = event.target.closest('button')?.dataset.act;
        if (act === 'float') setMode('float');
        else if (act === 'dock') setMode(dock, { reveal: true });
        else if (act === 'close') { open = false; apply(); }
    });

    let resize = null;
    corner.addEventListener('pointerdown', event => {
        if (event.button !== 0) return;
        resize = { x: event.clientX, y: event.clientY, w: rect.w, h: rect.h };
        corner.setPointerCapture(event.pointerId);
        body.classList.add('is-resizing');
        event.preventDefault();
    });
    corner.addEventListener('pointermove', event => {
        if (!resize) return;
        rect = { ...rect, w: resize.w + event.clientX - resize.x, h: resize.h + event.clientY - resize.y };
        placeCard();
    });
    const endResize = () => {
        if (!resize) return;
        resize = null;
        body.classList.remove('is-resizing');
        write(KEYS.rect, JSON.stringify(rect));
    };
    corner.addEventListener('pointerup', endResize);
    corner.addEventListener('pointercancel', endResize);
    corner.addEventListener('dblclick', () => { rect = { x: rect.x, y: rect.y }; placeCard(); write(KEYS.rect, JSON.stringify(rect)); });
    window.addEventListener('resize', () => { if (mode === 'float') placeCard(); });

    // --- Options -----------------------------------------------------------------------------
    document.getElementById('panel-mode-toggle')?.addEventListener('click', event => {
        const value = event.target.closest('button')?.dataset.value;
        if (value) setMode(value, { reveal: value !== 'pinned' });
    });
    document.getElementById('panel-side-toggle')?.addEventListener('click', event => {
        const value = event.target.closest('button')?.dataset.value;
        if (value) setSide(value);
    });

    window.PanelDock = {
        get mode() { return mode; },
        get side() { return side; },
        get open() { return open; },
        setMode, setSide, toggle, reveal, conceal,
        setItem(name) { itemName = name || ''; handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description'; },
        sync: apply,
        onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
    };
    apply();
})();
