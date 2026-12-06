(function (root) {
    const R = (root.ScaleRenderers = root.ScaleRenderers || {});
    const { svg, dom, Slider, number, button } = ScaleControls;
    const { log, power, clamp, countCluster } = ScaleMath;
    const line = (x1, y1, x2, y2) => svg('line', { x1, y1, x2, y2, stroke: 'currentColor', 'stroke-width': 2 });
    const MIN_DRAWN_PX = 0.5;
    const MIN_MODEL_PX = 4;
    const IN_VIEW_PX = 14;
    // A selected object is framed to about 55% of the smaller side of the space it is shown in
    // (in decades above the ring size), so it and its in-model labels read clearly on any window
    // shape. `free` is that space (freeFrame); without it, the whole stage.
    function frameZoom(ctx, free = null) {
        const box = stageSize(ctx.stage);
        const viewWidth = box.width < 600 ? 560 : 1000;
        const scale = Math.min(box.width / viewWidth, box.height / 500) || 1;
        const side = Math.min(free?.width ?? box.width, free?.height ?? box.height);
        const wanted = 0.55 * side / (ScaleJourney.RADIAL_SIZE * scale);
        return Math.log10(clamp(wanted || 1.8, 1.2, 4));
    }
    // The largest part of the stage that the toolbar (while shown) and the description card leave
    // free, measured when an item is selected: its size, and how far its centre is from the
    // stage's centre in pixels. Among the spaces beside, above and below the card, the one with
    // the largest smaller side wins, since that is what limits how large the item can be framed.
    function freeFrame(ctx) {
        const stage = ctx.stage.getBoundingClientRect();
        let { left, top, right, bottom } = stage;
        const bar = document.querySelector('.app:not(.is-bar-hidden) > .app-bar, .app:not(.is-bar-hidden) .app-bar');
        if (bar) top = Math.max(top, bar.getBoundingClientRect().bottom);
        const card = window.PanelDock?.frameRect?.();
        if (card) {
            const c = { left: card.left, top: card.top, right: card.left + card.width, bottom: card.top + card.height };
            if (c.left < right && c.right > left && c.top < bottom && c.bottom > top) {
                const side = r => Math.min(r.right - r.left, r.bottom - r.top);
                ({ left, top, right, bottom } = [
                    { left, top, right: Math.min(right, c.left), bottom },
                    { left: Math.max(left, c.right), top, right, bottom },
                    { left, top, right, bottom: Math.min(bottom, c.top) },
                    { left, top: Math.max(top, c.bottom), right, bottom }
                ].reduce((a, b) => side(b) > side(a) ? b : a));
            }
        }
        return {
            width: Math.max(1, right - left), height: Math.max(1, bottom - top),
            x: (left + right) / 2 - (stage.left + stage.right) / 2, y: (top + bottom) / 2 - (stage.top + stage.bottom) / 2
        };
    }      // an object this large on screen counts as "in view"
    // Item names live in their own SVG layer above the stage. The stage is rebuilt every frame,
    // and rebuilding about 25 text nodes each time was most of the layout work while zooming, so
    // these nodes persist and only their transform and opacity change. They are set at a fixed
    // size and scaled, which also avoids shaping the text again at every new size.
    // When two names collide, the smaller object's name fades out over a moment rather than
    // vanishing, and comes back the same way. A fading name no longer takes up room.
    const LABEL_FADE_SECONDS = 0.22, LABEL_BASE_PX = 100;
    function labelFader(ctx, redraw) {
        const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
        const layer = svg('svg', { class: 'experience-label-layer', 'aria-hidden': 'true' });
        ctx.stageFrame.append(layer);
        const nodes = new Map(), shown = new Set();
        let alpha = new Map(), time = 0, frame = 0;
        return labels => {
            const viewBox = ctx.stage.getAttribute('viewBox');
            if (layer.getAttribute('viewBox') !== viewBox) layer.setAttribute('viewBox', viewBox);
            const now = performance.now();
            const step = reduceMotion.matches ? 1 : Math.min(0.05, (now - time) / 1000) / LABEL_FADE_SECONDS;
            time = now;
            const next = new Map(), kept = [];
            const visible = new Set();
            let moving = false;
            for (const label of labels.sort((a, b) => b.rank - a.rank)) {
                const previous = alpha.get(label.key);
                // A faded name waits for a little clear space, so it does not flicker at the edge.
                const margin = previous != null && previous < 1 ? 0.2 * label.fontSize : 0;
                const box = { left: label.x - label.width / 2 - margin, right: label.x + label.width / 2 + margin,
                    top: label.y - label.fontSize - margin, bottom: label.y + 0.25 * label.fontSize + margin };
                const blocked = kept.some(other => box.left < other.right && box.right > other.left &&
                    box.top < other.bottom && box.bottom > other.top);
                const target = blocked ? 0 : 1;
                const value = target > (previous ?? target) ? Math.min(1, previous + step)
                    : Math.max(target, (previous ?? target) - step);
                next.set(label.key, value);
                if (value !== target) moving = true;
                if (!blocked) kept.push({ ...box, priority: label.selected ? 200 : 100 });
                if (value <= 0) continue;
                let node = nodes.get(label.key);
                if (!node) {
                    node = svg('text', { 'text-anchor': 'middle', class: 'journey-object-label' }, label.name);
                    nodes.set(label.key, node);
                    layer.append(node);
                }
                node.setAttribute('transform', `translate(${label.x} ${label.y}) scale(${label.fontSize / LABEL_BASE_PX})`);
                node.setAttribute('opacity', label.opacity * value);
                if (label.selected !== node._selected) {
                    node._selected = label.selected;
                    node.classList.toggle('is-selected', label.selected);
                }
                if (node._hidden) { node._hidden = false; node.style.display = ''; }
                visible.add(label.key);
            }
            for (const key of shown) {
                if (visible.has(key)) continue;
                const node = nodes.get(key);
                node._hidden = true;
                node.style.display = 'none';
            }
            shown.clear();
            for (const key of visible) shown.add(key);
            // Model annotations give way to these names (resolveLabelCollisions).
            ctx.stage._labelBoxes = kept;
            alpha = next;
            if (moving && !frame) frame = requestAnimationFrame(() => { frame = 0; redraw(); });
        };
    }
    function createSpatialInput(element, { interaction = {}, onStart, onPan, onPinch, onEnd }) {
        const previousTouchAction = element.style.touchAction;
        const previousUserSelect = element.style.userSelect;
        // pinch: two touch points; their spread ratio zooms (onPinch) until either lifts.
        let active = null, dragged = 0, pinch = null;
        const spread = () => Math.hypot(pinch.points[0].x - pinch.points[1].x, pinch.points[0].y - pinch.points[1].y);
        const controls = 'button,input,select,textarea,option,a,[contenteditable="true"],[role="button"],.experience-camera-slider,.experience-scalebar';
        element.style.touchAction = 'none';
        element.style.userSelect = 'none';
        const isControl = target => Boolean(target.closest?.(controls));
        const hover = event => {
            if (event?.pointerType === 'touch') return;
            const item = event && !isControl(event.target)
                ? interaction.pick?.(event.clientX, event.clientY) || null : null;
            interaction.hover?.(item, event && !isControl(event.target)
                ? { x: event.clientX, y: event.clientY } : null);
            element.classList.toggle('is-model-hovered', Boolean(item));
        };
        const pointerdown = event => {
            if (active && !pinch && onPinch && event.pointerType === 'touch' && active.pointerType === 'touch') {
                if (active.rotating) interaction.releaseRotate?.(active.rotating, event.timeStamp);
                active.rotating = null;
                try { element.setPointerCapture(event.pointerId); } catch {}
                pinch = { points: [{ id: active.id, x: active.x, y: active.y }, { id: event.pointerId, x: event.clientX, y: event.clientY }] };
                pinch.distance = spread();
                dragged = Math.max(dragged, 10);
                event.preventDefault();
                return;
            }
            if (active || event.button > 2 || isControl(event.target)) return;
            onStart?.(event);
            let captured = false;
            try {
                element.setPointerCapture(event.pointerId);
                captured = true;
            } catch { /* Pointer may already have become inactive. */ }
            // Shift-drag or a middle-button drag always pans, even over an object.
            const panOnly = event.shiftKey || event.button === 1 || event.button === 2;
            const rotating = panOnly ? null : interaction.pick?.(event.clientX, event.clientY) || null;
            if (rotating) interaction.beginRotate?.(rotating, event.timeStamp);
            interaction.hover?.(null, null);
            active = {
                id: event.pointerId, x: event.clientX, y: event.clientY,
                movedAt: event.timeStamp, velocity: 0, captured,
                rotating, pointerType: event.pointerType
            };
            dragged = 0;
            event.preventDefault();
            element.classList.remove('is-model-hovered');
            element.classList.add('is-dragging');
        };
        const pointermove = event => {
            if (pinch) {
                const point = pinch.points.find(p => p.id === event.pointerId);
                if (!point) return;
                point.x = event.clientX; point.y = event.clientY;
                const distance = spread();
                if (distance > 0 && pinch.distance > 0) onPinch(distance / pinch.distance);
                pinch.distance = distance;
                event.preventDefault();
                return;
            }
            if (!active) { hover(event); return; }
            if (event.pointerId !== active.id) return;
            const dx = event.clientX - active.x;
            const dy = event.clientY - active.y;
            active.x = event.clientX;
            active.y = event.clientY;
            if (!dx && !dy) return;
            dragged += Math.hypot(dx, dy);
            const dt = Math.max(8, event.timeStamp - active.movedAt) / 1000;
            active.movedAt = event.timeStamp;
            if (active.rotating) {
                interaction.hover?.(null, { x: event.clientX, y: event.clientY });
                interaction.rotate?.(active.rotating, dx, dy, event.timeStamp);
            } else {
                active.velocity = 0.65 * active.velocity + 0.35 * -dx * 0.0012 / dt;
                onPan?.(dx, dy, event);
            }
            event.preventDefault();
        };
        const finish = (event, canceled = false) => {
            if (pinch) {
                if (!pinch.points.some(p => p.id === event.pointerId)) return;
                // Lifting either finger ends the gesture; nothing pans or flings afterwards.
                for (const point of pinch.points)
                    if (element.hasPointerCapture?.(point.id)) try { element.releasePointerCapture(point.id); } catch {}
                pinch = null; active = null;
                element.classList.remove('is-dragging');
                return;
            }
            if (!active || (event.pointerId != null && event.pointerId !== active.id)) return;
            const gesture = active;
            active = null;
            if (gesture.rotating) interaction.releaseRotate?.(gesture.rotating, event.timeStamp);
            onEnd?.(!canceled && !gesture.rotating && dragged > 5 && event.type === 'pointerup' &&
                event.timeStamp - gesture.movedAt < 100 ? gesture.velocity : 0, event, canceled);
            element.classList.remove('is-dragging');
            if (gesture.captured && event.type !== 'lostpointercapture' &&
                element.hasPointerCapture?.(gesture.id)) {
                try { element.releasePointerCapture(gesture.id); } catch { /* Already released. */ }
            }
            hover(event.type === 'pointerup' && gesture.pointerType !== 'touch' ? event : null);
        };
        const pointerup = event => finish(event);
        const pointercancel = event => finish(event, true);
        const lostpointercapture = event => finish(event, true);
        const pointerleave = () => { if (!active) hover(null); };
        const dragstart = event => event.preventDefault();
        const contextmenu = event => event.preventDefault();  // right-drag pans
        const listeners = { pointerdown, pointermove, pointerup, pointercancel, lostpointercapture, pointerleave, dragstart, contextmenu };
        for (const [name, listener] of Object.entries(listeners)) element.addEventListener(name, listener);
        return {
            isControlTarget: isControl,
            consumeDraggedClick() {
                const wasDragged = dragged > 5;
                dragged = 0;
                return wasDragged;
            },
            dispose() {
                for (const [name, listener] of Object.entries(listeners)) element.removeEventListener(name, listener);
                if (active) finish({ type: 'pointercancel', pointerId: active.id, timeStamp: active.movedAt }, true);
                element.style.touchAction = previousTouchAction;
                element.style.userSelect = previousUserSelect;
                element.classList.remove('is-dragging', 'is-model-hovered');
            }
        };
    }
    R.createSpatialInput = createSpatialInput;
    // The stage's size, kept current by a ResizeObserver. Reading layout every frame,
    // right after the SVG is rebuilt, forced a synchronous layout on each frame.
    function stageSize(stage) {
        if (!stage._sizeObserver && typeof ResizeObserver !== 'undefined') {
            stage._size = stage.getBoundingClientRect();
            stage._sizeObserver = new ResizeObserver(([entry]) => {
                const box = entry.borderBoxSize?.[0];
                const size = box ? { width: box.inlineSize, height: box.blockSize } : entry.target.getBoundingClientRect();
                if (size.width === stage._size?.width && size.height === stage._size?.height) return;
                stage._size = size;
                stage._onResize?.();
            });
            stage._sizeObserver.observe(stage);
        }
        return stage._size || stage.getBoundingClientRect();
    }
    R.stageSize = stageSize;
    function viewport(ctx) {
        const box = stageSize(ctx.stage);
        const width = box.width < 600 ? 560 : 1000;
        const left = (1000 - width) / 2;
        // Setting it invalidates the whole SVG even when the value is the same.
        const viewBox = `${left} 0 ${width} 500`;
        if (ctx.stage.getAttribute('viewBox') !== viewBox) ctx.stage.setAttribute('viewBox', viewBox);
        const scale = Math.min(box.width / width, box.height / 500) || 1;
        // The viewBox is centered and letterboxed, so a window wider or taller than 2:1
        // shows more of the stage than the viewBox itself; cull against what is shown.
        const shownWidth = Math.max(width, (box.width || 0) / scale), shownHeight = Math.max(500, (box.height || 0) / scale);
        const bounds = { left: 500 - shownWidth / 2, width: shownWidth, top: 250 - shownHeight / 2, height: shownHeight };
        const aspectRatio = shownHeight / shownWidth;
        return { left, width, scale, bounds, aspectRatio, placementKey: ScaleJourney.radialAspect(width, aspectRatio).key };
    }
    const inBounds = (view, x, y) => x >= view.bounds.left && x <= view.bounds.left + view.bounds.width &&
        y >= view.bounds.top && y <= view.bounds.top + view.bounds.height;
    // The observable universe's model has a cutaway facing the viewer, a hole about a quarter
    // of its drawn extent in radius. Once that hole covers the whole stage nothing of the shell
    // is visible, so stop drawing it rather than carry an enormous depth range.
    // Zooming inside it, the container dissolves so the objects it holds stand out: fully
    // drawn up to 0.75 times the stage's smaller side (about its own framed size), gone by 1.6 times.
    function containerFade(view, extent) {
        const t = clamp((extent / Math.min(view.bounds.width, view.bounds.height) - 0.75) / 0.85, 0, 1);
        return 1 - t * t * (3 - 2 * t);
    }
    function containerCoversStage(view, x, center, extent) {
        const { left, top, width, height } = view.bounds;
        const far = Math.max(...[[left, top], [left + width, top], [left, top + height], [left + width, top + height]]
            .map(([cx, cy]) => Math.hypot(cx - x, cy - center)));
        return 0.2 * extent > far;
    }
    const mix = (a, b, amount) => a.map((value, index) =>
        Math.round(value + (b[index] - value) * clamp(amount, 0, 1))
    );
    function ramp(value, stops) {
        if (value <= stops[0][0]) return stops[0][1];
        for (let index = 1; index < stops.length; index++) {
            if (value <= stops[index][0]) {
                const [startAt, startColor] = stops[index - 1];
                const [endAt, endColor] = stops[index];
                return mix(startColor, endColor, (value - startAt) / (endAt - startAt));
            }
        }
        return stops.at(-1)[1];
    }
    function navigation(ctx, order, zoom, render, layoutOptions = () => ({}), interaction = {}) {
        ctx.comparison.hidden = true;
        ctx.updateComparison = () => {};
        const camera = new ScaleJourney.Camera(zoom.value, Number(zoom.input.min), Number(zoom.input.max));
        const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
        let frame, previousTime, disposed = false, pinnedFocus = null, pinnedExponent = null, observed = [];
        // lockActive: the selected item also holds the view (centered, zoom-in limit). Panning
        // ends the lock but keeps the item selected.
        let lockActive = false, zoomIn = null, zoomOut = null;
        const focusTransition = new ScaleJourney.FocusTransition();
        // Radial view: a selected object is centered by panning to it. A selection glide is
        // one zoom about the fixed point shared by the start and end views, so every object
        // moves along a straight line. Inward zoom then returns to the shared origin;
        // only interrupting a glide freezes a new reference, not every wheel event.
        let anchor = null, panGlide = null;
        // A selection is centred in the free part of the stage (freeFrame), not the stage's
        // centre: frameShift is that offset in pixels, fixed when the item is selected.
        let frameShift = { x: 0, y: 0 };
        const unitsPerPixel = exponent => {
            const box = ScaleRenderers.stageSize(ctx.stage);
            const viewWidth = box.width < 600 ? 560 : 1000;
            const scale = Math.min(box.width / viewWidth, box.height / 500) || 1;
            return 10 ** (exponent * (layoutOptions().exponentFactor ?? 1)) / ScaleJourney.RADIAL_SIZE / scale;
        };
        // A docked, open card moves the whole view's centre (where zooming converges) to the
        // middle of the space beside it; viewShift eases there and back as the card comes and goes.
        let viewShift = { x: 0, y: 0 };
        const shiftTarget = () => {
            const dock = window.PanelDock;
            if (!layoutOptions().radial || !dock || dock.mode !== 'auto' || !dock.open) return { x: 0, y: 0 };
            const card = dock.frameRect?.();
            return card ? { x: (dock.side === 'left' ? 1 : -1) * card.width / 2, y: 0 } : { x: 0, y: 0 };
        };
        const stepShift = dt => {
            const target = shiftTarget(), dx = target.x - viewShift.x;
            if (Math.abs(dx) < 0.5 || reduceMotion.matches) { viewShift = target; return false; }
            // Quick as the card slides in, slower as it slides away (matching css/panel-dock.css).
            const tau = Math.abs(target.x) > Math.abs(viewShift.x) ? 0.07 : 0.14;
            viewShift = { x: viewShift.x + dx * (1 - Math.exp(-Math.min(dt, 0.05) / tau)), y: 0 };
            return true;
        };
        // What the renderer draws: the pan, moved by viewShift.
        const drawnPan = exponent => {
            const point = panAt(exponent);
            if (!viewShift.x && !viewShift.y) return point;
            const u = unitsPerPixel(exponent);
            return { x: point.x - viewShift.x * u, y: point.y + viewShift.y * u };
        };
        // The view centre that shows a world point at the shifted spot.
        const shifted = (point, exponent) => {
            if (!point || (!frameShift.x && !frameShift.y)) return point;
            const u = unitsPerPixel(exponent);
            return { x: point.x - frameShift.x * u, y: point.y + frameShift.y * u };
        };
        const panAt = exponent => {
            if (panGlide) {
                const { from, to, start, end, startTime, seconds } = panGlide;
                const zooming = Math.abs(end - start) >= 0.05;
                const elapsed = (performance.now() - startTime) / 1000;
                if (zooming ? camera.glideTime == null : elapsed >= seconds) {
                    anchor = { index: panGlide.index, exponent: end };
                    panGlide = null;
                } else if (zooming) {
                    // Counts zoom their camera at twice the layout's rate (exponentFactor).
                    const f = layoutOptions().exponentFactor ?? 1;
                    const q = 10 ** ((start - end) * f), grow = 10 ** ((exponent - start) * f);
                    const fixed = axis => (from[axis] - to[axis] * q) / (1 - q);
                    return { x: fixed('x') - (fixed('x') - from.x) * grow, y: fixed('y') - (fixed('y') - from.y) * grow };
                } else {
                    const u = clamp(elapsed / seconds, 0, 1), eased = u * u * (3 - 2 * u);
                    return { x: from.x + (to.x - from.x) * eased, y: from.y + (to.y - from.y) * eased };
                }
            }
            if (!anchor) return { x: 0, y: 0 };
            // A settled selection follows its item (the layout may still be refining);
            // a frozen manual pan keeps its world point.
            const locked = anchor.index != null && anchor.index === pinnedFocus && lockActive;
            const point = anchor.index != null
                ? shifted(layoutOptions().radialWorld?.(anchor.index), locked ? exponent : anchor.exponent) : anchor;
            if (!point) return { x: 0, y: 0 };
            const f = layoutOptions().exponentFactor ?? 1;
            // A selected object stays centered while zooming into it. Zooming out from it eases
            // the view back to the shared center over half a decade, by which point the lock
            // releases, so coming back toward its size never re-centers on it.
            if (locked) {
                const out = pinnedExponent == null ? 0 : (exponent - pinnedExponent) * f;
                const u = clamp(out / 0.5, 0, 1), weight = 1 - u * u * (3 - 2 * u);
                return { x: point.x * weight, y: point.y * weight };
            }
            // A frozen view (after a drag, or a released selection) eases back to the shared
            // center as you keep zooming in either direction, so it never snaps back onto the
            // item it was centered on.
            if (anchor.manual && exponent > anchor.exponent) {
                const u = clamp((exponent - anchor.exponent) * f / 1.5, 0, 1), weight = 1 - u * u * (3 - 2 * u);
                return { x: point.x * weight, y: point.y * weight };
            }
            return ScaleJourney.radialReturnPan(point, exponent * f, anchor.exponent * f, anchor.manual ? 2 : 1);
        };
        // The return of a manual pan to the shared center is one-way. Once it has finished the
        // pan is forgotten, and reversing the zoom partway keeps the view where it is now, so
        // zooming back past the scale where you panned never re-centers on that point.
        let panTrack = null;
        const settlePan = exponent => {
            if (!anchor?.manual || panGlide) { panTrack = null; return; }
            const point = panAt(exponent);
            // Both eases end at exactly zero.
            if (point.x === 0 && point.y === 0) { anchor = null; panTrack = null; return; }
            if (panTrack?.anchor === anchor && exponent !== panTrack.exponent) {
                const direction = Math.sign(exponent - panTrack.exponent);
                if (panTrack.direction && direction !== panTrack.direction && exponent !== anchor.exponent)
                    anchor = { x: point.x, y: point.y, exponent, manual: true };
                panTrack = { anchor, exponent, direction };
            } else if (panTrack?.anchor !== anchor) panTrack = { anchor, exponent, direction: 0 };
        };
        const freezePan = () => {
            if (!layoutOptions().radial || !panGlide) return;
            anchor = { ...panAt(camera.value), exponent: camera.value };
            panGlide = null;
        };
        const glidePan = (index, exponent, seconds) => {
            const to = shifted(layoutOptions().radialWorld?.(index), exponent);
            const from = { ...panAt(camera.value) };
            // A selection that brings the docked card in would otherwise slide the view sideways
            // (viewShift easing) and then zoom. Instead the view centre moves at once and the
            // glide's start absorbs it, so nothing jumps and the item zooms along one straight
            // path to where it sits beside the card.
            const target = shiftTarget();
            if (seconds > 0 && (target.x !== viewShift.x || target.y !== viewShift.y)) {
                const u = unitsPerPixel(camera.value);
                from.x += (target.x - viewShift.x) * u;
                from.y -= (target.y - viewShift.y) * u;
                viewShift = target;
            }
            if (to && seconds > 0)
                panGlide = { index, from, to, start: camera.value, end: exponent, startTime: performance.now(), seconds };
            else { anchor = { index, exponent }; panGlide = null; }
        };
        const currentPose = () => {
            const options = layoutOptions(), exponent = camera.value * (options.exponentFactor ?? 1);
            if (options.radial) return { exponent, worldX: 0 };
            const entries = ScaleJourney.layout(ctx.items, exponent, options.order ?? order,
                { ...options, ...focusTransition.options() });
            return { exponent, worldX: entries[0].cameraWorld };
        };
        const apply = () => {
            zoom.set(camera.value);
            // The zoom buttons show when they can do nothing more.
            if (zoomIn) {
                zoomIn.disabled = camera.target <= lockLimit(camera.min) + 1e-3;
                zoomOut.disabled = camera.target >= camera.max - 1e-3;
            }
            const options = layoutOptions();
            if (options.radial) {
                settlePan(camera.value);
                if (camera.glideTime == null) {
                    // An explicit selection holds while its object stays near the size it was
                    // framed at; zooming further away deselects it.
                    const delta = pinnedExponent == null ? 0 : (camera.value - pinnedExponent) * (options.exponentFactor ?? 1);
                    // Zooming in from a panned view heads back to the shared centre, away from the
                    // item, so that lets it go too.
                    const inward = anchor?.manual && !lockActive ? (anchor.exponent - camera.value) * (options.exponentFactor ?? 1) : 0;
                    if (pinnedFocus != null && (delta > 0.5 || inward > 0.15)) {
                        // A locked view has already eased back to the center (see panAt); a
                        // panned view keeps its frozen point.
                        if (lockActive) anchor = null;
                        pinnedFocus = pinnedExponent = null;
                        lockActive = false;
                        // Letting go of the selection puts an auto-hide panel away.
                        window.PanelDock?.conceal();
                    }
                    if (pinnedFocus == null) {
                        // Otherwise describe the on-screen object nearest the camera's scale,
                        // or nothing when no object is in view.
                        const best = observed.reduce((a, b) => (!a || b.distance < a.distance ? b : a), null);
                        if (!best || best.distance > 1) {
                            // Nothing in view to describe: an auto-hide panel goes away too.
                            window.PanelDock?.conceal();
                            // Items are sorted by size; name the nearest on each side of the camera.
                            const larger = ctx.items.findIndex((_, i) => ScaleJourney.frameExponent(ctx.items, i, order) > camera.value);
                            ctx.clearFocus({ smaller: larger === -1 ? ctx.items.length - 1 : larger - 1,
                                larger: larger === -1 ? null : larger });
                        }
                        else if (best.index !== ctx.index || ctx.noFocus || ctx.explicitSelection) ctx.focus(best.index, false);
                    }
                }
                render();
                return;
            }
            const entries = ScaleJourney.layout(ctx.items,camera.value*(options.exponentFactor??1),options.order??order,
                {...options, ...focusTransition.options()});
            const focusEntries = options.maxFocusSize
                ? entries.filter(entry => entry.visible && entry.size <= options.maxFocusSize)
                : entries;
            const focusPool = focusEntries.length ? focusEntries : entries;
            const focused = focusPool.reduce((best,entry) =>
                Math.abs(entry.x-500) < Math.abs(best.x-500) ? entry : best
            , focusPool[0]);
            const index = focused.index;
            if (!focusTransition.moving && camera.glideTime == null && index !== ctx.index) ctx.focus(index, false);
            render();
        };
        const animate = now => {
            if (disposed) return;
            const dt = Math.max(0, (now - (previousTime ?? now - 16)) / 1000);
            const moving = camera.step(camera.glideTime != null ? dt : Math.min(0.05, dt));
            const focusing = focusTransition.step(dt);
            const shifting = stepShift(dt);
            previousTime = now;
            apply();
            frame = moving || focusing || panGlide || shifting ? requestAnimationFrame(animate) : null;
            if (!frame) previousTime = null;
        };
        // While a selection is locked, zooming in stops LOCK_ZOOM_IN decades past its framing.
        const LOCK_ZOOM_IN = 1;
        // The slider nudges when zooming hits a limit, so a stopped zoom does not look broken.
        let bumpedAt = 0;
        const bump = () => {
            if (performance.now() - bumpedAt < 500) return;
            bumpedAt = performance.now();
            AppFeedback.replay(zoom.element, 'is-at-limit');
        };
        const lockLimit = value => lockActive && pinnedFocus != null && pinnedExponent != null && layoutOptions().radial
            ? Math.max(value, pinnedExponent - LOCK_ZOOM_IN / (layoutOptions().exponentFactor ?? 1)) : value;
        const aim = (value, focusIndex, focusWindow = 0.3) => {
            freezePan();
            if (focusIndex == null) {
                const limited = lockLimit(value);
                if (limited !== value) bump();
                value = limited;
            }
            // Radial views keep an explicit selection through small manual zooms (see apply).
            if (focusIndex != null || !layoutOptions().radial) {
                pinnedFocus = focusIndex ?? null;
                pinnedExponent = focusIndex == null ? null : value;
                lockActive = focusIndex != null;
            }
            focusTransition.stop(currentPose());
            if (focusIndex != null) focusTransition.set(focusIndex, value * (layoutOptions().exponentFactor ?? 1), focusWindow);
            camera.aim(value);
            if (reduceMotion.matches) { camera.snap(value); apply(); }
            else if (!frame) frame = requestAnimationFrame(animate);
        };
        // Item hops glide for a fixed time that grows with how far the scene
        // must slide (in pixels at the current zoom), so a hop between two
        // near-identical sizes still reads as a deliberate camera move.
        const hop = (value, focusIndex, focusWindow = 0.3, shift) => {
            // A manual selection must survive equal/near-equal size neighbors.
            // Only direct scale input resumes automatic nearest-size selection.
            if (shift !== undefined) frameShift = shift || { x: 0, y: 0 };
            pinnedFocus = focusIndex ?? null;
            value = clamp(value, camera.min, camera.max);
            pinnedExponent = focusIndex == null ? null : value;
            lockActive = focusIndex != null;
            if (reduceMotion.matches || focusIndex == null) {
                aim(value, focusIndex, focusWindow);
                if (focusIndex != null && layoutOptions().radial) { glidePan(focusIndex, value, 0); render(); }
                return;
            }
            const options = layoutOptions();
            if (options.radial) {
                const seconds = clamp(0.4 + 0.16 * Math.abs(value - camera.value), 0.4, 1.1);
                glidePan(focusIndex, value, seconds);
                camera.glide(value, seconds);
                if (!frame) frame = requestAnimationFrame(animate);
                return;
            }
            const entries = ScaleJourney.layout(ctx.items, camera.value * (options.exponentFactor ?? 1),
                options.order ?? order, { ...options, ...focusTransition.options() });
            const slide = Math.abs((entries[focusIndex]?.x ?? 500) - 500);
            const seconds = clamp(0.375 + 0.11 * Math.log2(1 + slide / 300), 0.375, 0.85);
            focusTransition.glide(focusIndex, value * (options.exponentFactor ?? 1), focusWindow, seconds, currentPose());
            camera.glide(value, seconds);
            if (!frame) frame = requestAnimationFrame(animate);
        };
        const move = amount => {
            if (camera.target + amount < camera.min || camera.target + amount > camera.max) bump();
            aim(camera.target + amount);
        };
        // The scale bar zooms about the middle of the view, not the selected item: the view lets
        // go of the item (as a pan would) and keeps what is on screen now. The item stays selected.
        const releaseLock = () => {
            if (!layoutOptions().radial || !lockActive) return;
            freezePan();
            anchor = { ...panAt(camera.value), exponent: camera.value, manual: true };
            lockActive = false;
        };
        const sliderInput = e => {
            e.stopImmediatePropagation();
            releaseLock();
            aim(Number(zoom.input.value));
        };
        const wheel = e => {
            e.preventDefault();
            const pixels = (Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY) * (e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? 400 : 1);
            // Trackpad pinches arrive as Ctrl + wheel with small deltas; scale them up. The owner
            // found the pinch direction backwards, so a pinch runs opposite to the scroll mapping.
            move((e.ctrlKey ? 1 : -1) * clamp(pixels * (e.ctrlKey ? 0.006 : 0.00045), -0.16, 0.16));
        };
        zoom.input.addEventListener('input', sliderInput, true);
        ctx.stageFrame.addEventListener('wheel', wheel, { passive: false });
        const input = createSpatialInput(ctx.stageFrame, {
            interaction,
            onStart: () => {
                freezePan();
                if (frame) cancelAnimationFrame(frame);
                frame = null; previousTime = null;
                focusTransition.stop(currentPose());
                camera.snap(camera.value);
            },
            onPan: (dx, dy) => {
                if (frame) cancelAnimationFrame(frame);
                frame = null; previousTime = null;
                if (!layoutOptions().radial) {
                    // Linear layouts keep drag-to-zoom.
                    pinnedFocus = null;
                    camera.snap(camera.value - dx * 0.0012);
                    apply();
                    return;
                }
                // Radial layouts pan: drag moves the view; the selection stays selected but
                // the view is no longer locked onto it.
                const box = ScaleRenderers.stageSize(ctx.stage);
                const viewWidth = box.width < 600 ? 560 : 1000;
                const scale = Math.min(box.width / viewWidth, box.height / 500) || 1;
                const f = layoutOptions().exponentFactor ?? 1;
                const unitsPerPixel = 10 ** (camera.value * f) / ScaleJourney.RADIAL_SIZE / scale;
                const current = panAt(camera.value);
                anchor = { x: current.x - dx * unitsPerPixel, y: current.y + dy * unitsPerPixel, exponent: camera.value, manual: true };
                // Panning away ends the lock on a selected item: no zoom limit, no recentering.
                lockActive = false;
                panGlide = null;
                apply();
            },
            onPinch: ratio => {
                if (frame) cancelAnimationFrame(frame);
                frame = null; previousTime = null;
                const f = layoutOptions().exponentFactor ?? 1;
                camera.snap(lockLimit(clamp(camera.value - Math.log10(ratio) / f, camera.min, camera.max)));
                apply();
            },
            onEnd: () => {}
        });
        const click = e => {
            if (input.isControlTarget(e.target)) { input.consumeDraggedClick(); return; }
            if (input.consumeDraggedClick()) { e.preventDefault(); e.stopPropagation(); return; }
            const picked = interaction.pick?.(e.clientX, e.clientY);
            if (picked) {
                e.preventDefault(); e.stopPropagation();
                AppFeedback.ripple(ctx.stageFrame, e.clientX, e.clientY);
                ctx.focus(ctx.items.indexOf(picked));
            }
        };
        ctx.stageFrame.addEventListener('click', click, true);
        ctx.stageFrame.tabIndex = 0;
        ctx.stageFrame.setAttribute('aria-label', 'Scale journey. Scroll or pinch to zoom, drag to pan, drag a 3D object to rotate, or use the left and right arrow keys to select items.');
        // Zoom buttons beside the camera slider, and the hook keyboard shortcuts use.
        // Positive amounts zoom out (toward larger scales).
        const zoomButtons = dom('div', 'experience-zoom-buttons');
        for (const [label, amount, path] of [['Zoom in (+)', -0.25, 'plus'], ['Zoom out (\u2212)', 0.25, 'minus']]) {
            const control = dom('button', 'experience-zoom-button');
            control.type = 'button';
            control.title = label;
            control.setAttribute('aria-label', label.replace(/ \(.*\)$/, ''));
            control.innerHTML = window.Icons.svg(path);
            control.addEventListener('click', () => move(amount));
            zoomButtons.append(control);
        }
        [zoomIn, zoomOut] = zoomButtons.children;
        zoom.element.append(zoomButtons);
        // Opens the view with the camera at a scale and nothing selected or locked. The
        // controller has already described the item there (not as a selection); the
        // explorer's own nearest-object choice resumes with the first zoom or pan.
        const overview = value => {
            frameShift = { x: 0, y: 0 };
            pinnedFocus = pinnedExponent = null;
            lockActive = false;
            anchor = panGlide = null;
            focusTransition.stop(currentPose());
            camera.snap(clamp(value, camera.min, camera.max));
            zoom.set(camera.value);
            render();
        };
        // The card coming, going or changing side moves the view's centre (viewShift).
        const stopWatchingCard = window.PanelDock?.onChange(() => {
            if (!disposed && !frame && shiftTarget().x !== viewShift.x) frame = requestAnimationFrame(animate);
        });
        return { update: () => { ctx.updateComparison(); }, frameTo: hop, radialPan: drawnPan, zoomBy: move, releaseLock, overview,
            viewShiftTarget: shiftTarget,
            target: () => camera.target,
            // The renderer reports which objects it actually drew on screen, and how far each
            // is (in decades) from the camera's ring size; apply() chooses among them.
            observe: list => { observed = list; },
            focusOptions: () => focusTransition.options(),
            dispose: () => {
                disposed = true;
                stopWatchingCard?.();
                cancelAnimationFrame(frame);
                input.dispose();
                zoom.input.removeEventListener('input', sliderInput, true);
                ctx.stageFrame.removeEventListener('wheel', wheel);
                ctx.stageFrame.removeEventListener('click', click, true);
                delete ctx.updateComparison;
            } };
    }
    R.spatial = ctx => {
        const order = { length: 1, area: 2, volume: 3 }[ctx.dimension];
        const zoom = ctx.zoomControl(order, 'Travel through scale');
        zoom.input.min = ScaleJourney.frameExponent(ctx.items, 0, order);
        zoom.input.max = ScaleJourney.frameExponent(ctx.items, ctx.items.length - 1, order);
        zoom.set(clamp(zoom.value, Number(zoom.input.min), Number(zoom.input.max)));
        zoom.input.setAttribute('aria-label', 'Scale camera');
        let areaMaps, modelStage, disposed = false, rulerHTML, attributedModel = null;
        let placement, placementWidth, placementReady;
        // Area items without an equal-area map can show a 3D model, calibrated in the registry so
        // its drawn cross-section (or, for a surface area, the object at true size) fits the area.
        const areaModel = item => order === 2 && !areaMaps?.entry(item) ? modelStage?.entry(item) : null;
        const fadeLabels = labelFader(ctx, () => render());
        const widthFactor = item => {
            const map = areaMaps?.entry(item);
            if (map) return map.width;
            if (order === 2 && !areaModel(item) && /cross-section|surface area|disk|boundary/i.test(item.name)) return 2 / Math.sqrt(Math.PI);
            const model = modelStage?.entry(item);
            if (!model) return 1;
            return (model.presentation?.layout_width_factor ?? 1) *
                (order === 3 && model.geometry === 'sphere' ? Math.cbrt(6 / Math.PI) : 1);
        };
        // A model flagged as a container (the observable universe) is centered around the rest.
        const container = item => Boolean(modelStage?.entry(item)?.presentation?.container);
        // Every spatial dimension uses the radial (Scale of the Universe) arrangement.
        const radial = true;
        const extentFactor = item => {
            const map = areaMaps?.entry(item);
            if (map) return map.height;
            if (order === 2 && !areaModel(item) && /cross-section|surface area|disk|boundary/i.test(item.name)) return 2 / Math.sqrt(Math.PI);
            return modelStage?.entry(item)?.presentation?.display_extent_factor ?? 1;
        };
        // An item's world position in the radial layout (units of its own length).
        const radialWorld = index => placement?.[index] &&
            { x: placement[index].u * placement[index].length, y: placement[index].v * placement[index].length };
        const navigationControl = navigation(ctx, order, zoom, render, () => ({ widthFactor, radial, radialWorld }), {
            pick: (x, y) => modelStage?.pick(x, y),
            hover: (item, pointer) => modelStage?.setHover(item, pointer),
            beginRotate: (item, timestamp) => modelStage?.beginRotate(item, timestamp),
            rotate: (item, dx, dy, timestamp) => modelStage?.rotate(item, dx, dy, timestamp),
            releaseRotate: (item, timestamp) => modelStage?.releaseRotate(item, timestamp)
        });
        ctx.host.classList.add('experience--spatial');
        ctx.live.hidden = true;
        // The scale bar, bottom right with a halo in the sky's colour: a fixed-length bracket with
        // the length it spans over it. The bracket is also the scroller: across it lies the whole
        // range, a small accent mark shows where the camera is, and dragging or clicking along it
        // moves the camera there (the zoom range input, restyled to fill the bracket). A click on
        // the length lets the visitor type one (2 km, 5e-9 m, 300 ly), and the camera goes there.
        const ruler = dom('div', 'experience-corner-ruler experience-scalebar');
        ruler.dataset.order = order;
        const rulerLabel = dom('span', 'experience-corner-ruler__label');
        rulerLabel.tabIndex = 0;
        rulerLabel.setAttribute('role', 'button');
        rulerLabel.title = order === 3 ? 'Cube side: click to type a volume'
            : order === 2 ? 'Square side: click to type an area' : 'Click to type a length';
        const rulerBar = dom('span', 'experience-scalebar__bar');
        rulerBar.title = 'Drag to zoom';
        rulerBar.append(zoom.input);
        ruler.append(rulerLabel, rulerBar);
        let rulerBase = 0, rulerEdit = null;
        // A typed size: a number (1.5, 2e-9, 3×10^8) and an optional unit (a symbol or name from
        // this dimension, or an SI prefix on one); no unit means the unit in use.
        const parseSize = text => {
            const clean = text.trim().replace(/^[√∛]\s*\(?|\)$/g, '').replace(/[−–]/g, '-').replace(/,/g, '')
                .replace(/\s*[x×*]\s*10\s*\^?\s*/i, 'e');
            const match = clean.match(/^([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)\s*(.*)$/i);
            const value = match && Number(match[1]);
            if (!(value > 0)) return null;
            const units = ctx.app.getAvailableUnits?.() || [];
            const norm = t => t.replace(/²/g, '^2').replace(/³/g, '^3').replace(/μ/g, 'µ').replace(/\s+/g, '');
            const wanted = norm(match[2]);
            const find = w => units.find(u => norm(u.symbol || '') === w)
                || units.find(u => norm(u.symbol || '').toLowerCase() === w.toLowerCase())
                || units.find(u => [u.name, u.name?.replace(/s$/, '')].some(n => n && norm(n).toLowerCase() === w.toLowerCase()));
            let unit = wanted ? find(wanted) : ctx.app.getCurrentUnitDefinition?.();
            let scale = 1;
            if (!unit && wanted) {
                const prefixes = { p: -12, n: -9, u: -6, 'µ': -6, m: -3, c: -2, d: -1, k: 3, M: 6, G: 9, T: 12 };
                const base = find(wanted.slice(1));
                if (base && prefixes[wanted[0]] != null) {
                    const power = Number((norm(base.symbol || '').match(/\^([23])/) || [])[1] || 1);
                    unit = base; scale = 10 ** (prefixes[wanted[0]] * power);
                }
            }
            if (!unit) return null;
            const factor = Number(unit.conversion_factor ?? 1);
            return factor > 0 ? value * scale / factor : null;
        };
        let rulerOutside = null;
        const endRulerEdit = () => {
            if (rulerOutside) document.removeEventListener('pointerdown', rulerOutside, true);
            rulerOutside = null;
            if (!rulerEdit) return;
            rulerEdit.remove();
            rulerEdit = null;
            rulerLabel.hidden = false;
        };
        const startRulerEdit = () => {
            if (rulerEdit) return;
            const field = dom('input', 'experience-scalebar__input');
            field.type = 'text';
            field.value = rulerLabel.dataset.plain || rulerLabel.textContent.trim();
            field.setAttribute('aria-label', 'Type a size, then Enter');
            field.spellcheck = false;
            rulerLabel.hidden = true;
            ruler.insertBefore(field, rulerBar);
            rulerEdit = field;
            field.focus();
            field.select();
            field.addEventListener('keydown', event => {
                event.stopPropagation();
                // Escape cancels and lets go of the bar entirely (no focus left on the label).
                if (event.key === 'Escape') { field.blur(); endRulerEdit(); return; }
                if (event.key !== 'Enter') return;
                const target = parseSize(field.value);
                if (!target || !(rulerBase > 0)) {
                    field.classList.remove('is-invalid'); void field.offsetWidth; field.classList.add('is-invalid');
                    return;
                }
                // The bar keeps its length, so the camera moves by the ratio of the lengths, about
                // the middle of the view like the bar's own scroller.
                navigationControl.releaseLock();
                navigationControl.zoomBy(Math.log10(target / rulerBase) / order);
                endRulerEdit();
            });
            field.addEventListener('blur', () => setTimeout(endRulerEdit, 0));
            // A click anywhere else cancels, even on the stage, which keeps focus from moving.
            rulerOutside = event => {
                if (event.target === field) return;
                field.blur();
                endRulerEdit();
            };
            document.addEventListener('pointerdown', rulerOutside, true);
        };
        rulerLabel.addEventListener('click', startRulerEdit);
        rulerLabel.addEventListener('keydown', event => {
            if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); startRulerEdit(); }
        });
        // No zoom buttons: the wheel, pinch, keys and the bar zoom.
        zoom.output.hidden = true;
        zoom.element.remove();
        ctx.stageFrame.append(ruler);
        ctx.caption.textContent = order === 1
            ? 'All objects share one camera that only zooms. Each sits at a distance from the center proportional to its own size, so objects at the current scale ring the center and smaller ones gather toward it; the arrangement is for reading, not physical distance. The ruler uses the listed length; photo framing is approximate. Distances, radii and object diameters retain their dataset definitions. Models are hidden when too small to read or still loading, rather than replaced with photos.'
            : order === 2
            ? 'Equal Earth maps preserve relative area: each full colored footprint, not its rectangular frame, equals the listed area. Planet maps unfold the whole globe under the listed spherical convention. Geographic outlines retain their source shapes, uniformly calibrated to the catalog area. Other disks/squares show equivalent area; their photos only identify the subject. Source and boundary conventions appear in each map note.'
            : 'Spherical models use diameter = (6V/pi)^(1/3). Explicitly volume-calibrated closed meshes enclose the listed representative volume; see each model note. Other models and photos use an equivalent-volume span V^(1/3), not a measured outline or mesh volume. Container capacity is not the volume of its material. Spacing is editorial.';
        // The free space the current selection was framed in (freeFrame), reused when a model's
        // own framing arrives later.
        let lastFree = null;
        ctx.modelEntry = item => order === 2 ? areaMaps?.entry(item) || areaModel(item) : modelStage?.entry(item);
        const attachModels = () => {
            if (disposed || modelStage || !root.ScaleModels) return;
            modelStage = new ScaleModels.ModelStage(ctx, render, () => {
                const factor = modelStage?.entry(ctx.item)?.presentation?.focus_scale_factor;
                const exponent = ScaleJourney.frameExponent(ctx.items, ctx.index, order) - frameZoom(ctx, lastFree);
                // Compare with where the camera is headed: a linked item is often still gliding
                // to its first frame when the registry arrives.
                if (factor && Math.abs(navigationControl.target() - exponent) < 0.05)
                    navigationControl.frameTo(exponent + Math.log10(factor), ctx.index, 1);
            });
            ctx.updateDetail();
            render();
        };
        window.addEventListener('scale-models-ready', attachModels);
        attachModels();
        if (order === 2) areaMaps = new ScaleAreaMaps.Catalog(() => {
            if (!disposed) {
                ctx.updateDetail();
                const exponent = ScaleJourney.frameExponent(ctx.items, ctx.index, order) - frameZoom(ctx, lastFree);
                const factor = areaMaps.entry(ctx.item)?.presentation.focus_scale_factor || 1;
                if (Math.abs(navigationControl.target() - exponent) < 0.05)
                    navigationControl.frameTo(exponent + Math.log10(factor), ctx.index, 1);
                render();
            }
        });
        // Load models about a decade before they are big enough to draw, nearest the
        // current scale first, a couple at a time, so zooming reveals finished meshes
        // instead of empty slots that fill in. Larger, still-offscreen items load too:
        // zooming out brings them in from the edges.
        function prefetchModels(entries, view) {
            if (!modelStage?.registryReady || modelStage.unavailable) return;
            const wanted = [];
            for (const { item, size } of entries) {
                const entry = order === 2 ? areaModel(item) : modelStage.entry(item);
                if (!entry || modelStage.usedItems.has(item)) continue;
                const drawn = size * (entry.presentation?.display_extent_factor ?? 1) * view.scale;
                if (drawn < MIN_MODEL_PX / 8 || drawn > 12 * view.width * view.scale) continue;
                wanted.push({ item, distance: Math.abs(Math.log10(drawn / (ScaleJourney.RADIAL_SIZE * view.scale))) });
            }
            wanted.sort((a, b) => a.distance - b.distance);
            // Speculation must fit alongside visible models. Remember measured
            // costs after eviction so an oversized neighbor cannot churn forever.
            let slots = modelStage.cacheLimits.maxEntries - modelStage.usedItems.size;
            let bytes = modelStage.cacheLimits.maxBytes;
            for (const item of modelStage.usedItems) bytes -= modelStage.estimatedCost(item);
            for (const { item } of wanted) {
                if (modelStage.pending >= 3 || slots <= 0) break;
                const cost = modelStage.estimatedCost(item);
                if (cost > bytes) continue;
                slots--; bytes -= cost;
                modelStage.prefetch(item);
            }
        }
        ctx.stage._onResize = () => render();
        // Depth lab (?depth) settings and parallax redraw the view.
        const depthLabChange = () => render();
        window.addEventListener('depth-lab-change', depthLabChange);
        function render() {
            if (disposed) return;
            const radialPan = radial ? navigationControl.radialPan(zoom.value) : null;
            const radialUnit = ScaleJourney.RADIAL_SIZE / 10 ** zoom.value;
            // The radial layout's center in viewBox units: it moves with a pan.
            const radialOrigin = radialPan && { x: 500 - radialPan.x * radialUnit, y: ScaleJourney.RADIAL_CENTER_Y + radialPan.y * radialUnit };
            ctx.stage.replaceChildren(); modelStage?.begin(zoom.value, radial ? 500 - ScaleJourney.RADIAL_CENTER_Y : undefined, radialOrigin);
            if (modelStage?.registryReady) modelStage.focus(ctx.item);
            const view = viewport(ctx);
            const sky = ramp(zoom.value, [
                [-4, [255, 255, 255]],
                [1.2, [250, 253, 255]],
                [2.2, [171, 220, 248]],
                [6.6, [74, 154, 218]],
                [7.25, [31, 79, 134]],
                [8.5, [8, 23, 47]],
                [10.5, [2, 6, 16]]
            ]);
            const fg = ramp(zoom.value, [
                [-4, [22, 29, 36]],
                [5.9, [22, 29, 36]],
                [6.35, [255, 220, 24]],
                [7.15, [255, 239, 116]],
                [7.75, [248, 250, 255]]
            ]);
            const edgeSky = zoom.value <= -3 ? sky : sky.map(value => Math.max(0, value - 8));
            ctx.stageFrame.style.background = `radial-gradient(ellipse at 35% 35%,rgb(${sky.join(',')}),rgb(${edgeSky.join(',')}))`;
            ctx.stage.style.color = `rgb(${fg.join(',')})`;
            ctx.stageFrame.style.setProperty('--journey-ink', ctx.stage.style.color);
            ctx.stageFrame.style.setProperty('--journey-label-halo', `rgb(${sky.join(',')})`);
            // Keep nearby offscreen objects mounted so the SVG viewport, rather than
            // JavaScript culling, controls the exact moment they cross an edge.
            const ready = order === 2 ? `${areaMaps?.entries.size}|${Boolean(modelStage?.registryReady)}` : modelStage?.registryReady;
            if (radial && (!placement || placementWidth !== view.placementKey || placementReady !== ready)) {
                placement = ScaleJourney.radialPlacement(ctx.items, order, { ...view, widthFactor, extentFactor, container });
                placementWidth = view.placementKey;
                placementReady = ready;
            }
            const entries = radial
                ? ScaleJourney.radialLayout(ctx.items, zoom.value, order,
                    { ...view, placement, overscan: 40, pan: radialPan })
                : ScaleJourney.layout(ctx.items, zoom.value, order, {
                    ...view,
                    widthFactor,
                    ...navigationControl.focusOptions(),
                    left: view.bounds.left, width: view.bounds.width,
                    overscan: view.width * 0.75
                });
            const labels = [], onScreen = [];
            const ringPx = ScaleJourney.RADIAL_SIZE * 0.85 * view.scale;
            entries.filter(entry => entry.visible).forEach(({item, index, x, y, size, center, container: holds}) => {
                const entry = ctx.modelEntry(item);
                // A sphere's diameter differs from the cube root of its volume.
                const visualSize = order === 3 && entry?.geometry === 'sphere' ? size * Math.cbrt(6 / Math.PI) : size;
                const modelExtent = entry?.presentation?.display_extent_factor ?? 1;
                const model3d = order === 2 ? areaModel(item) : entry;
                const extent = areaMaps?.entry(item) ? size * Math.max(entry.width, entry.height)
                    : order === 2 && !model3d && /cross-section|surface area|disk|boundary/i.test(item.name)
                    ? size * 2/Math.sqrt(Math.PI) : visualSize * modelExtent;
                // Sub-pixel objects would still fetch their GLB or photo; they load when they grow.
                if (extent * view.scale < MIN_DRAWN_PX) return;
                // Do not flash a photo while the model registry/mesh loads, or
                // substitute one when a distant model crosses its draw threshold.
                const useModel = Boolean(model3d) && !modelStage?.unavailable;
                if (!areaMaps?.entry(item) && !modelStage?.registryReady && !modelStage?.unavailable) return;
                if (radial && useModel && extent * view.scale < MIN_MODEL_PX) return;
                if (holds && (containerFade(view, extent) === 0 || containerCoversStage(view, x, center, extent))) return;
                // An object a dozen times larger than the stage only frames the view: the camera is
                // deep inside its outline (objects near a container's size can sit at the center).
                if (!holds && extent > 12 * Math.max(view.bounds.width, view.bounds.height)) return;
                if (inBounds(view, x, center) && extent * view.scale >= IN_VIEW_PX)
                    onScreen.push({ index, distance: Math.abs(Math.log10(extent * view.scale / ringPx)) });
                const g = ctx.object(ctx.stage, item, x, y, extent, extent, { image: false });
                if (useModel) {
                    g.dataset.modelIndex = ctx.items.indexOf(item);
                    g.style.pointerEvents = 'none';
                }
                if (useModel) {
                    g.dataset.modelState = modelStage.draw(item, x, y, visualSize) ? 'ready' : 'loading';
                    if (holds) modelStage.setFade(item, containerFade(view, extent));
                } else if (!areaMaps?.draw(g, item, x, y, size)) {
                    const src = ctx.image(item);
                    if (order === 2) {
                        const circular = /cross-section|surface area|disk|boundary/i.test(item.name);
                        if (circular) g.append(svg('circle', { cx:x, cy:y-size/Math.sqrt(Math.PI), r:size/Math.sqrt(Math.PI), class:'shape' }));
                        else g.append(svg('rect', { x:x-size/2,y:y-size,width:size,height:size,class:'shape',rx:2 }));
                    } else if (!src) {
                        g.append(svg('circle', { cx:x,cy:y-size/2,r:size/2,class:'shape' }));
                    }
                    if (src) g.append(svg('image', { href:src, x:x-size/2,y:y-size,width:size,height:size,
                        preserveAspectRatio:'xMidYMax meet' }));
                }
                // Radial view: a name is a fixed fraction of its object's drawn size at every
                // zoom, so it shrinks away with the object instead of fading. A long name never
                // grows wider than the stage.
                const drawnPx = extent * view.scale;
                const name = entry?.display_label || item.name;
                const fontSize = radial ? Math.min(ScaleJourney.LABEL_EM * extent, 0.9 * view.width / (0.56 * name.length))
                    : 19 * extent / ScaleJourney.BASE_SIZE;
                const labelOpacity = radial ? 1 : clamp((fontSize * view.scale - 7) / 5, 0, 1);
                const selected = item === ctx.item && ctx.explicitSelection;
                if (labelOpacity > 0) {
                    const labelY = radial ? y + fontSize * 1.25 : y + fontSize * 1.8;
                    labels.push({ key: item.name, name, x, y: labelY, fontSize, opacity: labelOpacity, selected, width: 0.56 * fontSize * name.length,
                        rank: (selected ? 1e9 : 0) + drawnPx });
                }
            });
            navigationControl.observe(onScreen);
            prefetchModels(entries, view);
            // The selected item's name wins, then larger objects' names.
            fadeLabels(labels);
            // Drop shadows and the other depth treatments apply only to the radial layout.
            ctx.stageFrame.classList.toggle('depth-radial', Boolean(radial && globalThis.DepthLab?.active));
            if (globalThis.DepthLab?.active) {
                // Ring radius: the median distance-to-size ratio of what is drawn, at the camera's size.
                let info = null;
                const ratios = radial ? entries.filter(e => e.visible && e.size > 0)
                    .map(e => Math.hypot(e.x - radialOrigin.x, e.center - radialOrigin.y) / e.size).sort((a, b) => a - b) : [];
                if (ratios.length) {
                    const box = stageSize(ctx.stage);
                    info = { x: (radialOrigin.x - 500) * view.scale + box.width / 2,
                        y: (radialOrigin.y - ScaleJourney.RADIAL_CENTER_Y) * view.scale + box.height / 2,
                        ring: ratios[ratios.length >> 1] * ScaleJourney.RADIAL_SIZE * view.scale, sky };
                }
                DepthLab.overlay(ctx.stage, info);
            }
            modelStage?.finish(zoom.value);
            // A fixed-length bar; its label gives the length it spans to three significant figures.
            const rulerWidth = 160;
            const rulerValue = power(zoom.value) * rulerWidth / ((radial ? ScaleJourney.RADIAL_SIZE : ScaleJourney.BASE_SIZE) * view.scale);
            rulerBar.style.width = `${rulerWidth}px`;
            const unitMath = window.UnitMath;
            if (unitMath) {
                // Drawn as LaTeX like every other value; a cube or square side as a root of it.
                const unitSymbol = ctx.app.getCurrentUnitDefinition()?.symbol || 'm';
                let shown = ctx.app.formatValueForCurrentUnit(rulerValue ** order, 2, true);
                // Words notation rounds to two decimals (192.24M); the bar shows three figures.
                if (ctx.app.notationMode === 'human') {
                    shown = String(shown).replace(/^(-?)(\d+(?:\.\d+)?)(?=[A-Za-z]|$)/, (_, sign, n) => `${sign}${Number(Number(n).toPrecision(3))}`);
                }
                let tex;
                if (ctx.app.notationMode === 'si' && !ctx.app.isLinearScale?.() && String(shown).includes(' ')) {
                    const space = String(shown).indexOf(' ');
                    tex = unitMath.quantityLatex(shown.slice(0, space), shown.slice(space + 1));
                } else tex = unitMath.quantityLatex(shown, unitSymbol);
                if (order > 1) tex = `${order === 3 ? '\\sqrt[3]' : '\\sqrt'}{${tex}}`;
                rulerBase = rulerValue ** order;
                if (rulerLabel.dataset.tex !== tex) {
                    const plain = ctx.app.formatTooltipValueHTML(shown, unitSymbol);
                    const holder = document.createElement('span');
                    holder.innerHTML = plain;
                    rulerLabel.dataset.plain = holder.textContent.trim();
                    unitMath.show(rulerLabel, tex, plain);
                }
            } else {
            const formattedRuler = ctx.app.formatTooltipValueHTML(
                ctx.app.formatValueForCurrentUnit(rulerValue ** order, 2, true),
                ctx.app.getCurrentUnitDefinition()?.symbol || 'm');
            rulerBase = rulerValue ** order;
            const shownRuler = order === 1 ? formattedRuler
                : `${order === 3 ? '&#8731;' : '&radic;'}(${formattedRuler})`;
            // The number sits in a fixed right-aligned slot (CSS) and the label is monospaced, so it
            // holds still while the digits change.
            const parts = shownRuler.match(/^((?:&[#\w]+;|[^\d<-])*?)(-?[\d.,]+)([\s\S]*)$/);
            const nextRulerHTML = parts
                ? `<span class="experience-scalebar__num">${parts[1]}${parts[2]}</span><span class="experience-scalebar__rest">${parts[3]}</span>`
                : shownRuler;
            if (nextRulerHTML !== rulerHTML) {
                rulerLabel.innerHTML = rulerHTML = nextRulerHTML;
                rulerLabel.dataset.plain = rulerLabel.textContent.trim();
            }
            }
            navigationControl.update();
            const current = ctx.modelEntry(ctx.item);
            if (current === attributedModel) return;
            attributedModel = current;
            ctx.attribution.replaceChildren();
            if (current?.procedural) {
                ctx.attribution.append(document.createTextNode('Procedural 3D illustration'));
                if (current.basis_url) {
                    const basis = dom('a', '', current.basis_label || 'Orbital basis: MIT OpenCourseWare');
                    basis.href = current.basis_url;
                    basis.target = '_blank';
                    basis.rel = 'noopener noreferrer';
                    ctx.attribution.append(basis);
                }
            } else if (current) {
                const source = dom('a', '', `${order === 2 && !String(current.src).endsWith('.glb') ? 'Map' : '3D model'}: ${current.author}`);
                source.href = current.source;
                source.target = '_blank';
                source.rel = 'noopener noreferrer';
                const license = dom('a', '', current.license);
                license.href = current.license_url;
                license.target = '_blank';
                license.rel = 'noopener noreferrer';
                ctx.attribution.append(source, license);
                if (current.sketchfab_uid) ctx.attribution.append(dom('span', '', 'adapted for web'));
            }
        }
        return { render, zoomBy: amount => navigationControl.zoomBy(amount), frameOffset: () => frameZoom(ctx), get modelStage() { return modelStage; }, get areaMaps() { return areaMaps; },
            // The item sits on the ring (shown at RADIAL_SIZE) among its neighbors.
            overview: index => navigationControl.overview(ScaleJourney.frameExponent(ctx.items, index, order)),
            focus: frame => {
            if (frame) {
                const presentation = ctx.modelEntry(ctx.item)?.presentation || {};
                lastFree = freeFrame(ctx);
                const exponent = ScaleJourney.frameExponent(ctx.items,ctx.index,order,{widthFactor}) - frameZoom(ctx, lastFree) +
                    Math.log10(presentation.focus_scale_factor || 1);
                // Relative to the view's centre, which a docked card already moves.
                const centre = navigationControl.viewShiftTarget();
                navigationControl.frameTo(exponent, ctx.index, presentation.focus_scale_factor ? 1 : 0.3, { x: lastFree.x - centre.x, y: lastFree.y - centre.y });
            }
        },
            dispose: () => { disposed=true; window.removeEventListener('depth-lab-change', depthLabChange); globalThis.DepthLab?.overlay?.(ctx.stage, null); ctx.stageFrame.classList.remove('depth-radial'); delete ctx.modelEntry; ctx.host.classList.remove('experience--spatial'); modelStage?.dispose(); window.removeEventListener('scale-models-ready',attachModels); navigationControl.dispose(); } };
    };
    function board(parent, x, y, width, seed) {
        const cell=width/20;
        parent.append(svg('rect',{x,y,width,height:width,fill:'#dcb779',stroke:'#735329'}));
        for(let i=1;i<=19;i++) { parent.append(line(x+cell,y+i*cell,x+width-cell,y+i*cell));parent.append(line(x+i*cell,y+cell,x+i*cell,y+width-cell)); }
        for(let r=2;r<19;r+=2) for(let c=2;c<19;c+=2) {
            seed=(1664525*seed+1013904223)>>>0;
            if(seed%3)parent.append(svg('circle',{cx:x+c*cell,cy:y+r*cell,r:cell*.43,fill:seed%2?'#202020':'#fafafa'}));
        }
    }
    R.counts = ctx => {
        const zoom=ctx.zoomControl(1,'Count window');
        let examples=0,disposed=false,placement,placementWidth;
        const fadeLabels=labelFader(ctx,()=>render());
        // Counts use the same radial arrangement as the spatial explorers: each total is a
        // square of tiles whose side grows with the square root of the count.
        const radialWorld = index => placement?.[index] &&
            { x: placement[index].u * placement[index].length, y: placement[index].v * placement[index].length };
        const nav=navigation(ctx,1,zoom,render,()=>({order:2,exponentFactor:.5,radial:true,radialWorld}));
        const variants=button(ctx.settings,'Different Go examples',()=>{examples++;render();});
        // Same full-height stage and overlay camera slider as the spatial explorers.
        ctx.host.classList.add('experience--spatial');
        zoom.element.classList.add('experience-camera-slider');
        zoom.output.hidden=true;
        ctx.stageFrame.append(zoom.element);
        ctx.stage._onResize=()=>render();
        function render(){
            if(disposed)return;
            ctx.stage.replaceChildren();
            const view=viewport(ctx);
            const each=power(Math.max(0,Math.ceil(zoom.value-3.5)));
            if(!placement||placementWidth!==view.placementKey){
                placement=ScaleJourney.radialPlacement(ctx.items,2,{...view});
                placementWidth=view.placementKey;
            }
            const rows=ScaleJourney.radialLayout(ctx.items,zoom.value/2,2,{...view,placement,overscan:40,pan:nav.radialPan(zoom.value)});
            const defs=svg('defs'); ctx.stage.append(defs);
            let totalShown=0, imagesShown=false, clipped=false;
            const onScreen=[], labels=[], ringPx=ScaleJourney.RADIAL_SIZE*0.85*view.scale;
            variants.hidden=!/Legal Go positions/i.test(ctx.item.name);
            for(const {item,index,x,y,size,center} of rows.filter(p=>p.visible&&p.size*view.scale>=1&&p.size<=5000)){
                if(inBounds(view,x,center)&&size*view.scale>=IN_VIEW_PX)
                    onScreen.push({index,distance:Math.abs(Math.log10(size*view.scale/ringPx))});
                const g=ctx.object(ctx.stage,item,x,y,size,size,{image:false});
                const go=/Legal Go positions/i.test(item.name);
                if(go) {
                    const w=Math.min(800,size)/2;
                    for(let i=0;i<4;i++)board(g,x-w+(i%2)*w,y-2*w+Math.floor(i/2)*w,w-4,examples*7+i+1);
                }else{
                    const represented=item.value/each, visible=Math.min(12000,Math.floor(represented));
                    totalShown+=visible;
                    clipped ||= represented > 12000;
                    const columns=Math.max(1,Math.ceil(Math.sqrt(visible)));
                    const extent=Math.min(800,size), cell=extent/columns;
                    const src=ctx.image(item);
                    const id=`count-tile-${index}`;
                    const pattern=svg('pattern',{id,patternUnits:'userSpaceOnUse',x:x-extent/2,y:y-extent,width:cell,height:cell});
                    if(src) {
                        pattern.append(svg('image',{href:src,x:cell*.07,y:cell*.07,width:cell*.86,height:cell*.86,preserveAspectRatio:'xMidYMid meet'}));
                        imagesShown=true;
                    } else pattern.append(svg('circle',{cx:cell/2,cy:cell/2,r:cell*.34,fill:'var(--accent-color)'}));
                    defs.append(pattern);
                    // A tiled image pattern draws thousands of replicas without thousands of DOM nodes.
                    const fullRows=Math.floor(visible/columns), remainder=visible%columns;
                    if(fullRows)g.append(svg('rect',{x:x-extent/2,y:y-extent,width:extent,height:fullRows*cell,fill:`url(#${id})`,'data-replicas':fullRows*columns}));
                    if(remainder)g.append(svg('rect',{x:x-extent/2,y:y-extent+fullRows*cell,width:remainder*cell,height:cell,fill:`url(#${id})`,'data-replicas':remainder}));
                    if(represented<1)g.append(svg('circle',{cx:x,cy:y-size/2,r:size/2,fill:'var(--accent-color)'}));
                }
                const drawnPx=size*view.scale, fontSize=Math.min(ScaleJourney.LABEL_EM*size,.9*view.width/(.56*item.name.length)), opacity=1;
                if(opacity>0){
                    const selected=item===ctx.item&&ctx.explicitSelection;
                    labels.push({key:item.name,name:item.name,x,y:y+fontSize*1.25,fontSize,opacity,selected,width:.56*fontSize*item.name.length,rank:(selected?1e9:0)+drawnPx});
                }
            }
            fadeLabels(labels);
            nav.observe(onScreen);
            ctx.stage.append(svg('text',{x:view.left+14,y:470,class:'counts-multiplier',style:`font-size:${13/view.scale}px`},`1 ${imagesShown?'tile':'dot'} = ${number(each)} counted units`));
            ctx.live.textContent=`${/Legal Go positions/i.test(ctx.item.name)?'Four legal examples, not an enumeration':`${totalShown.toLocaleString()} replicas drawn${clipped?'; larger totals truncated at 12,000':''}`}`;
            ctx.caption.textContent='Each total is a square of image tiles whose side grows with the square root of the count, arranged so totals near the current scale ring the center and smaller ones gather toward it. The tiles identify what is counted, using illustrative photographs rather than measured outlines. A tile represents one object only when its multiplier is 1; otherwise it represents the explicit cluster size shown. All items share that multiplier. Totals below one cluster shrink in dot area; large totals are truncated at 12,000 tiles. Count alternatives (such as Go positions) are not physically coexisting objects. The four Go boards are valid illustrative positions, not a uniform random sample.';
            nav.update();
        }
        return {render,zoomBy:amount=>nav.zoomBy(amount*2),overview:index=>nav.overview(2*ScaleJourney.frameExponent(ctx.items,index,2)),focus:frame=>{if(frame){const free=freeFrame(ctx),centre=nav.viewShiftTarget();nav.frameTo(2*(ScaleJourney.frameExponent(ctx.items,ctx.index,2)-frameZoom(ctx,free)),ctx.index,undefined,{x:free.x-centre.x,y:free.y-centre.y});}},dispose:()=>{disposed=true;ctx.host.classList.remove('experience--spatial');nav.dispose();}};
    };
})(globalThis);
