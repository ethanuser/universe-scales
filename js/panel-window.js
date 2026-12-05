// The description panel's own window (panel.html). The opening page pushes the panel's content
// here through PanelWindow.show; the arrows and the dock button use that page's controls.
(function () {
    'use strict';
    const opener = window.opener;
    const detail = document.getElementById('panel-window-detail');
    const name = document.getElementById('panel-window-name');
    // MathJax and other styles the opening page adds at run time.
    let stylesCopied = false;
    function copyStyles() {
        if (stylesCopied || !opener) return;
        try {
            opener.document.querySelectorAll('head style').forEach(style => document.head.append(style.cloneNode(true)));
            stylesCopied = true;
        } catch {}
    }
    window.PanelWindow = {
        show(html, item, theme) {
            copyStyles();
            detail.innerHTML = html;
            // Controls that only work in the page itself are left out here.
            detail.querySelectorAll('.panel-dock-tools').forEach(el => el.remove());
            name.textContent = item || 'Description';
            document.title = item ? `${item}: Universe Scales` : 'Universe Scales: description';
            if (theme) document.documentElement.dataset.theme = theme;
            else delete document.documentElement.dataset.theme;
        }
    };
    const step = delta => {
        try { opener?.document.querySelector(`.app-bar [aria-label="${delta < 0 ? 'Previous item' : 'Next item'}"]`)?.click(); } catch {}
    };
    document.querySelectorAll('[data-step]').forEach(button => button.addEventListener('click', () => step(Number(button.dataset.step))));
    document.querySelector('[data-act="return"]').addEventListener('click', () => {
        try { opener?.PanelDock?.toggle(); } catch {}
        window.close();
    });
    document.addEventListener('keydown', event => {
        if (event.altKey || event.ctrlKey || event.metaKey) return;
        if (event.key === 'ArrowLeft') step(-1);
        else if (event.key === 'ArrowRight') step(1);
    });
    if (!opener) detail.textContent = 'Open this panel from the explorer.';
    else try { opener.PanelDock?.sync(); } catch {}
})();
