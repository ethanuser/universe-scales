// The description panel in its own window. js/panel-dock.js opens a plain pop-up (panel.html),
// set up here: the page pushes the panel's content in through PanelWindow.show, and the arrows and the
// dock button use the page's own controls, so both windows always show the same item.
(function () {
    'use strict';
    function setup(win, host) {
        const doc = win.document;
        const icon = name => host?.Icons?.svg(name) || win.Icons?.svg(name) || '';
        const button = (attrs, label, name) =>
            `<button type="button" class="panel-dock-button" ${attrs} aria-label="${label}" title="${label}">${icon(name)}</button>`;
        doc.body.className = 'panel-window';
        doc.body.innerHTML = `<header class="panel-window__bar">
                ${button('data-step="-1"', 'Previous (←)', 'chevron-left')}
                <span class="panel-window__name">Description</span>
                ${button('data-step="1"', 'Next (→)', 'chevron-right')}
                ${button('data-back="side"', 'Side panel', host?.PanelDock?.side === 'right' ? 'panel-right' : 'panel-left')}
                ${button('data-back="float"', 'Float', 'picture-in-picture-2')}
            </header>
            <article class="experience-detail panel-window__detail" aria-live="polite"></article>`;
        const detail = doc.querySelector('.panel-window__detail');
        const name = doc.querySelector('.panel-window__name');
        // MathJax and other styles the page adds at run time.
        let stylesCopied = false;
        const copyStyles = () => {
            if (stylesCopied || !host || host === win) return;
            try { host.document.querySelectorAll('head style').forEach(style => doc.head.append(style.cloneNode(true))); stylesCopied = true; } catch {}
        };
        const step = delta => {
            try { host?.document.querySelector(`.app-bar [aria-label="${delta < 0 ? 'Previous item' : 'Next item'}"]`)?.click(); } catch {}
        };
        doc.querySelectorAll('[data-step]').forEach(el => el.addEventListener('click', () => step(Number(el.dataset.step))));
        doc.querySelectorAll('[data-back]').forEach(el => el.addEventListener('click', () => {
            try { host?.PanelDock?.setMode(el.dataset.back, { reveal: true }); } catch {}
            if (!win.closed) win.close();
        }));
        // The value's other units open and close in the page, which mirrors them back here.
        detail.addEventListener('click', event => {
            if (!event.target.closest('.unit-value-trigger')) return;
            try { host?.document.querySelector('.app-main > .experience .experience-detail .unit-value-trigger')?.click(); } catch {}
        });
        doc.addEventListener('keydown', event => {
            if (event.altKey || event.ctrlKey || event.metaKey) return;
            if (event.key === 'ArrowLeft') step(-1);
            else if (event.key === 'ArrowRight') step(1);
        });
        win.PanelWindow = {
            show(html, item, theme) {
                copyStyles();
                detail.innerHTML = html;
                // Controls that only work in the page itself are left out here.
                detail.querySelectorAll('.panel-dock-tools, .panel-dock-closer').forEach(el => el.remove());
                name.textContent = item || 'Description';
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
