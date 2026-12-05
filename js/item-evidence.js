// Evidence for an item's description: numbered citations in the prose that open their source
// right under the paragraph, and a bar under the prose that opens the derivation (Σ), the
// sources and the assumptions. One fold is open at a time in the bar; citations open freely.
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

    function fold(key, ...children) {
        const outer = el('div', 'evidence-fold');
        outer.dataset.evidenceFold = key;
        outer.dataset.open = 'false';
        const inner = el('div');
        const box = el('div', 'evidence-box');
        box.append(...children);
        inner.append(box);
        outer.append(inner);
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
                    const box = fold(key, ...sourceRows(source));
                    box.dataset.cite = 'true';
                    (lastFold.get(block) || block).after(box);
                    lastFold.set(block, box);
                }
            }
            node.replaceWith(frag);
        }
    }

    // The Σ / sources / assumptions bar and its folds, or null when the item has none of them.
    function bar(item, app, extraSources = []) {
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
            entries.push({ key: 'derivation', label: 'Derivation', icon: 'sigma', body: [math] });
        }

        const sources = sourcesOf(item, app);
        const cited = citationsOf(item).length > 0;
        const sourceBody = sources.map((source, index) => {
            const wrap = el('div', 'evidence-entry');
            wrap.append(...sourceRows(source, cited ? source.id : (sources.length > 1 ? index + 1 : null)));
            return wrap;
        });
        for (const extra of extraSources) {
            if (!isUrl(extra.url)) continue;
            const wrap = el('div', 'evidence-entry');
            wrap.append(...sourceRows({ label: extra.label, url: extra.url }));
            sourceBody.push(wrap);
        }
        if (sourceBody.length) entries.push({ key: 'sources', label: 'Sources', icon: 'library', body: sourceBody });

        const assumed = [trace.source_basis, item?.qualifiers?.assumption]
            .filter(Boolean).map(text => app.formatTracePlainText(text));
        if (assumed.length) {
            const text = el('div', 'evidence-assumptions');
            text.innerHTML = app.renderMarkdown(assumed.join('\n\n'));
            entries.push({ key: 'assumptions', label: 'Assumptions', icon: 'sliders-horizontal', body: [text] });
        }
        if (!entries.length) return null;

        const row = el('div', 'evidence-bar');
        const folds = [];
        for (const entry of entries) {
            const button = el('button', 'evidence-toggle');
            button.type = 'button';
            button.dataset.evidence = entry.key;
            button.dataset.evidenceGroup = 'bar';
            button.setAttribute('aria-expanded', 'false');
            button.setAttribute('aria-label', entry.label);
            button.title = entry.label;
            button.innerHTML = icon(entry.icon);
            row.append(button);
            folds.push(fold(entry.key, ...entry.body));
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

    root.ItemEvidence = { linkCitations, bar, install, setOpen, citationsOf, TIERS };
})(typeof window !== 'undefined' ? window : globalThis);
