// Evidence for an item's description: numbered citations in the prose that open their source
// right under their sentence, and a bar under the prose that opens the derivation (Σ), the
// sources, the assumptions and the 3D model (its note, sources, steps, source notes and the code
// that generated it). One bar fold is open at a time; citations open freely. Each kind has its own
// colour (data-kind), shared by its button and its shaded box. Opening scrolls the panel so the
// new content shows.
//
// Data (from the description file's front matter, which merges into item.facts):
//   facts.citations = [{ id, tier, publisher, year, title, url, locator, quote, figure }]
//     tier: standard | review | primary | report | reference | encyclopedia | news
//     quote: words exactly as the source prints them (shown in quotation marks)
//     figure: the figure taken from the source, in our words (shown plain)
//   facts.derivation = ['LaTeX line', ...]   display math for the Σ fold; a line may mark an
//     input with its citation number, e.g. 0.096^{[1]}. Or worked steps:
//     [{ say: 'Plain sentence, may hold $x$.', tex: 'display LaTeX', cite: [1, 2] }, ...]
// The prose cites with [^n]. Items without citations fall back to item.source and the stored
// source trace (facts.source_trace), so every item gets the same bar.
(function (root) {
    'use strict';
    const TIERS = {
        standard: 'Standard', review: 'Review', primary: 'Primary data', report: 'Report',
        reference: 'Reference', encyclopedia: 'Encyclopedia', news: 'News'
    };
    const el = (tag, className, text) => {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text != null) node.textContent = text;
        return node;
    };
    const icon = name => root.Icons?.svg?.(name) || '';
    const isUrl = href => /^https?:\/\//.test(href || '');

    function fold(key, kind, ...children) {
        const outer = el('div', 'evidence-fold');
        outer.dataset.evidenceFold = key;
        outer.dataset.kind = kind;
        outer.dataset.open = 'false';
        const inner = el('div');
        const box = el('div', 'evidence-box');
        box.append(...children);
        inner.append(box);
        outer.append(inner);
        root.UnitMath?.markProse(box);
        return outer;
    }

    // The item's citations, then the sources behind its figure (facts.interactive_sources),
    // numbered on after them unless one is already cited. A figure source keeps its object as
    // `origin`, so the figure can find its number.
    const merged = new WeakMap();
    function citationsOf(item) {
        const facts = item?.facts;
        if (!facts) return [];
        if (merged.has(facts)) return merged.get(facts);
        const list = (Array.isArray(facts.citations) ? facts.citations : []).filter(c => c && c.id != null);
        let next = list.reduce((max, c) => Math.max(max, Number(c.id) || 0), 0);
        const out = [...list];
        for (const c of Array.isArray(facts.interactive_sources) ? facts.interactive_sources : []) {
            if (!c || !isUrl(c.url)) continue;
            const same = out.find(x => x.url === c.url && (x.locator || '') === (c.locator || ''));
            if (same) { if (!same.origin) merged.set(c, same); continue; }
            out.push({ ...c, id: next += 1, origin: c });
        }
        merged.set(facts, out);
        return out;
    }
    // The number a figure source was given.
    function citationIdFor(item, source) {
        const list = citationsOf(item);
        return (list.find(c => c.origin === source) || merged.get(source) ||
            list.find(c => c.url === source.url && (c.locator || '') === (source.locator || '')))?.id;
    }

    // One source: tier, who and where (linked), its title, then the quoted line or the figure.
    function sourceRows(source, number) {
        const rows = [];
        const head = el('div', 'evidence-source');
        if (number != null) head.append(el('span', 'evidence-number', `${number}.`));
        if (TIERS[source.tier]) head.append(el('span', 'evidence-tier', TIERS[source.tier]));
        const who = [source.publisher, source.year].filter(Boolean).join(' ') || source.label ||
            (isUrl(source.url) ? new URL(source.url).hostname.replace(/^www\./, '') : 'Source');
        if (isUrl(source.url)) {
            const link = el('a', 'evidence-link', who);
            Object.assign(link, { href: source.url, target: '_blank', rel: 'noopener noreferrer' });
            link.insertAdjacentHTML('beforeend', icon('external-link'));
            head.append(link);
        } else head.append(el('span', 'evidence-link', who));
        if (source.locator) head.append(el('span', 'evidence-where', source.locator));
        rows.push(head);
        if (source.title) rows.push(el('div', 'evidence-title', source.title));
        if (source.quote) rows.push(el('q', 'evidence-quote', source.quote));
        else if (source.figure) {
            // Numbers written as [[value unit]] follow the number format in Options, typeset.
            const figure = el('div', 'evidence-figure', source.figure);
            root.app?.formatProseQuantities?.(figure);
            rows.push(figure);
        }
        return rows;
    }

    // The sources to list: the item's citations, or its one stored source and trace.
    function sourcesOf(item, app) {
        const cited = citationsOf(item);
        if (cited.length) return cited;
        if (!isUrl(item?.source)) return [];
        const trace = item.facts?.source_trace || {};
        const figure = trace.source_value_text
            ? app?.formatTraceSourceValue?.(trace.source_value_text, trace.source_unit) || trace.source_value_text : '';
        return [{ url: item.source, locator: app?.sanitizeTraceText?.(trace.source_locator) || trace.source_locator, figure }];
    }

    // Inside the boxes (derivation, assumptions, model) a citation is a superscript link that
    // opens the Sources box and points at that source.
    function sourceRef(source) {
        const link = el('a', 'evidence-cite', String(source.id));
        link.href = `#source-${source.id}`;
        link.dataset.sourceRef = String(source.id);
        link.title = [source.publisher, source.year].filter(Boolean).join(' ') || 'Source';
        return link;
    }
    function linkFoldCites(rootEl, item) {
        linkCitations(rootEl, item, { nested: true });
    }

    // Superscripts side by side read as a list: 1,6 rather than 16.
    function separateCites(rootEl) {
        for (const cite of rootEl.querySelectorAll('.evidence-cite')) {
            let next = cite.nextSibling;
            while (next && next.nodeType === 3 && !next.nodeValue.trim()) next = next.nextSibling;
            if (next?.nodeType !== 1 || !next.classList.contains('evidence-cite')) continue;
            while (cite.nextSibling !== next) cite.nextSibling.remove();
            cite.after(el('span', 'evidence-cite-sep', ','));
        }
    }

    // Replace [^n] in the rendered prose with numbered links; each opens a fold under its paragraph.
    function linkCitations(prose, item, { nested = false } = {}) {
        const cited = new Map(citationsOf(item).map(c => [String(c.id), c]));
        const walker = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT);
        const hits = [], lastFold = new Map();
        for (let node = walker.nextNode(); node; node = walker.nextNode())
            if (/\[\^\d+\]/.test(node.nodeValue) && !node.parentElement?.closest('mjx-container')) hits.push(node);
        for (const node of hits) {
            const parts = node.nodeValue.split(/(\[\^\d+\])/);
            const frag = document.createDocumentFragment();
            for (const part of parts) {
                const id = part.match(/^\[\^(\d+)\]$/)?.[1];
                if (!id) { if (part) frag.append(part); continue; }
                const source = cited.get(id);
                if (!source) continue;
                const block = node.parentElement?.closest('p, li, blockquote') || prose.lastElementChild;
                const key = `cite-${id}-${Math.random().toString(36).slice(2, 7)}`;
                const link = el('a', 'evidence-cite', id);
                Object.assign(link, { href: `#${key}` });
                link.dataset.evidence = key;
                link.setAttribute('aria-expanded', 'false');
                link.title = [source.publisher, source.year].filter(Boolean).join(' ') || 'Source';
                frag.append(link);
                // Folds stack under the paragraph in the order their links appear.
                if (block) {
                    // The opened source shows its number; clicking the number closes it again.
                    const rows = sourceRows(source);
                    const number = el('button', 'evidence-number evidence-number--toggle', id);
                    number.type = 'button';
                    number.dataset.evidence = key;
                    number.title = 'Hide this source';
                    number.setAttribute('aria-label', `Hide source ${id}`);
                    rows[0].prepend(number);
                    const box = fold(key, 'sources', ...rows);
                    box.dataset.cite = 'true';
                    if (nested) box.classList.add('is-nested');
                    (lastFold.get(block) || block).after(box);
                    lastFold.set(block, box);
                }
            }
            node.replaceWith(frag);
        }
        separateCites(prose);
    }

    // A small button that opens a fold (the bar's, or one nested in the model's box).
    function toggleButton(key, kind, label, iconName, group) {
        const button = el('button', 'evidence-toggle');
        button.type = 'button';
        button.dataset.evidence = key;
        button.dataset.kind = kind;
        if (group) button.dataset.evidenceGroup = group;
        button.setAttribute('aria-expanded', 'false');
        button.setAttribute('aria-label', label);
        button.title = label;
        button.innerHTML = icon(iconName);
        return button;
    }

    // The 3D model: what it shows, what it was made from, how, and (loaded when opened) its source
    // notes and the code that generated it.
    function modelBody(model) {
        const body = [];
        if (model.note) {
            const note = el('div', 'evidence-model-note');
            const html = root.app?.renderMarkdown?.(model.note);
            if (html) note.innerHTML = html; else note.textContent = model.note;
            body.push(note);
        }
        const sources = [];
        if (isUrl(model.source)) sources.push({ label: model.link_label || (model.procedural ? 'Model basis' : '3D model'),
            url: model.source, title: [model.author, model.license].filter(Boolean).join(', ') });
        if (isUrl(model.basis_url) && model.basis_url !== model.source)
            sources.push({ label: 'Basis', url: model.basis_url, title: model.basis_label });
        if (isUrl(model.reference)) sources.push({ label: model.reference_label || 'Reference', url: model.reference });
        for (const extra of model.additional_sources || [])
            if (isUrl(extra.url)) sources.push({ label: extra.label || 'Model source', url: extra.url });
        if (sources.length) {
            const list = el('div', 'evidence-section');
            for (const source of sources) {
                const wrap = el('div', 'evidence-entry');
                wrap.append(...sourceRows(source));
                list.append(wrap);
            }
            body.push(list);
        }
        const processing = model.processing || {};
        const steps = Array.isArray(processing.operations) ? processing.operations : [];
        if (steps.length) {
            const list = el('ol', 'evidence-steps');
            for (const step of steps) list.append(el('li', '', step));
            body.push(list);
        }
        const notes = [processing.provenance, model.reference].find(path => /\.md$/.test(path || '') && !isUrl(path));
        const script = processing.script || processing.generator;
        const extras = [];
        if (notes) extras.push({ key: 'model-notes', label: 'Source notes', short: 'Notes', icon: 'file-text', load: notes, as: 'markdown' });
        if (typeof script === 'string' && /^[\w./-]+\.(py|mjs|js|cjs)\b/.test(script))
            extras.push({ key: 'model-code', label: 'Code that built it', short: 'Code', icon: 'code', load: script.split(/\s+/)[0], as: 'code', command: script });
        if (extras.length) {
            const row = el('div', 'evidence-subbar');
            const folds = [];
            for (const extra of extras) {
                const chip = toggleButton(extra.key, 'model', extra.label, extra.icon, 'model-sub');
                chip.classList.add('has-label');
                chip.append(el('span', '', extra.short));
                row.append(chip);
                const sub = fold(extra.key, 'model', el('div', 'evidence-loading', 'Loading'));
                Object.assign(sub.dataset, { load: extra.load, loadAs: extra.as, command: extra.command || extra.load });
                sub.classList.add('is-nested');
                folds.push(sub);
            }
            body.push(row, ...folds);
        }
        return body;
    }

    // The bar and its folds, or null when the item has none of them.
    function bar(item, app, model = null) {
        const trace = item?.facts?.source_trace || {};
        const entries = [];

        // A step is a LaTeX line, or { say, tex, cite } for a worked example: a plain sentence,
        // its display equation, and the numbers of the sources it uses.
        const steps = Array.isArray(item?.facts?.derivation) ? item.facts.derivation : [];
        const worked = steps.some(step => step && typeof step === 'object');
        const lines = worked ? [] : steps.map(line => `$$${line}$$`);
        if (!lines.length) {
            if (trace.derivation_note) {
                lines.push(app.formatTraceDerivation(trace.derivation_note));
                lines.push(...(app.buildDerivedEstimateDetails?.(item, trace) || []));
            }
            if (trace.conversion_note) lines.push(app.formatTracePlainText(trace.conversion_note));
        }
        if (worked) {
            const list = el('ol', 'evidence-steps');
            for (const step of steps) {
                const li = el('li', 'evidence-step');
                const { say, tex, cite } = typeof step === 'object' ? step : { tex: step };
                if (say) {
                    const text = el('div', 'evidence-step__say');
                    text.innerHTML = app.renderMarkdown(say);
                    const known = new Map(citationsOf(item).map(c => [String(c.id), c]));
                    const refs = [].concat(cite || []).map(id => known.get(String(id))).filter(Boolean);
                    for (const source of refs) (text.lastElementChild || text).append(`[^${source.id}]`);
                    li.append(text);
                }
                if (tex) {
                    const math = el('div', 'evidence-derivation');
                    math.innerHTML = app.renderMarkdown(`$$\\displaystyle ${tex}$$`);
                    li.append(math);
                }
                list.append(li);
            }
            entries.push({ key: 'derivation', kind: 'derivation', label: 'Derivation', icon: 'sigma', body: [list] });
        } else if (lines.length) {
            const math = el('div', 'evidence-derivation');
            math.innerHTML = app.renderMarkdown(lines.join('\n\n'));
            entries.push({ key: 'derivation', kind: 'derivation', label: 'Derivation', icon: 'sigma', body: [math] });
        }

        const sources = sourcesOf(item, app);
        const cited = citationsOf(item).length > 0;
        const sourceBody = sources.map((source, index) => {
            const wrap = el('div', 'evidence-entry');
            wrap.dataset.sourceId = String(cited ? source.id : index + 1);
            wrap.append(...sourceRows(source, cited ? source.id : (sources.length > 1 ? index + 1 : null)));
            return wrap;
        });

        const listed = Array.isArray(item?.facts?.assumptions) ? item.facts.assumptions : [];
        const assumed = (listed.length ? listed : [trace.source_basis, item?.qualifiers?.assumption])
            .filter(Boolean).map(text => app.formatTracePlainText(text));
        if (assumed.length) {
            const text = el('div', 'evidence-assumptions');
            text.innerHTML = app.renderMarkdown(assumed.join('\n\n'));
            entries.push({ key: 'assumptions', kind: 'assumptions', label: 'Assumptions', icon: 'sliders-horizontal', body: [text] });
        }
        if (model && (model.note || model.source || model.processing))
            entries.push({ key: 'model', kind: 'model', label: model.note_heading || 'What this 3D model shows', head: '3D model', icon: 'box', body: modelBody(model) });
        if (sourceBody.length) entries.push({ key: 'sources', kind: 'sources', label: 'Sources', icon: 'library', body: sourceBody });
        if (!entries.length) return null;

        // Each part is a header (its icon and name) that opens and closes the box under it. All
        // start open; the ones a reader closes stay closed (restoreOpen).
        const row = el('div', 'evidence-sections');
        for (const entry of entries) {
            const head = el('button', 'evidence-head');
            head.type = 'button';
            head.dataset.evidence = entry.key;
            head.dataset.kind = entry.kind;
            head.setAttribute('aria-expanded', 'true');
            head.title = entry.label;
            head.innerHTML = icon(entry.icon);
            head.append(el('span', '', entry.head || entry.label));
            head.insertAdjacentHTML('beforeend', `<span class="evidence-head__chevron">${icon('chevron-right')}</span>`);
            const box = fold(entry.key, entry.kind, ...entry.body);
            box.dataset.group = 'bar';
            box.dataset.open = 'true';
            if (entry.kind !== 'sources') linkFoldCites(box, item);
            row.append(head, box);
        }
        return { row, folds: [] };
    }

    // A floating Back button returns to where a superscript was clicked. It leaves once used, once
    // that spot is back in view, or when the panel is rebuilt for another item.
    function showBack(container, scroller, top, ref) {
        container.querySelector(':scope > .evidence-back')?.remove();
        const button = el('button', 'evidence-back');
        button.type = 'button';
        button.innerHTML = `${icon('corner-up-left')}<span>Back</span>`;
        button.title = 'Back to where you were';
        container.append(button);
        const done = () => { scroller.removeEventListener('scroll', watch); button.remove(); };
        const inView = () => {
            const view = scroller.getBoundingClientRect(), at = ref.getBoundingClientRect();
            return at.top >= view.top && at.bottom <= view.bottom;
        };
        let armed = false;
        setTimeout(() => { armed = true; }, 900);
        const watch = () => { if (armed && ref.isConnected && inView()) done(); };
        scroller.addEventListener('scroll', watch, { passive: true });
        button.addEventListener('click', event => {
            event.stopPropagation();
            done();
            scroller.scrollTo({ top, behavior: 'smooth' });
            ref.classList.remove('is-pointed');
            void ref.offsetWidth;
            ref.classList.add('is-pointed');
        });
    }

    // Which parts a reader has closed is kept across items and visits (localStorage
    // 'evidence-closed'); everything else starts open.
    const CLOSED_KEY = 'evidence-closed';
    function closedKeys() {
        try {
            const keys = JSON.parse(localStorage.getItem(CLOSED_KEY) || '[]');
            return new Set(Array.isArray(keys) ? keys : []);
        } catch { return new Set(); }
    }
    function saveOpen(container) {
        const closed = closedKeys();
        for (const node of container.querySelectorAll('[data-evidence-fold][data-group="bar"]')) {
            if (node.dataset.open === 'true') closed.delete(node.dataset.evidenceFold);
            else closed.add(node.dataset.evidenceFold);
        }
        try { localStorage.setItem(CLOSED_KEY, JSON.stringify([...closed])); } catch {}
    }
    function restoreOpen(container) {
        for (const key of closedKeys()) {
            const target = container.querySelector(`[data-evidence-fold="${key}"][data-group="bar"]`);
            const toggle = container.querySelector(`[data-evidence="${key}"]`);
            if (!target || !toggle) continue;
            // Closed at once, without the slide.
            target.style.transition = 'none';
            target.dataset.open = 'false';
            toggle.setAttribute('aria-expanded', 'false');
            requestAnimationFrame(() => requestAnimationFrame(() => { target.style.transition = ''; }));
        }
        // Open boxes with source notes or code load them now.
        for (const target of container.querySelectorAll('[data-evidence-fold][data-group="bar"][data-open="true"][data-load]'))
            if (!target.dataset.loaded) load(target);
    }

    // Toggle folds from one listener on the panel (it is rebuilt for every item).
    function install(container) {
        if (!container || container.evidenceInstalled) return;
        container.evidenceInstalled = true;
        container.addEventListener('click', event => {
            const ref = event.target.closest?.('[data-source-ref]');
            if (ref && container.contains(ref)) {
                event.preventDefault();
                const sources = container.querySelector('[data-evidence-fold="sources"]');
                if (sources && sources.dataset.open !== 'true') setOpen(container, 'sources');
                const entry = sources?.querySelector(`[data-source-id="${ref.dataset.sourceRef}"]`);
                if (entry) {
                    const scroller = scrollerOf(ref);
                    if (scroller) showBack(container, scroller, scroller.scrollTop, ref);
                    entry.classList.remove('is-pointed');
                    void entry.offsetWidth;
                    entry.classList.add('is-pointed');
                    setTimeout(() => entry.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 260);
                }
                return;
            }
            const toggle = event.target.closest?.('[data-evidence]');
            if (!toggle || !container.contains(toggle)) return;
            event.preventDefault();
            setOpen(container, toggle.dataset.evidence);
        });
    }
    function setOpen(container, key) {
        const toggle = container.querySelector(`[data-evidence="${key}"]`);
        const target = container.querySelector(`[data-evidence-fold="${key}"]`);
        if (!toggle || !target) return;
        const open = target.dataset.open !== 'true';
        // Buttons toggle on their own; a box opened later goes below the ones already open.
        if (open && target.dataset.group && target.dataset.group !== 'bar') {
            const peers = [...target.parentElement.children].filter(node => node.dataset?.group === target.dataset.group);
            const lastOpen = peers.filter(node => node !== target && node.dataset.open === 'true').pop();
            if (lastOpen) lastOpen.after(target);
            else if (peers[0] !== target) peers[0].before(target);
        }
        if (target.dataset.cite === 'true') {
            if (open) splitAt(toggle, target);
            else afterClose(target, () => rejoin(target));
        }
        target.dataset.open = String(open);
        toggle.setAttribute('aria-expanded', String(open));
        if (target.dataset.group === 'bar') saveOpen(container);
        if (open) {
            if (target.dataset.load && !target.dataset.loaded) load(target);
            if (target.dataset.group !== 'bar') reveal(target);
        }
    }

    // Source notes and generator code load the first time they are opened.
    function load(target) {
        target.dataset.loaded = 'loading';
        const box = target.querySelector('.evidence-box');
        const path = target.dataset.load;
        fetch(path, { cache: 'no-cache' })
            .then(response => response.ok ? response.text() : Promise.reject(new Error(response.status)))
            .then(text => {
                if (target.dataset.loadAs === 'markdown') {
                    const notes = el('div', 'evidence-notes');
                    const body = text.replace(/^---\n[\s\S]*?\n---\n/, '');
                    notes.innerHTML = root.app?.renderMarkdown?.(body) ?? '';
                    if (!notes.innerHTML) notes.textContent = body;
                    box.replaceChildren(notes);
                    root.app?.typesetMathIfReady?.(notes);
                } else {
                    const head = el('div', 'evidence-code-head', target.dataset.command);
                    head.append(el('span', 'evidence-code-lines', `${text.split('\n').length} lines`));
                    const pre = el('pre', 'evidence-code');
                    pre.append(el('code', '', text));
                    box.replaceChildren(head, pre);
                }
                target.dataset.loaded = 'true';
                reveal(target);
            })
            .catch(() => {
                box.replaceChildren(el('div', 'evidence-loading', `Could not load ${path}`));
                target.dataset.loaded = '';
            });
    }

    // Scroll the panel while a fold opens so what just appeared comes into view, without pushing
    // the fold's own top out of sight.
    function scrollerOf(node) {
        for (let parent = node.parentElement; parent; parent = parent.parentElement) {
            const overflow = getComputedStyle(parent).overflowY;
            if ((overflow === 'auto' || overflow === 'scroll') && parent.scrollHeight > parent.clientHeight + 1) return parent;
        }
        return null;
    }
    function reveal(target, ms = 420) {
        const start = performance.now();
        const step = now => {
            const scroller = scrollerOf(target);
            if (scroller) {
                const view = scroller.getBoundingClientRect(), box = target.getBoundingClientRect();
                const below = box.bottom - (view.bottom - 12), room = box.top - (view.top + 8);
                if (below > 0 && room > 0) scroller.scrollTop += Math.min(below, room);
            }
            if (now - start < ms) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
    }
    // A citation opens right under its sentence: its paragraph splits after the link while the
    // fold is open (the halves touch, so nothing else moves), and joins again once it has closed.
    function splitAt(link, target) {
        const block = link.closest('p, li, blockquote');
        if (!block) return;
        // Split after the whole run of adjacent citations ("...flight.[2][3]"), not inside it.
        let last = link;
        for (let node = link.nextSibling; node; node = node.nextSibling) {
            if (node.nodeType === 3 && !node.nodeValue.trim()) continue;
            if (node.nodeType === 1 && node.classList.contains('evidence-cite')) { last = node; continue; }
            if (node.nodeType === 1 && node.classList.contains('evidence-cite-sep')) continue;
            break;
        }
        const range = document.createRange();
        range.setStartAfter(last);
        range.setEndAfter(block.lastChild);
        const rest = range.extractContents();
        // Below any source already open at this split, so they read in the order opened.
        let anchor = block;
        while (anchor.nextElementSibling?.classList.contains('evidence-fold') &&
            anchor.nextElementSibling.dataset.open === 'true' && anchor.nextElementSibling !== target)
            anchor = anchor.nextElementSibling;
        if (rest.textContent.trim()) {
            const tail = block.cloneNode(false);
            tail.append(rest);
            tail.dataset.evidenceTail = 'true';
            block.dataset.evidenceSplit = 'true';
            anchor.after(target, tail);
        } else {
            block.append(rest);
            anchor.after(target);
        }
    }
    function rejoin(target) {
        if (target.dataset.open === 'true') return;
        let head = target.previousElementSibling, tail = target.nextElementSibling;
        while (head?.classList.contains('evidence-fold')) head = head.previousElementSibling;
        while (tail?.classList.contains('evidence-fold')) tail = tail.nextElementSibling;
        if (tail?.dataset.evidenceTail !== 'true' || head?.dataset.evidenceSplit !== 'true') return;
        // Another source still open at this split keeps it.
        for (let node = head.nextElementSibling; node && node !== tail; node = node.nextElementSibling)
            if (node.dataset.open === 'true') return;
        head.append(...tail.childNodes);
        tail.remove();
        delete head.dataset.evidenceSplit;
    }
    function afterClose(target, done) {
        const finish = () => { clearTimeout(timer); target.removeEventListener('transitionend', onEnd); done(); };
        const onEnd = event => { if (event.target === target && event.propertyName === 'grid-template-rows') finish(); };
        const timer = setTimeout(finish, 400);
        target.addEventListener('transitionend', onEnd);
    }

    root.ItemEvidence = { linkCitations, bar, install, setOpen, restoreOpen, citationsOf, citationIdFor, sourceRef, separateCites, TIERS };
})(typeof window !== 'undefined' ? window : globalThis);
