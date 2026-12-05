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
    // A side panel is either pinned (it takes a column) or auto-hiding (it slides over the view
    // and hides while the view moves); either can be closed to its edge tab.
    let open = mode === 'float' || mode === 'pinned';
    let itemName = '';
    let rect = null;
    let popup = null;
    try { rect = JSON.parse(read(KEYS.rect) || 'null'); } catch {}

    const icon = name => window.Icons.svg(name);
    const ICONS = {
        pin: icon('pin'),
        float: icon('picture-in-picture-2'),
        window: icon('external-link'),
        dock: icon('panel-left'),
        close: icon('x'),
        chevron: icon('chevron-right'),
        left: icon('panel-left'),
        right: icon('panel-right')
    };
    const button = (act, label, svg) =>
        `<button type="button" class="panel-dock-button" data-act="${act}" aria-label="${label}" title="${label}">${svg}</button>`;

    // The card's header, which drags the card (onto a side edge to dock it). Docked panels carry
    // the same controls in their status row instead (PanelDock.tools), under the image.
    const bar = document.createElement('div');
    bar.className = 'panel-dock-bar';
    bar.title = 'Drag to move, or onto a side edge to dock';
    bar.innerHTML = `${button('dock', 'Move to the side panel', ICONS.left)}${button('window', 'Open in its own window', ICONS.window)}${button('close', 'Hide the card (P)', ICONS.close)}`;
    const tools = document.createElement('span');
    tools.className = 'panel-dock-tools';
    tools.innerHTML = `${button('pin', 'Pin the panel open', ICONS.pin)}${button('side', 'Move the panel to the right', ICONS.right)}${button('float', 'Float as a card', ICONS.float)}${button('window', 'Open in its own window', ICONS.window)}`;
    // The card resizes from every edge and corner.
    const edges = ['n', 'e', 's', 'w', 'ne', 'se', 'sw', 'nw'].map(dir => {
        const el = document.createElement('div');
        el.className = `panel-dock-edge panel-dock-edge--${dir}`;
        el.dataset.dir = dir;
        return el;
    });
    const handle = document.createElement('button');
    handle.type = 'button';
    handle.className = 'panel-dock-handle';
    handle.innerHTML = `${ICONS.chevron}<span class="panel-dock-handle__name"></span>`;
    const preview = document.createElement('div');
    preview.className = 'panel-dock-preview';
    body.append(bar, ...edges, handle, preview);

    const host = () => document.querySelector('.app-main > .experience');
    const detail = () => document.querySelector('.app-main > .experience .experience-detail');
    const chart = () => body.dataset.experience === 'log';
    const barHeight = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--app-bar-height')) || 56;

    // The card may go anywhere in the window, edges included. While the toolbar shows, CSS
    // eases a card under it down below it (css/panel-dock.css, --panel-card-top).
    const MIN_W = 260, MIN_H = 200;
    function clampRect(r) {
        const w = window.innerWidth, h = window.innerHeight;
        const width = Math.min(Math.max(r?.w || 380, MIN_W), w);
        const height = Math.min(Math.max(r?.h || 480, MIN_H), h);
        const x = Math.min(Math.max(r?.x ?? (side === 'left' ? 16 : w - width - 16), 0), w - width);
        const y = Math.min(Math.max(r?.y ?? barHeight() + 16, 0), h - height);
        return { x, y, w: width, h: height };
    }
    // While the toolbar shows, the card sits no higher than its bottom edge (the CSS floor).
    const cardFloor = () => document.querySelector('.app:not(.is-bar-hidden)') ? barHeight() : 0;
    // Where the card is drawn: its stored top, or the floor when the toolbar holds it lower.
    const shownRect = () => ({ ...rect, y: Math.max(rect.y, cardFloor()) });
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
        // The grid keeps a panel column only for an open pinned panel; the other modes draw over
        // the stage or elsewhere.
        const column = mode === 'pinned' && open;
        host()?.classList.toggle('is-panel-hidden', !column);
        body.classList.toggle('chart-panel-hidden', !column);
        if (mode === 'float') placeCard();
        handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description';
        const label = mode === 'float' ? 'Show the card' : open ? 'Close the panel' : 'Show the description';
        handle.title = `${label} (P)`;
        handle.setAttribute('aria-label', open ? label : `${label}: ${itemName}`);
        handle.setAttribute('aria-expanded', String(open));
        // The card's dock button points at the side the panel goes to.
        const toSide = bar.querySelector('[data-act="dock"]');
        if (toSide.dataset.side !== side) { toSide.dataset.side = side; toSide.innerHTML = ICONS[side]; }
        const pin = tools.querySelector('[data-act="pin"]');
        pin.setAttribute('aria-pressed', String(mode === 'pinned'));
        pin.title = mode === 'pinned' ? 'Pinned: unpin to hide it while you zoom or pan' : 'Pin the panel open';
        pin.setAttribute('aria-label', pin.title);
        // The side button shows where the panel would go.
        const move = tools.querySelector('[data-act="side"]');
        const other = side === 'left' ? 'right' : 'left';
        if (move.dataset.to !== other) {
            move.dataset.to = other;
            move.innerHTML = ICONS[other];
            move.title = `Move the panel to the ${other}`;
            move.setAttribute('aria-label', move.title);
        }
        document.querySelectorAll('.experience-panel-button').forEach(el => {
            el.setAttribute('aria-pressed', String(mode === 'pinned' || mode === 'window' || (mode === 'float' && open)));
            el.title = mode === 'pinned' ? 'Panel pinned: switch to auto-hide (P)'
                : mode === 'auto' ? 'Panel auto-hides: pin it open (P)'
                : mode === 'window' ? 'Panel is in its own window: bring it back (P)'
                : (open ? 'Hide the card (P)' : 'Show the card (P)');
        });
        mirror();
        listeners.forEach(fn => fn());
    }

    function setMode(next, { reveal = false } = {}) {
        if (next === 'side') next = dock;
        if (!MODES.includes(next)) return;
        if (next === 'window') { openWindow(); return; }
        if (mode === 'window' && popup && !popup.closed) { const p = popup; popup = null; p.close(); }
        mode = resting = next;
        if (mode !== 'float') { dock = mode; write(KEYS.dock, dock); }
        open = mode === 'float' || mode === 'pinned' ? true : reveal;
        write(KEYS.mode, mode);
        write('scale-panel-hidden', String(mode !== 'pinned'));
        apply();
    }
    function setSide(next) {
        side = next === 'right' ? 'right' : 'left';
        write(KEYS.side, side);
        apply();
    }
    // P: a side panel or card shows or hides, and a popped-out window comes back into the page.
    // Closing a pinned panel unpins it, so it comes back as an auto-hide panel.
    function toggle() {
        if (mode === 'window') { setMode(resting === 'float' ? 'float' : dock, { reveal: true }); return; }
        if (mode === 'pinned' && open) { setMode('auto'); return; }
        open = !open;
        apply();
    }
    function setPinned(pinned) { setMode(pinned ? 'pinned' : 'auto', { reveal: true }); }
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

    // --- Own window ------------------------------------------------------------------------------
    // Chrome and Edge give the panel an always-on-top Picture-in-Picture window; other browsers get a
    // plain pop-up (panel.html). Either way js/panel-window.js builds it, this page mirrors the
    // panel's content into it, and its arrows use this page's controls.
    function adopt(win, pip = false) {
        popup = win;
        if (mode !== 'window') resting = mode;
        mode = 'window';
        open = false;
        apply();
        const back = () => {
            if (popup !== win) return;
            clearInterval(watch); popup = null;
            setMode(resting === 'float' ? 'float' : dock, { reveal: true });
        };
        const watch = setInterval(() => { if (popup !== win) clearInterval(watch); else if (win.closed) back(); }, 500);
        // A pop-up's first blank page also fires pagehide when panel.html loads, so only the
        // Picture-in-Picture window listens for it; the check above covers both.
        if (pip) win.addEventListener('pagehide', back);
    }
    function openWindow() {
        const width = Math.round(rect?.w || 380), height = Math.min(760, window.screen?.availHeight || 760);
        const pip = window.documentPictureInPicture;
        if (pip?.requestWindow && window.PanelWindowSetup) {
            pip.requestWindow({ width, height }).then(win => {
                // The new window starts empty: it takes this page's stylesheets, then the panel.
                document.querySelectorAll('link[rel="stylesheet"], style').forEach(node => {
                    if (node.tagName === 'LINK') {
                        const link = win.document.createElement('link');
                        link.rel = 'stylesheet';
                        link.href = node.href;
                        win.document.head.append(link);
                    } else win.document.head.append(node.cloneNode(true));
                });
                window.PanelWindowSetup(win, window);
                adopt(win, true);
                mirror();
            }).catch(() => openPopup(width, height));
            return;
        }
        openPopup(width, height);
    }
    function openPopup(width, height) {
        const win = window.open('panel.html', 'universe-scales-panel', `popup,width=${width},height=${height}`);
        if (!win) { window.AppFeedback?.toast?.('Your browser blocked the window. Allow pop-ups for this site and try again.'); return; }
        adopt(win);
        win.addEventListener?.('load', mirror);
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

    // The edge tab: it rides the panel's outer edge, opening a closed panel and closing an open one.
    handle.addEventListener('click', toggle);

    // --- Moving and docking ---------------------------------------------------------------
    // Drag the card's header to move it; let go with the pointer on a window side to dock it there.
    // The card follows the pointer exactly (no easing while it moves) and stops at the toolbar.
    // Docking needs the pointer at the very edge, so a card moved against a side stays a card.
    const EDGE = 6;
    let drag = null, dragFrame = 0, dragPoint = null;
    function startDrag(event, from) {
        if (event.button !== 0 || event.target.closest('button') || !desktop()) return;
        const panel = detail();
        if (mode === 'float' && rect) rect = shownRect();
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
        if (!drag.moved) {
            if (Math.hypot(event.clientX - drag.startX, event.clientY - drag.startY) < 4) return;
            drag.moved = true;
            body.classList.add('is-panel-dragging');
        }
        dragPoint = { x: event.clientX, y: event.clientY };
        // One move per frame, however fast the pointer reports.
        if (!dragFrame) dragFrame = requestAnimationFrame(dragStep);
    }
    function dragStep() {
        dragFrame = 0;
        if (!drag || !dragPoint) return;
        const { x: px, y: py } = dragPoint;
        if (!drag.torn) {
            drag.torn = true;
            rect = { x: px - drag.dx, y: py - drag.dy, w: Math.min(drag.w, 380), h: rect?.h || 440 };
            mode = resting = 'float'; open = true;
            apply();
        }
        rect = { ...rect, x: px - drag.dx, y: Math.max(py - drag.dy, cardFloor()) };
        placeCard();
        const target = px < EDGE ? 'left' : px > window.innerWidth - EDGE ? 'right' : null;
        preview.dataset.side = target || '';
    }
    function endDrag() {
        if (!drag) return;
        if (dragFrame) { cancelAnimationFrame(dragFrame); dragStep(); }
        const target = drag.moved ? preview.dataset.side : '';
        drag = null; dragPoint = null;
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
    bar.addEventListener('pointerdown', event => startDrag(event, bar));
    bar.addEventListener('pointermove', moveDrag);
    bar.addEventListener('pointerup', endDrag);
    bar.addEventListener('pointercancel', endDrag);
    for (const el of [bar, tools]) {
        el.addEventListener('click', event => {
            const act = event.target.closest('button')?.dataset.act;
            if (act === 'float') setMode('float');
            else if (act === 'window') setMode('window');
            else if (act === 'dock') setMode(dock, { reveal: true });
            else if (act === 'pin') setPinned(mode !== 'pinned');
            else if (act === 'side') setSide(side === 'left' ? 'right' : 'left');
            else if (act === 'close') { open = false; apply(); }
        });
    }
    bar.addEventListener('dblclick', event => { if (!event.target.closest('button') && mode === 'float') setMode(dock, { reveal: true }); });

    let resize = null;
    function resizeTo(event) {
        const { dir, x, y, start } = resize, W = window.innerWidth, H = window.innerHeight;
        const dx = event.clientX - x, dy = event.clientY - y;
        let { x: left, y: top, w, h } = start;
        if (dir.includes('e')) w = Math.min(Math.max(start.w + dx, MIN_W), W - start.x);
        if (dir.includes('s')) h = Math.min(Math.max(start.h + dy, MIN_H), H - start.y);
        if (dir.includes('w')) { w = Math.min(Math.max(start.w - dx, MIN_W), start.x + start.w); left = start.x + start.w - w; }
        if (dir.includes('n')) { h = Math.min(Math.max(start.h - dy, MIN_H), start.y + start.h - cardFloor()); top = start.y + start.h - h; }
        rect = { x: left, y: top, w, h };
        placeCard();
    }
    const endResize = () => {
        if (!resize) return;
        resize = null;
        body.classList.remove('is-resizing', 'is-panel-dragging');
        write(KEYS.rect, JSON.stringify(rect));
    };
    for (const edge of edges) {
        edge.addEventListener('pointerdown', event => {
            if (event.button !== 0) return;
            rect = shownRect();
            resize = { dir: edge.dataset.dir, x: event.clientX, y: event.clientY, start: { ...rect } };
            edge.setPointerCapture(event.pointerId);
            body.classList.add('is-resizing', 'is-panel-dragging');
            event.preventDefault();
        });
        edge.addEventListener('pointermove', event => { if (resize) resizeTo(event); });
        edge.addEventListener('pointerup', endResize);
        edge.addEventListener('pointercancel', endResize);
    }
    // A double click on the bottom-right corner returns the card to its usual size.
    edges.find(edge => edge.dataset.dir === 'se').addEventListener('dblclick', () => { rect = { x: rect.x, y: rect.y }; placeCard(); write(KEYS.rect, JSON.stringify(rect)); });
    window.addEventListener('resize', () => { if (mode === 'float') placeCard(); });

    window.PanelDock = {
        get mode() { return mode; },
        get side() { return side; },
        get open() { return open; },
        get popup() { return popup; },
        get dock() { return dock; },
        setMode, setSide, setPinned, toggle, reveal, conceal,
        // The docked panel's controls, placed in its status row by the explorer on every rebuild.
        tools() { return tools; },
        setItem(name) { itemName = name || ''; handle.querySelector('.panel-dock-handle__name').textContent = itemName || 'Description'; },
        sync: apply,
        onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
    };
    apply();
})();
