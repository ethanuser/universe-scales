// The description panel in its own window. js/panel-dock.js opens an always-on-top
// Picture-in-Picture window where the browser has them, or a plain pop-up (panel.html); both are
// set up here. No header bar: one small floating button in the top corner takes the card back
// into the page, so the description has the whole height. the page pushes the panel's content in through PanelWindow.show, and the arrows and the
// dock button use the page's own controls, so both windows always show the same item.
(function () {
    'use strict';
    function setup(win, host) {
        const doc = win.document;
        const icon = name => host?.Icons?.svg(name) || win.Icons?.svg(name) || '';
        const button = (attrs, label, name) =>
            `<button type="button" class="panel-dock-button" ${attrs} aria-label="${label}" title="${label}">${icon(name)}</button>`;
        doc.body.className = 'panel-window';
        doc.body.innerHTML = `<nav class="panel-window__bar" aria-label="Description window">
                ${button('data-back', 'Back to the page (P)', 'picture-in-picture-2')}
            </nav>
            <article class="experience-detail panel-window__detail" aria-live="polite"></article>`;
        const detail = doc.querySelector('.panel-window__detail');
        // MathJax and other styles the page adds at run time. MathJax adds glyph rules through the
        // style sheet API as new symbols appear, so the copy is rebuilt from the live rules whenever
        // their count changes.
        let copiedRules = -1;
        const runtime = doc.createElement('style');
        doc.head.append(runtime);
        const copyStyles = () => {
            if (!host || host === win) return;
            try {
                const sheets = [...host.document.querySelectorAll('head style')].map(style => style.sheet).filter(Boolean);
                const count = sheets.reduce((sum, sheet) => sum + sheet.cssRules.length, 0);
                if (count === copiedRules) return;
                runtime.textContent = sheets.map(sheet => [...sheet.cssRules].map(rule => rule.cssText).join('\n')).join('\n');
                copiedRules = count;
            } catch {}
        };
        // The arrow keys still step through items, using the page's own buttons.
        const step = delta => {
            try { host?.document.querySelector(`.app-bar [aria-label="${delta < 0 ? 'Previous item' : 'Next item'}"]`)?.click(); } catch {}
        };
        const back = () => {
            try { host?.PanelDock?.toggle(); } catch {}
            if (!win.closed) win.close();
        };
        doc.querySelector('[data-back]').addEventListener('click', back);
        // The value's other units open and close in the page, which mirrors them back here.
        detail.addEventListener('click', event => {
            // Citations and the evidence bar open in the page, which mirrors the fold back here.
            const evidence = event.target.closest('[data-evidence]');
            if (evidence) {
                event.preventDefault();
                try { host?.ItemEvidence?.setOpen(host.document.querySelector('.app-main > .experience .experience-detail'), evidence.dataset.evidence); } catch {}
                return;
            }
            if (!event.target.closest('.unit-value-trigger')) return;
            try { host?.document.querySelector('.app-main > .experience .experience-detail .unit-value-trigger')?.click(); } catch {}
        });
        doc.addEventListener('keydown', event => {
            if (event.altKey || event.ctrlKey || event.metaKey) return;
            if (event.key === 'ArrowLeft') step(-1);
            else if (event.key === 'ArrowRight') step(1);
            else if (event.key === 'p' || event.key === 'P') back();
        });
        win.PanelWindow = {
            show(html, item, theme) {
                copyStyles();
                detail.innerHTML = html;
                // Controls that only work in the page itself are left out here.
                detail.querySelectorAll('.panel-dock-tools, .panel-dock-closer').forEach(el => el.remove());
                doc.title = item ? `${item}: Universe Scales` : 'Universe Scales: description';
                if (theme) doc.documentElement.dataset.theme = theme;
                else delete doc.documentElement.dataset.theme;
            }
        };
        // The page's styled tooltips, in this window too.
        try { host?.AppTooltips?.install(doc); } catch {}
        if (!host) detail.textContent = 'Open this panel from the explorer.';
        return win.PanelWindow;
    }
    window.PanelWindowSetup = setup;
    // panel.html: the plain pop-up sets itself up for the page that opened it.
    if (document.body?.classList.contains('panel-window-page')) {
        setup(window, window.opener);
        try { window.opener?.PanelDock?.sync(); } catch {}
    }
})();
