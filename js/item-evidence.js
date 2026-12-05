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
//     input with its citation number, e.g. 0.096^{[1]}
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

    function citationsOf(item) {
        const list = item?.facts?.citations;
        return Array.isArray(list) ? list.filter(c => c && c.id != null) : [];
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
        else if (source.figure) rows.push(el('div', 'evidence-figure', source.figure));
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

    // Replace [^n] in the rendered prose with numbered links; each opens a fold under its paragraph.
    function linkCitations(prose, item) {
        const cited = new Map(citationsOf(item).map(c => [String(c.id), c]));
        const walker = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT);
        const hits = [], lastFold = new Map();
        for (let node = walker.nextNode(); node; node = walker.nextNode())
            if (/\[\^\d+\]/.test(node.nodeValue)) hits.push(node);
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
                    const box = fold(key, 'sources', ...sourceRows(source));
                    box.dataset.cite = 'true';
                    (lastFold.get(block) || block).after(box);
                    lastFold.set(block, box);
                }
            }
            node.replaceWith(frag);
        }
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
        if (model.note) body.push(el('p', 'evidence-model-note', model.note));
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
        if (notes) extras.push({ key: 'model-notes', label: 'Source notes', icon: 'file-text', load: notes, as: 'markdown' });
        if (typeof script === 'string' && /^[\w./-]+\.(py|mjs|js|cjs)\b/.test(script))
            extras.push({ key: 'model-code', label: 'Code that built it', icon: 'code', load: script.split(/\s+/)[0], as: 'code', command: script });
        if (extras.length) {
            const row = el('div', 'evidence-subbar');
            const folds = [];
            for (const extra of extras) {
                row.append(toggleButton(extra.key, 'model', extra.label, extra.icon, 'model-sub'));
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

        const lines = Array.isArray(item?.facts?.derivation) ? item.facts.derivation.map(line => `$$${line}$$`) : [];
        if (!lines.length) {
            if (trace.derivation_note) {
                lines.push(app.formatTraceDerivation(trace.derivation_note));
                lines.push(...(app.buildDerivedEstimateDetails?.(item, trace) || []));
            }
            if (trace.conversion_note) lines.push(app.formatTracePlainText(trace.conversion_note));
        }
        if (lines.length) {
            const math = el('div', 'evidence-derivation');
            math.innerHTML = app.renderMarkdown(lines.join('\n\n'));
            entries.push({ key: 'derivation', kind: 'derivation', label: 'Derivation', icon: 'sigma', body: [math] });
        }

        const sources = sourcesOf(item, app);
        const cited = citationsOf(item).length > 0;
        const sourceBody = sources.map((source, index) => {
            const wrap = el('div', 'evidence-entry');
            wrap.append(...sourceRows(source, cited ? source.id : (sources.length > 1 ? index + 1 : null)));
            return wrap;
        });
        if (sourceBody.length) entries.push({ key: 'sources', kind: 'sources', label: 'Sources', icon: 'library', body: sourceBody });

        const assumed = [trace.source_basis, item?.qualifiers?.assumption]
            .filter(Boolean).map(text => app.formatTracePlainText(text));
        if (assumed.length) {
            const text = el('div', 'evidence-assumptions');
            text.innerHTML = app.renderMarkdown(assumed.join('\n\n'));
            entries.push({ key: 'assumptions', kind: 'assumptions', label: 'Assumptions', icon: 'sliders-horizontal', body: [text] });
        }
        if (model && (model.note || model.source || model.processing))
            entries.push({ key: 'model', kind: 'model', label: model.note_heading || 'What this 3D model shows', icon: 'box', body: modelBody(model) });
        if (!entries.length) return null;

        const row = el('div', 'evidence-bar');
        const folds = [];
        for (const entry of entries) {
            row.append(toggleButton(entry.key, entry.kind, entry.label, entry.icon, 'bar'));
            folds.push(fold(entry.key, entry.kind, ...entry.body));
        }
        return { row, folds };
    }

    // Toggle folds from one listener on the panel (it is rebuilt for every item).
    function install(container) {
        if (!container || container.evidenceInstalled) return;
        container.evidenceInstalled = true;
        container.addEventListener('click', event => {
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
        if (toggle.dataset.evidenceGroup)
            for (const other of container.querySelectorAll(`[data-evidence-group="${toggle.dataset.evidenceGroup}"]`)) {
                other.setAttribute('aria-expanded', 'false');
                const otherFold = container.querySelector(`[data-evidence-fold="${other.dataset.evidence}"]`);
                if (otherFold) otherFold.dataset.open = 'false';
            }
        if (target.dataset.cite === 'true') {
            if (open) splitAt(toggle, target);
            else afterClose(target, () => rejoin(target));
        }
        target.dataset.open = String(open);
        toggle.setAttribute('aria-expanded', String(open));
        if (open) {
            if (target.dataset.load && !target.dataset.loaded) load(target);
            fitBox(target.querySelector(':scope > div > .evidence-box'));
            reveal(target);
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
    // The CSS runs a box edge to edge with --detail-pad-x; where that did not take (a browser or
    // window that resolved the variable to nothing), the box is measured against its card and
    // its edges set inline.
    function fitBox(box) {
        const card = box?.closest('.experience-detail, .panel-window__detail, #tooltip.tooltip--panel');
        const host = box?.parentElement;
        if (!card || !host) return;
        box.style.removeProperty('margin-left'); box.style.removeProperty('margin-right');
        box.style.removeProperty('padding-left'); box.style.removeProperty('padding-right');
        const c = card.getBoundingClientRect(), b = box.getBoundingClientRect(), h = host.getBoundingClientRect();
        const innerLeft = c.left + card.clientLeft, innerRight = innerLeft + card.clientWidth;
        if (Math.abs(b.left - innerLeft) < 1.5 && Math.abs(b.right - innerRight) < 1.5) return;
        const left = Math.max(0, h.left - innerLeft), right = Math.max(0, innerRight - h.right);
        box.style.marginLeft = `${-left}px`; box.style.paddingLeft = `${left}px`;
        box.style.marginRight = `${-right}px`; box.style.paddingRight = `${right}px`;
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

    root.ItemEvidence = { linkCitations, bar, install, setOpen, fitBox, citationsOf, TIERS };
})(typeof window !== 'undefined' ? window : globalThis);
