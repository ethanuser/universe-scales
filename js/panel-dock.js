// Where the description panel lives: pinned beside the explorer, auto-hidden over it, a floating
// card, or its own browser window. The mode and the docked side are kept per browser (a window
// cannot reopen itself after a reload, so that one lasts for the visit). Phones keep their sheet.
(function () {
    'use strict';
    const KEYS = { mode: 'scale-panel-mode', side: 'scale-panel-side', dock: 'scale-panel-dock', rect: 'scale-panel-card' };
    const MODES = ['pinned', 'auto', 'float', 'window'];
    const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
    const write = (key, value) => { try { localStorage.setItem(key, value); } catch {} };
    const desktop = () => window.innerWidth > 700;
    const body = document.body;
    const listeners = new Set();

    // Older browsers stored only "hidden": a hidden panel becomes auto-hide, a shown one pinned.
    // New visitors start in auto-hide so the explorer has the whole window.
    let mode = read(KEYS.mode);
    if (!['pinned', 'auto', 'float'].includes(mode)) mode = read('scale-panel-hidden') === 'false' ? 'pinned' : 'auto';
    let side = read(KEYS.side) === 'right' ? 'right' : 'left';
    let dock = read(KEYS.dock) === 'pinned' ? 'pinned' : (mode === 'pinned' ? 'pinned' : 'auto');
    let resting = mode; // the mode to return to when a popped-out window closes
    let open = mode === 'float';
    let itemName = '';
    let rect = null;
    let popup = null;
    try { rect = JSON.parse(read(KEYS.rect) || 'null'); } catch {}

    const icon = path => `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${path}</svg>`;
    const ICONS = {
        grip: icon('<circle cx="9" cy="6" r="1"/><circle cx="15" cy="6" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="18" r="1"/><circle cx="15" cy="18" r="1"/>'),
        float: icon('<rect x="3" y="4" width="18" height="16" rx="2"/><rect x="12" y="11" width="6" height="5" rx="1"/>'),
        window: icon('<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'),
        dock: icon('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/>'),
        close: icon('<path d="M6 6l12 12M18 6 6 18"/>'),
        chevron: icon('<path d="M9 6l6 6-6 6"/>')
    };
    const button = (act, label, svg) =>
        `<button type="button" class="panel-dock-button" data-act="${act}" aria-label="${label}" title="${label}">${svg}</button>`;

    // The card's header. Docked panels carry the same controls in their status row instead
    // (PanelDock.tools), under the image, so nothing floats in the panel's top corner.
    const bar = document.createElement('div');
    bar.className = 'panel-dock-bar';
    bar.innerHTML = `<span class="panel-dock-grip" title="Drag to move, or onto a side edge to dock">${ICONS.grip}</span>
        ${button('dock', 'Dock to the side', ICONS.dock)}${button('window', 'Open in its own window', ICONS.window)}${button('close', 'Hide the card (P)', ICONS.close)}`;
    const tools = document.createElement('span');
    tools.className = 'panel-dock-tools';
    tools.innerHTML = `<span class="panel-dock-grip" title="Drag out to float as a card">${ICONS.grip}</span>
        ${button('float', 'Float as a card', ICONS.float)}${button('window', 'Open in its own window', ICONS.window)}`;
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
    const detail = () => document.querySelector('.app-main > .experience .experience-detail');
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
        // The grid keeps a panel column only when pinned; the other modes draw over the stage
        // or elsewhere.
        host()?.classList.toggle('is-panel-hidden', mode !== 'pinned');
        body.classList.toggle('chart-panel-hidden', mode !== 'pinned');
        if (mode === 'float') placeCard();
        handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description';
        const label = mode === 'float' ? 'Show the card' : 'Show the description';
        handle.title = `${label} (P)`;
        handle.setAttribute('aria-label', `${label}: ${itemName}`);
        document.querySelectorAll('.experience-panel-button').forEach(el => {
            el.setAttribute('aria-pressed', String(mode === 'pinned' || mode === 'window' || (mode === 'float' && open)));
            el.title = mode === 'pinned' ? 'Panel pinned: switch to auto-hide (P)'
                : mode === 'auto' ? 'Panel auto-hides: pin it open (P)'
                : mode === 'window' ? 'Panel is in its own window: bring it back (P)'
                : (open ? 'Hide the card (P)' : 'Show the card (P)');
        });
        document.querySelectorAll('#panel-mode-toggle button').forEach(el =>
            el.setAttribute('aria-checked', String(el.dataset.value === mode)));
        document.querySelectorAll('#panel-side-toggle button').forEach(el =>
            el.setAttribute('aria-checked', String(el.dataset.value === side)));
        mirror();
        listeners.forEach(fn => fn());
    }

    function setMode(next, { reveal = false } = {}) {
        if (!MODES.includes(next)) return;
        if (next === 'window') { openWindow(); return; }
        if (mode === 'window' && popup && !popup.closed) { const p = popup; popup = null; p.close(); }
        mode = resting = next;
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
    // The toolbar button and P: pinned and auto-hide swap, a card shows or hides, and a
    // popped-out window comes back into the page.
    function toggle() {
        if (mode === 'window') { setMode(resting === 'float' ? 'float' : dock, { reveal: true }); return; }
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

    // --- Pop-out window -------------------------------------------------------------------------
    // panel.html mirrors the panel's content from this page (same origin) and steps through items
    // with this page's own controls, so both windows always show the same item.
    function openWindow() {
        const width = Math.round(rect?.w || 380), height = Math.min(820, window.screen?.availHeight || 820);
        const win = window.open('panel.html', 'universe-scales-panel', `popup,width=${width},height=${height}`);
        if (!win) { window.AppFeedback?.toast?.('Your browser blocked the window. Allow pop-ups for this site and try again.'); return; }
        popup = win;
        if (mode !== 'window') resting = mode;
        mode = 'window';
        open = false;
        apply();
        win.addEventListener?.('load', mirror);
        const watch = setInterval(() => {
            if (popup !== win) { clearInterval(watch); return; }
            if (win.closed) { clearInterval(watch); popup = null; setMode(resting === 'float' ? 'float' : dock, { reveal: true }); }
        }, 500);
    }
    let mirrorQueued = false;
    function mirror() {
        if (mode !== 'window' || !popup || popup.closed || mirrorQueued) return;
        mirrorQueued = true;
        requestAnimationFrame(() => {
            mirrorQueued = false;
            try { popup.PanelWindow?.show(detail()?.innerHTML || '', itemName, document.documentElement.dataset.theme || ''); } catch {}
        });
    }
    // Follow the panel's content as the explorer rebuilds it.
    new MutationObserver(() => mirror()).observe(document.querySelector('.app-main') || body, { childList: true, subtree: true, characterData: true });
    new MutationObserver(() => mirror()).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    window.addEventListener('beforeunload', () => { if (popup && !popup.closed) popup.close(); });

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
    // Drag a grip: a docked panel tears off into a card; a card dropped on a side edge docks there.
    const EDGE = 32;
    let drag = null;
    function startDrag(event, from) {
        if (event.button !== 0 || event.target.closest('button') || !desktop()) return;
        const panel = detail();
        const box = mode === 'float' ? rect : panel?.getBoundingClientRect();
        if (!box) return;
        const x = box.x ?? box.left, y = box.y ?? box.top;
        // A docked panel tears off with the pointer near the card's header, wherever it was grabbed.
        drag = {
            from, startX: event.clientX, startY: event.clientY, torn: mode === 'float', w: box.w ?? box.width,
            dx: mode === 'float' ? event.clientX - x : Math.min(80, (box.w ?? box.width) / 3), dy: mode === 'float' ? event.clientY - y : 18
        };
        from.setPointerCapture(event.pointerId);
        event.preventDefault();
    }
    function moveDrag(event) {
        if (!drag) return;
        if (!drag.torn) {
            if (Math.hypot(event.clientX - drag.startX, event.clientY - drag.startY) < 8) return;
            drag.torn = true;
            rect = { x: event.clientX - drag.dx, y: event.clientY - drag.dy, w: Math.min(drag.w, 380), h: rect?.h || 440 };
            mode = resting = 'float'; open = true;
            apply();
        }
        rect = { ...rect, x: event.clientX - drag.dx, y: event.clientY - drag.dy };
        placeCard();
        const target = event.clientX < EDGE ? 'left' : event.clientX > window.innerWidth - EDGE ? 'right' : null;
        preview.dataset.side = target || '';
        body.classList.add('is-panel-dragging');
    }
    function endDrag() {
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
    }
    for (const el of [bar, tools]) {
        const grip = el === bar ? bar : tools.querySelector('.panel-dock-grip');
        grip.addEventListener('pointerdown', event => startDrag(event, grip));
        grip.addEventListener('pointermove', moveDrag);
        grip.addEventListener('pointerup', endDrag);
        grip.addEventListener('pointercancel', endDrag);
        el.addEventListener('click', event => {
            const act = event.target.closest('button')?.dataset.act;
            if (act === 'float') setMode('float');
            else if (act === 'window') setMode('window');
            else if (act === 'dock') setMode(dock, { reveal: true });
            else if (act === 'close') { open = false; apply(); }
        });
    }
    bar.addEventListener('dblclick', event => { if (!event.target.closest('button') && mode === 'float') setMode(dock, { reveal: true }); });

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
        get popup() { return popup; },
        setMode, setSide, toggle, reveal, conceal,
        // The docked panel's controls, placed in its status row by the explorer on every rebuild.
        tools() { return tools; },
        setItem(name) { itemName = name || ''; handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description'; },
        sync: apply,
        onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
    };
    apply();
})();
