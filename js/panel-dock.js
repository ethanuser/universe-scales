// Where the description panel lives: one card over the explorer, docked against the left or right
// edge (mode 'auto', full height) or floating where it was left ('float'), or in its own window.
// Unpinned (the default), the card hides when the explorer lets go of the item: a docked card
// slides to its side, a floating one fades. Pinned, it stays until closed. Selecting an item
// always brings it back. Kept per browser; phones keep their sheet.
(function () {
    'use strict';
    const KEYS = { mode: 'scale-panel-mode', side: 'scale-panel-side', pinned: 'scale-panel-pinned', glass: 'scale-panel-glass', rect: 'scale-panel-card', window: 'scale-panel-window' };
    const MODES = ['auto', 'float', 'window'];
    const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
    const write = (key, value) => { try { localStorage.setItem(key, value); } catch {} };
    const desktop = () => window.innerWidth > 700;
    const body = document.body;
    const listeners = new Set();

    // The old Pinned mode (a column beside the view) becomes a pinned docked card.
    let mode = read(KEYS.mode);
    let pinned = read(KEYS.pinned) === 'true';
    if (mode === 'pinned' || (!mode && read('scale-panel-hidden') === 'false')) { mode = 'auto'; pinned = true; }
    if (!['auto', 'float'].includes(mode)) mode = 'auto';
    let side = read(KEYS.side) === 'right' ? 'right' : 'left';
    let glass = read(KEYS.glass) !== 'false';
    // The pop-out: always on top (Picture-in-Picture, whose size the browser caps) or a normal
    // window of any size (Options).
    let onTop = read(KEYS.window) !== 'popup';
    const dock = 'auto';
    let resting = mode; // where the card goes back to when a popped-out window closes
    let open = pinned;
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

    // The card's header, docked or floating: it drags the card (off a side to float it, onto a side
    // to dock it) and holds its controls. Side and Float show on a docked card, Dock on a floating one.
    const bar = document.createElement('div');
    bar.className = 'panel-dock-bar';
    bar.title = 'Drag to move';
    bar.innerHTML = `${button('pin', 'Pin', ICONS.pin)}${button('side', 'Move right', ICONS.right)}${button('float', 'Float', ICONS.float)}` +
        `${button('dock', 'Dock', ICONS.left)}${button('window', 'Pop out', ICONS.window)}${button('close', 'Close (P)', ICONS.close)}`;
    // The card resizes from every edge and corner.
    const edges = ['n', 'e', 's', 'w', 'ne', 'se', 'sw', 'nw'].map(dir => {
        const el = document.createElement('div');
        el.className = `panel-dock-edge panel-dock-edge--${dir}`;
        el.dataset.dir = dir;
        return el;
    });
    const preview = document.createElement('div');
    preview.className = 'panel-dock-preview';
    body.append(bar, ...edges, preview);
    // Fullscreen shows only the fullscreen element, so the header and edges move into it and back.
    document.addEventListener('fullscreenchange', () => {
        const full = document.fullscreenElement;
        (full && full !== document.documentElement ? full : body).append(bar, ...edges, preview);
    });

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
        body.dataset.panelGlass = glass ? 'on' : 'off';
        body.classList.toggle('is-panel-open', open);
        body.classList.toggle('is-panel-pinned', pinned);
        // The card always draws over the view, so the explorer's grid never keeps a panel column.
        // The chart keeps its docked details panel for a pinned docked card.
        host()?.classList.add('is-panel-hidden');
        body.classList.toggle('chart-panel-hidden', !(mode === 'auto' && pinned && open));
        if (mode === 'float') placeCard();
        // The card's dock button points at the side the panel goes to.
        const toSide = bar.querySelector('[data-act="dock"]');
        if (toSide.dataset.side !== side) { toSide.dataset.side = side; toSide.innerHTML = ICONS[side]; }
        const pin = bar.querySelector('[data-act="pin"]');
        pin.setAttribute('aria-pressed', String(pinned));
        pin.title = pinned ? 'Unpin' : 'Pin';
        pin.setAttribute('aria-label', pin.title);
        toSide.title = `Dock ${side}`;
        toSide.setAttribute('aria-label', toSide.title);
        // The side button shows where the panel would go.
        const move = bar.querySelector('[data-act="side"]');
        const other = side === 'left' ? 'right' : 'left';
        if (move.dataset.to !== other) {
            move.dataset.to = other;
            move.innerHTML = ICONS[other];
            move.title = `Move ${other}`;
            move.setAttribute('aria-label', move.title);
        }
        document.querySelectorAll('.experience-panel-button').forEach(el => {
            el.setAttribute('aria-pressed', String(mode === 'window' || open));
            el.title = mode === 'window' ? 'Bring back (P)' : (open ? 'Hide (P)' : 'Show (P)');
        });
        mirror();
        listeners.forEach(fn => fn());
    }

    // Modes: 'auto' docks the card on its side, 'float' lets it float, 'window' pops it out.
    // Moving the card shows it.
    function setMode(next, { reveal = true } = {}) {
        if (next === 'side' || next === 'pinned') next = 'auto';
        if (!MODES.includes(next)) return;
        if (next === 'window') { openWindow(); return; }
        if (mode === 'window' && popup && !popup.closed) { const p = popup; popup = null; p.close(); }
        mode = resting = next;
        open = reveal;
        write(KEYS.mode, mode);
        apply();
    }
    function setGlass(on) {
        glass = Boolean(on);
        write(KEYS.glass, String(glass));
        apply();
    }
    // An open docked card changing side glides straight across (css/panel-dock.css, `left`);
    // is-panel-moving lets the scale bar glide with it for that long.
    let moving = 0;
    function setSide(next) {
        next = next === 'right' ? 'right' : 'left';
        if (next !== side && mode === 'auto' && open) {
            body.classList.add('is-panel-moving');
            clearTimeout(moving);
            moving = setTimeout(() => body.classList.remove('is-panel-moving'), 500);
        }
        side = next;
        write(KEYS.side, side);
        apply();
    }
    // P or the close button: the card shows or hides, and a popped-out window comes back.
    function toggle() {
        if (mode === 'window') { setMode(resting); return; }
        open = !open;
        apply();
    }
    function setPinned(next) {
        pinned = Boolean(next);
        write(KEYS.pinned, String(pinned));
        open = true;
        apply();
    }
    // Where the card is, or will be once shown, in window coordinates: the explorer frames a
    // newly selected item in the space the card leaves free.
    function frameRect() {
        if (!desktop() || mode === 'window' || chart()) return null;
        if (mode === 'float') {
            const r = clampRect(rect), top = Math.max(r.y, cardFloor());
            return { left: r.x, top, width: r.w, height: Math.min(r.h, window.innerHeight - top) };
        }
        // Docked: the card's width against its side, from the toolbar (or top) to the bottom.
        const width = parseFloat(getComputedStyle(detail() || body).getPropertyValue('--app-panel-width')) || 340;
        const top = cardFloor();
        return { left: side === 'left' ? 0 : window.innerWidth - width, top, width, height: window.innerHeight - top };
    }
    // An explicit selection shows the card, wherever it is.
    function reveal() {
        if (!desktop() || mode === 'window' || open) return;
        open = true;
        apply();
    }
    // The explorer let go of the item: an unpinned card hides.
    function conceal() {
        if (pinned || mode === 'window' || !open) return;
        open = false;
        apply();
    }

    // --- Own window ------------------------------------------------------------------------------
    // A plain pop-up (panel.html) that js/panel-window.js builds; this page mirrors the panel's
    // content into it, and its arrows use this page's controls.
    function adopt(win) {
        popup = win;
        if (mode !== 'window') resting = mode;
        mode = 'window';
        open = false;
        apply();
        const back = () => {
            if (popup !== win) return;
            clearInterval(watch); popup = null;
            // Closed by the visitor: the card goes back where it was, closed, and the next
            // selection opens it. (The window's own button brings the card back open.)
            setMode(resting, { reveal: false });
        };
        // A pop-up's first blank page fires pagehide when panel.html loads, so poll for closed.
        const watch = setInterval(() => { if (popup !== win) clearInterval(watch); else if (win.closed) back(); }, 500);
    }
    // On top: Chrome and Edge give the panel an always-on-top Picture-in-Picture window (no address
    // bar; the browser caps its size, and no page can raise that). Any size, or other browsers: the
    // plain pop-up.
    function openWindow() {
        const width = Math.round(rect?.w || 420), height = Math.min(760, window.screen?.availHeight || 760);
        const pip = window.documentPictureInPicture;
        if (onTop && pip?.requestWindow && window.PanelWindowSetup) {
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
                adopt(win);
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
        // A microtask, not an animation frame: frames pause while this page is covered or hidden,
        // which is exactly when the window is in use.
        queueMicrotask(() => {
            mirrorQueued = false;
            try { popup.PanelWindow?.show(detail()?.innerHTML || '', itemName, document.documentElement.dataset.theme || ''); } catch {}
        });
    }
    // Follow the panel's content as the explorer rebuilds it.
    new MutationObserver(() => mirror()).observe(document.querySelector('.app-main') || body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['hidden', 'aria-expanded', 'data-open'] });
    new MutationObserver(() => mirror()).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    window.addEventListener('beforeunload', () => { if (popup && !popup.closed) popup.close(); });

    // --- Auto-hide: the explorer conceals the panel when it lets go of the selected object
    // (js/experiences/spatial.js), not while the view is merely zoomed or panned.


    // --- Moving and docking ---------------------------------------------------------------
    // Drag the card's header to move it; let go with the pointer on a window side to dock it there.
    // The card follows the pointer exactly (no easing while it moves) and stops at the toolbar.
    // A side docks when the pointer reaches it, or when the card is already against it and the
    // pointer keeps pushing (PUSH px past where the card stopped). Merely touching a side stays a card.
    const EDGE = 6, PUSH = 24;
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
        // The button came up somewhere the release was not reported (outside the window, say).
        if (event.buttons === 0) { endDrag(); return; }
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
            mode = resting = 'float'; open = true; write(KEYS.mode, mode);
            apply();
        }
        const wantX = px - drag.dx;
        rect = { ...rect, x: wantX, y: Math.max(py - drag.dy, cardFloor()) };
        placeCard();
        const pushLeft = rect.x - wantX, pushRight = wantX - rect.x;
        const target = px < EDGE || pushLeft > PUSH ? 'left'
            : px > window.innerWidth - EDGE || pushRight > PUSH ? 'right' : null;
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
            side = target; write(KEYS.side, side); setMode('auto'); return;
        }
        if (mode === 'float') { write(KEYS.rect, JSON.stringify(rect)); write(KEYS.mode, 'float'); }
        apply();
    }
    bar.addEventListener('pointerdown', event => startDrag(event, bar));
    bar.addEventListener('pointermove', moveDrag);
    bar.addEventListener('pointerup', endDrag);
    bar.addEventListener('pointercancel', endDrag);
    // A release must always end the drag: the pointer may be let go at or past the window's edge
    // (exactly where a card is docked), or lose its capture, and the bar then never hears it.
    bar.addEventListener('lostpointercapture', endDrag);
    window.addEventListener('pointerup', endDrag, true);
    window.addEventListener('pointercancel', endDrag, true);
    window.addEventListener('blur', endDrag);
    bar.addEventListener('click', event => {
        const act = event.target.closest('button')?.dataset.act;
        if (act === 'float') setMode('float');
        else if (act === 'window') setMode('window');
        else if (act === 'dock') setMode('auto');
        else if (act === 'pin') setPinned(!pinned);
        else if (act === 'side') setSide(side === 'left' ? 'right' : 'left');
        else if (act === 'close') toggle();
    });
    // A double click on the header docks a floating card, or floats a docked one.
    bar.addEventListener('dblclick', event => { if (!event.target.closest('button')) setMode(mode === 'float' ? 'auto' : 'float'); });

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
        edge.addEventListener('pointermove', event => { if (resize) { if (event.buttons === 0) endResize(); else resizeTo(event); } });
        edge.addEventListener('pointerup', endResize);
        edge.addEventListener('pointercancel', endResize);
        edge.addEventListener('lostpointercapture', endResize);
    }
    // A double click on the bottom-right corner returns the card to its usual size.
    edges.find(edge => edge.dataset.dir === 'se').addEventListener('dblclick', () => { rect = { x: rect.x, y: rect.y }; placeCard(); write(KEYS.rect, JSON.stringify(rect)); });
    window.addEventListener('resize', () => { if (mode === 'float') placeCard(); });

    // Options: the card's background, glass or solid.
    const glassChoice = document.getElementById('card-glass-toggle');
    const markGlass = () => glassChoice?.querySelectorAll('button').forEach(option =>
        option.setAttribute('aria-checked', String((option.dataset.value === 'on') === glass)));
    glassChoice?.addEventListener('click', event => {
        const option = event.target.closest('button');
        if (option) { setGlass(option.dataset.value === 'on'); markGlass(); }
    });
    markGlass();
    const windowChoice = document.getElementById('card-window-toggle');
    const markWindow = () => windowChoice?.querySelectorAll('button').forEach(option =>
        option.setAttribute('aria-checked', String((option.dataset.value === 'pip') === onTop)));
    windowChoice?.addEventListener('click', event => {
        const option = event.target.closest('button');
        if (!option) return;
        onTop = option.dataset.value === 'pip';
        write(KEYS.window, onTop ? 'pip' : 'popup');
        markWindow();
    });
    markWindow();

    window.PanelDock = {
        get mode() { return mode; },
        get side() { return side; },
        get open() { return open; },
        get popup() { return popup; },
        get dock() { return dock; },
        get pinned() { return pinned; },
        get glass() { return glass; },
        setMode, setSide, setPinned, setGlass, toggle, reveal, conceal, frameRect,
        // The controls live in the card's header now; the explorer still asks for these.
        tools() { return null; },
        closer() { return null; },
        setItem(name) { itemName = name || ''; },
        sync: apply,
        onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
    };
    apply();
})();
