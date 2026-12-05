(function (root) {
    const { dom, svg, Slider, Clock, button, number } = ScaleControls;
    const { log, nearest, clamp } = ScaleMath;
    const registry = {
        length: ['Size explorer', 'spatial'],
        area: ['Area explorer', 'spatial'],
        volume: ['Volume explorer', 'spatial'],
        counts: ['Count explorer', 'counts'],
        brightness: ['Light explorer', 'brightness'],
        speed: ['Motion explorer', 'motion'],
        acceleration: ['Motion explorer', 'motion'],
        jerk: ['Motion explorer', 'motion'],
        frequency: ['Cycle explorer', 'motion'],
        'sound-frequency': ['Cycle explorer', 'motion'],
        'angular-velocity': ['Spin explorer', 'motion'],
        angle: ['Viewing angle', 'angle'],
        'visual-angle': ['Viewing angle', 'angle']
    };
    root.ScaleExplorers = registry;
    class DimensionExperiences {
        constructor(app) {
            this.app = app;
            this.active = false;
            this.host = document.getElementById('dimension-experience');
            this.switcher = document.getElementById('view-switch');
            this.fullscreenState = null;
            this.fullscreenRequest = 0;
            // App shell: the shared top-bar button (wired in app-shell.js) works in every view.
            this.fullscreenButton = globalThis.document?.getElementById?.('fullscreen-toggle') || null;
            this.onFullscreenChange = () => this.handleFullscreenChange();
            this.assets = {};
            this.images = new Map();
            this.clock = new Clock((time) => this.renderer?.render(time));
            this.resize = new ResizeObserver(() =>
                this.renderer?.render(this.clock.time)
            );
            this.resize.observe(this.host);
            document.addEventListener('visibilitychange', () => {
                if (document.hidden) {
                    this.pause();
                    this.audio?.stop();
                }
            });
            window.addEventListener('pagehide', () => {
                this.pause();
                this.audio?.stop();
            });
            fetch('content/visualizations/assets.json')
                .then((r) => (r.ok ? r.json() : {}))
                .then((assets) => {
                    this.assets = assets;
                    if (this.active) this.renderer?.render(this.clock.time);
                })
                .catch(() => {});
            fetch('content/visualizations/brightness-images.json')
                .then(r => r.ok ? r.json() : {})
                .then(registry => {
                    this.explorerImages = {...this.explorerImages,...registry.images};
                    if (this.active) { this.updateDetail(); this.renderer?.render(this.clock.time); }
                }).catch(() => {});
            fetch('content/visualizations/motion-images.json')
                .then(r => r.ok ? r.json() : {})
                .then(registry => {
                    this.explorerImages = {...this.explorerImages,...registry.images};
                    if (this.active) { this.updateDetail(); this.renderer?.render(this.clock.time); }
                }).catch(() => {});
            this.audio = new ScaleAudio(app);
        }
        get dimension() {
            return this.app.currentDimension;
        }
        get item() {
            return this.items[this.index];
        }
        get config() {
            return registry[this.dimension];
        }
        readItems() {
            return this.app
                .getAllItems()
                .filter(
                    (item) =>
                        Number.isFinite(Number(item.value)) &&
                        Number(item.value) > 0
                )
                .map((item) => ({ ...item, value: Number(item.value) }))
                .sort((a, b) => a.value - b.value);
        }
        fingerprint(items) {
            return JSON.stringify(
                items.map(
                    ({ id, name, value, description, source, imageData }) => [
                        id,
                        name,
                        value,
                        description,
                        source,
                        imageData
                    ]
                )
            );
        }
        get pair() {
            return [this.items[Math.max(0, this.index - 1)], this.item].filter(
                (x, i, a) => a.indexOf(x) === i
            );
        }
        preference() {
            try {
                return localStorage.getItem(`scale-view:${this.dimension}`);
            } catch {
                return null;
            }
        }
        onDimension() {
            // The app shell stays full screen across dimensions and views.
            if (this.fullscreenTarget() === this.host) this.exitFullscreen();
            this.renderer?.dispose?.();
            this.pause();
            this.audio.stop();
            this.active = false;
            this.items = this.readItems();
            this.itemsFingerprint = this.fingerprint(this.items);
            const initialExponent = ['angle', 'visual-angle'].includes(this.dimension) ? -1 : 0;
            // ?item=Exact%20Name deep-links to an item (first load only).
            const linked = this.linkedItem !== undefined ? null
                : new URLSearchParams(location.search).get('item');
            this.linkedItem ??= linked;
            const linkedIndex = linked ? this.items.findIndex(item => item.name === linked) : -1;
            // Without a link the explorer opens at human scale with nothing selected.
            const human = this.items.findIndex(item => /^human (height|skin area|body volume)$/i.test(item.name));
            this.openLinked = linkedIndex >= 0;
            this.explicitSelection = false;
            this.index = linkedIndex >= 0 ? linkedIndex : human >= 0 ? human : this.items.length
                ? this.items.indexOf(nearest(this.items, initialExponent))
                : 0;
            this.switcher.replaceChildren();
            this.switcher.hidden = !this.config || !this.items.length;
            if (this.config && this.items.length) {
                this.interactiveButton = button(
                    this.switcher,
                    this.config[0],
                    () => AppFeedback.crossfade(() => this.setMode('interactive'))
                );
                this.logButton = button(
                    this.switcher,
                    this.app.isLinearScale() ? 'Scale plot' : 'Logarithmic',
                    () => AppFeedback.crossfade(() => this.setMode('log'))
                );
                // Symbols with short labels; the full names stay in the tooltip and for screen readers.
                const icon = (control, path, label) => {
                    const name = control.textContent;
                    control.title = `${name} (L)`;
                    control.setAttribute('aria-label', name);
                    control.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${path}</svg><span>${label}</span>`;
                };
                icon(this.interactiveButton, '<circle cx="12" cy="12" r="2" /><circle cx="12" cy="12" r="6" /><circle cx="12" cy="12" r="10" />', 'Explore');
                icon(this.logButton, '<path d="M4 4v16h16" /><path d="M7 16l4-5 3 3 5-7" />', 'Chart');
            }
            this.setMode(
                this.config && this.items.length && this.preference() !== 'log'
                    ? 'interactive'
                    : 'log',
                false
            );
        }
        setMode(mode, save = true) {
            const wasActive = this.active;
            if (this.fullscreenTarget() === this.host) this.exitFullscreen();
            this.renderer?.dispose?.();
            this.pause();
            this.audio.stop();
            this.app.hideTooltip();
            this.active =
                mode === 'interactive' &&
                Boolean(this.config) &&
                this.items.length > 0;
            if (save) {
                try {
                    localStorage.setItem(
                        `scale-view:${this.dimension}`,
                        this.active ? 'interactive' : 'log'
                    );
                } catch {}
            }
            document.body.dataset.experience = this.active
                ? 'interactive'
                : 'log';
            document.body.dataset.experienceDimension = this.active ? this.dimension : '';
            this.app.plotContainer.hidden = this.active;
            requestAnimationFrame(() => {
                this.app.overview?.update();
                this.app.checkStickyAxis?.();
                if (!this.active && !this.app.tooltipItem) this.app.showChartPanelPlaceholder?.();
            });
            this.host.hidden = !this.active;
            this.interactiveButton?.setAttribute(
                'aria-pressed',
                String(this.active)
            );
            this.logButton?.setAttribute('aria-pressed', String(!this.active));
            if (this.active) this.mount();
            else {
                // toolbarCleanup also empties the top-bar item slot.
                this.toolbarCleanup?.();
                this.toolbarCleanup = null;
                this.renderer = null;
                if (wasActive) this.app.resizePlot();
            }
        }
        mount() {
            this.toolbarCleanup?.();
            this.host.replaceChildren();
            this.images.clear();
            const toolbar = dom('div', 'experience-toolbar');
            const toolbarMain = dom('div', 'experience-toolbar__main');
            const toolbarActions = dom('div', 'experience-toolbar__actions');
            toolbar.append(toolbarMain, toolbarActions);
            const picker = dom('div', 'experience-picker');
            this.select = dom('select', 'experience-select sr-only');
            this.select.tabIndex = -1;
            this.select.setAttribute('aria-hidden', 'true');
            this.items.forEach((item, index) => {
                const option = dom('option', '', item.name);
                option.value = index;
                this.select.append(option);
            });
            this.select.value = this.index;
            this.pickerToggle = dom('button', 'experience-picker-toggle');
            this.pickerToggle.type = 'button';
            this.pickerToggle.setAttribute('aria-expanded', 'false');
            this.pickerToggle.setAttribute('aria-keyshortcuts', 'Control+k Meta+k');
            this.pickerToggle.title = 'Search items (Ctrl/Cmd+K)';
            this.pickerToggle.setAttribute('aria-controls', 'experience-picker-panel');
            this.pickerCurrent = dom('span', '', this.item.name);
            this.pickerCurrent.setAttribute('aria-live', 'polite');
            this.pickerToggle.setAttribute('aria-label', `Choose item, currently ${this.item.name}`);
            this.pickerToggle.append(this.pickerCurrent, dom('span', 'dimension-browser-toggle__chevron', '▾'));
            this.previous = this.createNavigationButton('previous', 'Previous item', 'M15 5 8 12l7 7');
            this.next = this.createNavigationButton('next', 'Next item', 'M9 5l7 7-7 7');
            this.pickerPanel = dom('div', 'experience-picker-panel');
            this.pickerPanel.id = 'experience-picker-panel';
            this.pickerPanel.hidden = true;
            const search = dom('input', 'experience-picker-search');
            Object.assign(search, { type: 'search', placeholder: 'Search by name, initials or keyword', autocomplete: 'off', spellcheck: false });
            search.setAttribute('aria-label', 'Search items');
            const options = dom('div', 'experience-picker-options');
            this.pickerButtons = this.items.map((item, index) => {
                const option = dom('button', 'experience-picker-option');
                option.type = 'button';
                // Each item's photo thumbnail is its symbol in the list (loaded lazily).
                const path = this.app.getImagePath?.(item.name);
                const thumb = dom('img', 'experience-picker-thumb');
                Object.assign(thumb, { alt: '', loading: 'lazy', decoding: 'async' });
                if (path && !path.startsWith('data:')) {
                    thumb.src = `${path.replace(/^images\//, 'images/thumbs/')}.jpg`;
                    thumb.onerror = () => thumb.classList.add('is-missing');
                } else if (path) thumb.src = path;
                else thumb.classList.add('is-missing');
                option.append(thumb, dom('span', 'experience-picker-name', item.name));
                option.dataset.search = item.name.toLocaleLowerCase();
                option.addEventListener('click', () => {
                    this.focus(index);
                    closePicker();
                });
                options.append(option);
                return option;
            });
            // The list is grouped into scale bands (headers span the grid). A search keeps the
            // bands that still have matches; on a linear scale it lists results best first.
            const grouped = this.app.isLinearScale() || !globalThis.ScaleSearch?.groups ? this.pickerButtons
                : ScaleSearch.groups(this.items, this.dimension).flatMap(group => {
                    const header = dom('div', 'experience-picker-group');
                    const label = dom('span'), range = dom('small');
                    ScaleSearch.writePowers(label, group.label);
                    ScaleSearch.writePowers(range, group.range);
                    header.append(label);
                    if (group.range) header.append(range);
                    return [header, ...group.indices.map(index => this.pickerButtons[index])];
                });
            options.replaceChildren(...grouped);
            this.pickerEmpty = dom('p', 'experience-picker-empty', 'No items match that search.');
            this.pickerEmpty.hidden = true;
            const legend = ScaleStatus.fillLegend(dom('div', 'status-legend'));
            this.pickerPanel.append(search, legend, options, this.pickerEmpty);
            picker.append(this.pickerToggle, this.previous, this.next, this.select, this.pickerPanel);
            toolbarMain.append(picker);
            const closePicker = () => {
                this.pickerPanel.hidden = true;
                this.pickerToggle.classList.remove('is-open');
                this.pickerToggle.setAttribute('aria-expanded', 'false');
                search.value = '';
                this.pickerButtons.forEach(option => { option.hidden = false; option.classList.remove('is-highlighted'); });
                options.append(...grouped);
                globalThis.ScaleSearch?.syncHeaders(options, 'experience-picker-group');
                this.pickerEmpty.hidden = true;
            };
            const openPicker = () => {
                this.pickerPanel.hidden = false;
                this.pickerToggle.classList.add('is-open');
                this.pickerToggle.setAttribute('aria-expanded', 'true');
                search.focus();
                // Levels are set here because a model's arrival can raise them.
                this.pickerButtons.forEach((option, index) => {
                    option.querySelector('.status-meter')?.remove();
                    option.append(ScaleStatus.meter(ScaleStatus.forItem(this.items[index], this.dimension)));
                });
                options.querySelector('.is-active')?.scrollIntoView({ block: 'center' });
            };
            this.pickerToggle.addEventListener('click', () => this.pickerPanel.hidden ? openPicker() : closePicker());
            // Ranked, forgiving search (names, initials, synonyms, then descriptions); the
            // list reorders best match first. Arrow keys move the highlight; Enter selects.
            let highlighted = -1;
            const visibleOptions = () => [...options.children].filter(option => option.matches('.experience-picker-option') && !option.hidden);
            const highlight = index => {
                const list = visibleOptions();
                highlighted = list.length ? (index + list.length) % list.length : -1;
                list.forEach((option, i) => option.classList.toggle('is-highlighted', i === highlighted));
                list[highlighted]?.scrollIntoView({ block: 'nearest' });
            };
            search.addEventListener('input', () => {
                const query = search.value.trim();
                const ranked = globalThis.ScaleSearch ? ScaleSearch.rank(this.items, query) : this.items
                    .map((item, index) => ({ item, index })).filter(({ item }) => item.name.toLocaleLowerCase().includes(query.toLocaleLowerCase()));
                const shown = new Set(ranked.map(result => result.index));
                this.pickerButtons.forEach((option, index) => { option.hidden = !shown.has(index); });
                const bands = grouped !== this.pickerButtons;
                options.append(...(query && !bands ? ranked.map(result => this.pickerButtons[result.index]) : grouped));
                if (bands) ScaleSearch.syncHeaders(options, 'experience-picker-group');
                this.pickerEmpty.hidden = ranked.length !== 0;
                // The best match stays highlighted, wherever its band falls, so Enter picks it.
                highlight(query && ranked.length ? visibleOptions().indexOf(this.pickerButtons[ranked[0].index]) : -1);
            });
            search.addEventListener('keydown', event => {
                if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
                    event.preventDefault();
                    highlight(highlighted + (event.key === 'ArrowDown' ? 1 : -1));
                } else if (event.key === 'Enter') {
                    event.preventDefault();
                    (visibleOptions()[Math.max(0, highlighted)])?.click();
                }
            });
            const info = dom('div', 'experience-info');
            const infoButton = dom('button', 'experience-info__button', 'i');
            infoButton.type = 'button';
            infoButton.setAttribute('aria-label', 'How this visualization works');
            infoButton.setAttribute('aria-expanded', 'false');
            const infoPanel = dom('div', 'experience-info__panel');
            infoPanel.setAttribute('role', 'tooltip');
            infoButton.addEventListener('click', () => {
                const open = info.classList.toggle('is-open');
                infoButton.setAttribute('aria-expanded', String(open));
            });
            info.append(infoButton, infoPanel);
            this.fullscreenButton = dom('button', 'experience-fullscreen-button');
            this.fullscreenButton.type = 'button';
            this.fullscreenButton.title = 'Enter fullscreen';
            this.fullscreenButton.setAttribute('aria-label', 'Enter fullscreen');
            this.fullscreenButton.setAttribute('aria-pressed', 'false');
            this.fullscreenButton.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5" /></svg>';
            this.fullscreenButton.addEventListener('click', () => this.toggleFullscreen());
            this.reset = button(toolbarActions, 'Frame item', () =>
                this.focus(this.index)
            );
            const body = dom('div', 'experience-body');
            const visual = dom('div', 'experience-visual');
            this.stage = svg('svg', {
                viewBox: '0 0 1000 500',
                class: 'experience-stage',
                role: 'group',
                'aria-label': this.config[0]
            });
            this.caption = dom('p', 'experience-caption');
            this.comparison = dom('div', 'experience-comparison');
            this.live = dom('p', 'experience-live');
            this.settings = dom('div', 'experience-settings');
            this.attribution = dom('div', 'experience-attribution');
            infoPanel.append(this.caption, this.attribution);
            infoButton.textContent = '';
            infoButton.title = 'How this visualization works';
            infoButton.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.6v.6M12 17v.5" /></svg>';
            this.panelButton = dom('button', 'experience-panel-button');
            this.panelButton.type = 'button';
            this.panelButton.title = 'Show or hide the description panel (P)';
            this.panelButton.setAttribute('aria-label', 'Description panel');
            this.panelButton.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4" width="18" height="16" /><path d="M9 4v16" /></svg>';
            this.panelButton.addEventListener('click', () => this.togglePanel());
            toolbarMain.prepend(this.panelButton);
            // In the app shell, "how this view works" and model credits join the dimension
            // and unit descriptions in the top bar's info popover, instead of a second "i".
            const viewInfo = document.getElementById('view-info');
            if (viewInfo) {
                viewInfo.replaceChildren(this.caption, this.attribution);
                document.getElementById('view-info-heading').hidden = false;
                // One full-screen button in the top bar serves the explorer and the chart.
                const shared = document.getElementById('fullscreen-toggle');
                if (shared) {
                    this.fullscreenButton = shared;
                    this.updateFullscreenButton(Boolean(this.fullscreenState));
                } else toolbarMain.append(this.fullscreenButton);
            } else toolbarMain.append(info, this.fullscreenButton);
            this.reset.title = 'Center on the selected item (C)';
            this.reset.setAttribute('aria-label', 'Center on the selected item');
            this.reset.classList.add('experience-center-button');
            this.reset.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="6" /><path d="M12 2v5M12 17v5M2 12h5M17 12h5" /></svg>';
            this.stageFrame = dom('div', 'experience-stage-frame');
            this.stageFrame.append(this.stage);
            visual.append(
                this.stageFrame,
                this.comparison,
                this.live,
                this.settings
            );
            this.detail = dom('article', 'experience-detail');
            this.detail.setAttribute('aria-label', 'Selected item description');
            body.append(this.detail, visual);
            // In the app shell the item toolbar lives in the top bar.
            const slot = document.getElementById('app-item-slot');
            if (slot) { slot.replaceChildren(toolbar); this.host.append(body); }
            else this.host.append(toolbar, body);
            this.host.classList.toggle('is-panel-hidden', this.panelHidden());
            const outside = (event) => {
                if (!picker.contains(event.target)) closePicker();
                if (!info.contains(event.target)) {
                    info.classList.remove('is-open');
                    infoButton.setAttribute('aria-expanded', 'false');
                }
            };
            const keydown = (event) => {
                if (this.active && (event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k'
                    && !event.altKey && !event.shiftKey) {
                    event.preventDefault();
                    openPicker();
                    return;
                }
                if (this.handleNavigationKey(event)) return;
                if (event.key !== 'Escape') return;
                if (this.fullscreenState?.fallback) {
                    this.exitFullscreen();
                    return;
                }
                closePicker();
                info.classList.remove('is-open');
                infoButton.setAttribute('aria-expanded', 'false');
                this.pickerToggle.focus();
            };
            document.addEventListener('pointerdown', outside);
            document.addEventListener('keydown', keydown);
            this.openItemSearch = openPicker;
            this.toolbarCleanup = () => {
                document.getElementById('app-item-slot')?.replaceChildren();
                document.getElementById('view-info')?.replaceChildren();
                const heading = document.getElementById('view-info-heading');
                if (heading) heading.hidden = true;
                document.removeEventListener('pointerdown', outside);
                document.removeEventListener('keydown', keydown);
                if (this.fullscreenButton?.id !== 'fullscreen-toggle') this.fullscreenButton = null;
            };
            this.clock.reset();
            this.panelReady = false;
            this.renderer = ScaleRenderers[this.config[1]](this);
            // A linked item opens selected; otherwise radial explorers open unlocked around it.
            if (this.renderer.overview && !this.openLinked && !this.explicitSelection) {
                this.focus(this.index, false);
                this.renderer.overview(this.index);
            } else this.focus(this.index);
            this.openLinked = false;
            // Selections from here on are the visitor's: they bring an auto-hidden panel back.
            this.panelReady = true;
            window.PanelDock?.sync();
        }
        panelHidden() {
            if (window.PanelDock) return window.PanelDock.mode !== 'pinned';
            try { return localStorage.getItem('scale-panel-hidden') === 'true'; } catch { return false; }
        }
        togglePanel(force) {
            // Pinned and auto-hide swap, or a floating card shows and hides (js/panel-dock.js).
            if (window.PanelDock && force === undefined) {
                window.PanelDock.toggle();
                requestAnimationFrame(() => this.renderer?.render(this.clock.time));
                return;
            }
            const hidden = force ?? !this.host.classList.contains('is-panel-hidden');
            this.host.classList.toggle('is-panel-hidden', hidden);
            this.panelButton?.setAttribute('aria-pressed', String(!hidden));
            try { localStorage.setItem('scale-panel-hidden', String(hidden)); } catch {}
            requestAnimationFrame(() => this.renderer?.render(this.clock.time));
        }
        // The app shell goes full screen as a whole, so the top bar (item search and
        // navigation) stays available; without the shell only the explorer does.
        fullscreenTarget() {
            return document.querySelector?.('.app') || this.host;
        }
        toggleFullscreen() {
            if (this.fullscreenState) this.exitFullscreen();
            else this.enterFullscreen();
        }
        handleFullscreenChange() {
            if (document.fullscreenElement === this.fullscreenTarget()) {
                if (this.fullscreenState) {
                    this.fullscreenState.native = true;
                    this.updateFullscreenButton(true);
                }
            } else if (this.fullscreenState?.native) {
                this.restoreFullscreen();
            }
        }
        enterFullscreen() {
            const shell = this.fullscreenTarget() !== this.host;
            if (this.fullscreenState || (!this.active && !shell) || !this.host) return;
            const request = ++this.fullscreenRequest;
            const target = this.fullscreenTarget();
            this.fullscreenState = {
                fallback: false,
                native: false,
                scrollX: window.scrollX,
                scrollY: window.scrollY,
                htmlOverflow: document.documentElement.style.overflow,
                bodyOverflow: document.body.style.overflow
            };
            document.addEventListener('fullscreenchange', this.onFullscreenChange);
            document.documentElement.style.overflow = 'hidden';
            document.body.style.overflow = 'hidden';
            const fallback = () => {
                if (request !== this.fullscreenRequest || !this.fullscreenState || this.fullscreenState.fallback) return;
                if (document.fullscreenElement === target) return;
                this.fullscreenState.fallback = true;
                // The app shell already fills the window; only a bare explorer needs the overlay.
                if (target === this.host) this.host.classList.add('experience-fullscreen-fallback');
                else this.enterWindowFill();
                document.body.classList.add('experience-fullscreen-active');
                this.updateFullscreenButton(true);
                this.renderer?.render(this.clock.time);
            };
            if (typeof target.requestFullscreen !== 'function') {
                fallback();
                return;
            }
            // Embedded browsers can leave the request unanswered, which would look like a dead button.
            setTimeout(fallback, 1000);
            try {
                Promise.resolve(target.requestFullscreen()).then(() => {
                    if (request !== this.fullscreenRequest) {
                        if (document.fullscreenElement === target && typeof document.exitFullscreen === 'function') {
                            try { Promise.resolve(document.exitFullscreen()).catch(() => {}); } catch {}
                        }
                        return;
                    }
                    if (document.fullscreenElement === target) {
                        this.fullscreenState.native = true;
                        this.updateFullscreenButton(true);
                        this.renderer?.render(this.clock.time);
                    } else fallback();
                }).catch(fallback);
            } catch {
                fallback();
            }
        }
        // iPhone browsers refuse full screen for anything but video, so the view takes all of the
        // window instead, and the first time says how to lose the address bar as well.
        enterWindowFill() {
            globalThis.AppBar?.setHidden(true);
            if (globalThis.matchMedia?.('(display-mode: standalone), (display-mode: fullscreen)').matches) return;
            try {
                if (localStorage.getItem('scale-fullscreen-tip')) return;
                localStorage.setItem('scale-fullscreen-tip', '1');
            } catch {}
            globalThis.AppFeedback?.toast('This browser keeps its address bar. Add the site to your Home Screen to remove it.', 'info', 7000);
        }
        exitFullscreen() {
            if (!this.fullscreenState) return;
            const native = this.fullscreenState.native || document.fullscreenElement === this.fullscreenTarget();
            if (native && typeof document.exitFullscreen === 'function') {
                try {
                    Promise.resolve(document.exitFullscreen()).catch(() => {});
                } catch {}
            }
            this.restoreFullscreen();
        }
        restoreFullscreen() {
            const state = this.fullscreenState;
            if (!state) return;
            this.fullscreenRequest++;
            this.fullscreenState = null;
            document.removeEventListener('fullscreenchange', this.onFullscreenChange);
            if (state.fallback && this.fullscreenTarget() !== this.host) globalThis.AppBar?.setHidden(false);
            this.host?.classList.remove('experience-fullscreen-fallback');
            document.body.classList.remove('experience-fullscreen-active');
            document.documentElement.style.overflow = state.htmlOverflow;
            document.body.style.overflow = state.bodyOverflow;
            this.updateFullscreenButton(false);
            window.scrollTo(state.scrollX, state.scrollY);
            if (this.active) this.renderer?.render(this.clock.time);
        }
        updateFullscreenButton(active) {
            if (!this.fullscreenButton) return;
            const label = active ? 'Exit fullscreen' : 'Enter fullscreen';
            this.fullscreenButton.title = label;
            this.fullscreenButton.setAttribute('aria-label', label);
            this.fullscreenButton.setAttribute('aria-pressed', String(active));
            this.fullscreenButton.innerHTML = active
                ? '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5" /></svg>'
                : '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5" /></svg>';
        }
        createNavigationButton(direction, label, path) {
            const control = dom('button', `experience-nav-button experience-nav-button--${direction}`);
            control.type = 'button';
            control.title = label;
            control.setAttribute('aria-label', label);
            control.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="${path}" /></svg>`;
            control.addEventListener('click', () =>
                this.focus(this.index + (direction === 'next' ? 1 : -1))
            );
            return control;
        }
        handleNavigationKey(event) {
            if (!this.active || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return false;
            if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return false;
            if (event.target?.closest?.('input, select, textarea, [contenteditable]:not([contenteditable="false"]), [role="textbox"]')) return false;
            event.preventDefault();
            const nextIndex = this.index + (event.key === 'ArrowRight' ? 1 : -1);
            if (nextIndex >= 0 && nextIndex < this.items.length && nextIndex !== this.index)
                this.focus(nextIndex);
            return true;
        }
        focus(index, frame = true) {
            // frame = true is an explicit choice (click, arrows, search, link); false is the
            // explorer following the camera, which never marks an item as selected.
            this.explicitSelection = Boolean(frame);
            this.noFocus = false;
            this.index = clamp(index, 0, this.items.length - 1);
            // Explicit selections are shareable: keep ?item= in the address bar current.
            if (frame && this.active && this.item) {
                try {
                    const url = new URL(location.href);
                    url.searchParams.set('item', this.item.name);
                    history.replaceState(history.state, '', url);
                } catch {}
            }
            this.select.value = this.index;
            window.PanelDock?.setItem(this.item.name);
            if (frame && this.panelReady) window.PanelDock?.reveal();
            if (this.pickerCurrent) this.pickerCurrent.textContent = this.item.name;
            this.pickerToggle?.setAttribute('aria-label', `Choose item, currently ${this.item.name}`);
            this.pickerButtons?.forEach((option, optionIndex) => {
                option.classList.toggle('is-active', optionIndex === this.index);
                option.setAttribute('aria-current', optionIndex === this.index ? 'true' : 'false');
            });
            this.previous.disabled = this.index === 0;
            this.next.disabled = this.index === this.items.length - 1;
            this.clock.reset();
            // While the camera sweeps through scales the selection changes many times a
            // second; rebuild the side panel once it settles instead of on every change.
            clearTimeout(this.detailTimer);
            if (frame) this.updateDetail();
            else this.detailTimer = setTimeout(() => { if (this.active) this.updateDetail(); }, 160);
            this.updateComparison();
            this.renderer?.focus?.(frame);
            this.renderer?.render(0);
        }
        // Nothing is in view at the camera's scale (for example the empty decades between
        // the Planck length and quarks): show no object description until something is.
        clearFocus(neighbors) {
            // neighbors: { smaller, larger } item indices around the camera's scale.
            const changed = neighbors && (neighbors.smaller !== this.emptyNeighbors?.smaller ||
                neighbors.larger !== this.emptyNeighbors?.larger);
            if (neighbors) this.emptyNeighbors = neighbors;
            if (this.noFocus) {
                if (changed) { clearTimeout(this.detailTimer); this.detailTimer = setTimeout(() => { if (this.active && this.noFocus) this.showEmptyDetail(); }, 160); }
                return;
            }
            this.noFocus = true;
            this.explicitSelection = false;
            if (this.pickerCurrent) this.pickerCurrent.textContent = 'Search items';
            this.pickerToggle?.setAttribute('aria-label', 'Choose item, none in view');
            clearTimeout(this.detailTimer);
            this.detailTimer = setTimeout(() => { if (this.active && this.noFocus) this.showEmptyDetail(); }, 160);
        }
        showEmptyDetail() {
            this.detailImage = null;
            const empty = dom('div', 'experience-detail-empty');
            const { smaller, larger } = this.emptyNeighbors || {};
            const unit = this.app.getCurrentUnitDefinition()?.symbol || '';
            // The nearest object on each side of the empty stretch, one click away.
            const card = (index, direction) => {
                const item = this.items[index];
                if (!item) return null;
                const button = dom('button', `experience-neighbor is-${direction}`);
                button.type = 'button';
                button.title = `${direction === 'smaller' ? 'Zoom in' : 'Zoom out'} to ${item.name}`;
                button.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" /><path d="M15.5 15.5 21 21M7.5 10.5h6${direction === 'smaller' ? 'M10.5 7.5v6' : ''}" /></svg>`;
                // Only an image already known to exist: guessing paths requests missing files.
                const override = this.explorerImages?.[this.dimension]?.[item.name] || this.assets.images?.[this.dimension]?.[item.name];
                const known = override?.src || this.images.get(item);
                const thumb = dom('img', 'experience-neighbor-thumb');
                Object.assign(thumb, { alt: '', decoding: 'async' });
                if (known) thumb.src = known;
                else thumb.classList.add('is-missing');
                const text = dom('span', 'experience-neighbor-text');
                const value = dom('span', 'experience-neighbor-value');
                value.innerHTML = this.app.formatTooltipValueHTML(this.app.formatValueForCurrentUnit(item.value, 2, true), unit);
                text.append(dom('span', 'experience-neighbor-name', item.name), value);
                button.append(thumb, text);
                button.addEventListener('click', () => this.focus(index));
                return button;
            };
            empty.append(dom('h2', '', 'Empty scale'), ...[card(larger, 'larger'), card(smaller, 'smaller')].filter(Boolean));
            this.detail.replaceChildren(empty);
            this.app.typesetMathIfReady?.(empty);
        }
        updateDetail() {
            clearTimeout(this.detailTimer);
            if (this.noFocus) { this.showEmptyDetail(); return; }
            const item = this.item;
            const model = this.modelEntry?.(item);
            const title = dom('h2', '', model?.display_label || item.name);
            const value = dom('div', 'experience-value');
            const photometry = this.dimension === 'brightness' && root.ScaleRenderers.photometry?.(this.item);
            value.innerHTML = this.app.formatTooltipValueHTML(
                photometry && photometry.kind !== 'luminance' ? number(this.item.value) : this.app.formatValueForCurrentUnit(this.item.value, 2, true),
                photometry && photometry.kind !== 'luminance' ? photometry.unit : this.app.getCurrentUnitDefinition()?.symbol || ''
            );
            if (!photometry || photometry.kind === 'luminance')
                this.app.enableUnitConversions(value, this.item.value);
            this.app.typesetMathIfReady(value);
            const prose = dom('div');
            this.app.setRichText(
                prose,
                this.app.buildTooltipDescriptionMarkdown(
                    this.item,
                    this.item.description ||
                        this.item.description_long ||
                        this.item.description_medium ||
                        ''
                )
            );
            const modelNote = model?.note ? dom('section', 'experience-model-note') : null;
            if (modelNote) modelNote.append(dom('h3', '', model.note_heading || 'What this 3D model shows'),
                dom('p', '', model.note));
            const status = dom('div', 'item-status');
            const level = ScaleStatus.forItem(item, this.dimension);
            status.append(ScaleStatus.meter(level), dom('span', '', ScaleStatus.ITEM_LEVELS[level].label));
            // The panel's float and pop-out controls sit at the end of this row (js/panel-dock.js).
            const panelTools = window.PanelDock?.tools();
            if (panelTools) status.append(panelTools);
            this.detail.replaceChildren(title, value, status, ...(modelNote ? [modelNote] : []), prose);
            // A new item rises in, so the change registers; refreshes of the same item stay still.
            if (this.enteredItem !== item) {
                this.enteredItem = item;
                AppFeedback.replay(this.detail, 'is-entering');
            }
            // The panel is rebuilt when the registry arrives or units change: reuse the
            // same image element so it does not reload and push the text down again.
            if (this.detailImage?.item !== item) this.detailImage = this.detailThumbnail(item);
            if (!this.detailImage.missing) this.detail.prepend(this.detailImage.button);
            const sources = dom('div', 'experience-detail-sources');
            const addSource = (label, href) => {
                if (!/^https?:\/\//.test(href || '')) return;
                const link = dom('a', '', label);
                Object.assign(link, { href, target: '_blank', rel: 'noopener noreferrer' });
                sources.append(link);
            };
            addSource('Source', item.source);
            const modelSource = model?.source || model?.basis_url;
            if (modelSource !== item.source)
                addSource(model?.link_label || (model?.procedural ? 'Model basis' : '3D model'), modelSource);
            if (model?.basis_url && model.basis_url !== modelSource && model.basis_url !== item.source)
                addSource('Model basis', model.basis_url);
            for (const source of model?.additional_sources || [])
                addSource(source.label || 'Model source', source.url);
            if (sources.childNodes.length) this.detail.append(sources);
            this.detail.scrollTop = 0;
        }
        detailThumbnail(item) {
            // The button reserves its full height before the image arrives; the image
            // fades in, so nothing below it moves. Only a missing image collapses it.
            const state = { item, missing: this.images.get(item) === '' };
            const button = state.button = dom('button', 'experience-detail-image-button is-loading');
            button.type = 'button';
            button.setAttribute('aria-label', `Open full image of ${item.name}`);
            const thumbnail = dom('img', 'experience-detail-image');
            thumbnail.alt = `${item.name} (illustrative image)`;
            thumbnail.decoding = 'async';
            button.append(thumbnail);
            const collapse = () => { state.missing = true; button.remove(); };
            this.resolveImage(item).then((info) => {
                if (this.detailImage !== state) return;
                const src = typeof info === 'string' ? info : info?.path;
                if (!src) return collapse();
                const fullPath = typeof info === 'string' ? info : info.fullPath || info.path;
                button.onclick = () => this.app.openImageModal(fullPath, item.name);
                thumbnail.onload = () => button.classList.remove('is-loading');
                thumbnail.onerror = collapse;
                thumbnail.src = src;
            });
            return state;
        }
        updateComparison() {
            this.comparison.replaceChildren();
            const items = ['angle', 'visual-angle'].includes(this.dimension)
                ? [this.item]
                : this.pair;
            for (const item of items)
                button(this.comparison, item.name, () =>
                    this.focus(this.items.indexOf(item))
                );
        }
        refresh() {
            if (!this.active) return;
            const items = this.readItems();
            if (this.fingerprint(items) !== this.itemsFingerprint) {
                const id = this.item.id,
                    name = this.item.name;
                this.onDimension();
                if (this.active)
                    this.focus(
                        Math.max(
                            0,
                            this.items.findIndex((i) =>
                                id ? i.id === id : i.name === name
                            )
                        )
                    );
                return;
            }
            this.updateDetail();
            this.updateComparison();
            this.renderer?.render(this.clock.time);
        }
        pause() {
            this.clock.stop();
            if (this.playButton) this.playButton.textContent = 'Play';
        }
        timeControls(defaultExponent) {
            this.playButton = button(this.settings, 'Play', () => {
                if (this.clock.playing) this.pause();
                else {
                    this.clock.start();
                    this.playButton.textContent = 'Pause';
                }
            });
            button(this.settings, 'Restart time', () => {
                this.clock.reset();
                this.renderer.render(0);
            });
            this.timeSlider = new Slider(this.settings, {
                label: 'Time scale',
                min: -3,
                max: 3,
                value: defaultExponent,
                format: (x) =>
                    `${number(10 ** x)} simulated seconds / real second`,
                onChange: (x) => {
                    this.clock.rate = 10 ** x;
                    this.renderer?.render(this.clock.time);
                }
            });
            this.clock.rate = 10 ** defaultExponent;
        }
        zoomControl(order = 1, label = 'Zoom: reference span') {
            return new Slider(this.settings, {
                label,
                step: 'any',
                min: log(this.items[0].value) / order - 1,
                max: log(this.items.at(-1).value) / order + 1,
                value: log(this.item.value) / order,
                format: (x) =>
                    `${number(10 ** x)} ${order === 1 && this.dimension === 'counts' ? 'count' : 'm'}`,
                onChange: (x) => {
                    const index = this.items.indexOf(
                        nearest(this.items, x, order)
                    );
                    if (index !== this.index) this.focus(index, false);
                    this.renderer.render(this.clock.time);
                }
            });
        }
        object(group, item, x, y, width, height, { image = true } = {}) {
            const w = clamp(width, 0, 4000),
                h = clamp(height, 0, 4000);
            const g = svg('g', {
                class: 'experience-object',
                role: 'button',
                tabindex: '0',
                'aria-label': `Focus ${item.name}`
            });
            g.append(
                svg('rect', {
                    x: x - Math.max(44, w) / 2,
                    y: y - h,
                    width: Math.max(44, w),
                    height: Math.max(44, h),
                    fill: 'transparent'
                })
            );
            const focus = () => this.focus(this.items.indexOf(item));
            g.addEventListener('click', focus);
            g.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    focus();
                }
            });
            if (image && w >= 1 && h >= 1) {
                const src = this.image(item);
                if (src)
                    g.append(
                        svg('image', {
                            href: src,
                            x: x - w / 2,
                            y: y - h,
                            width: w,
                            height: h,
                            preserveAspectRatio: 'xMidYMid meet'
                        })
                    );
                else
                    g.append(
                        svg('rect', {
                            x: x - w / 2,
                            y: y - h,
                            width: w,
                            height: h,
                            class: 'shape'
                        })
                    );
            }
            group.append(g);
            return g;
        }
        image(item) {
            const override = this.explorerImages?.[this.dimension]?.[item.name] || this.assets.images?.[this.dimension]?.[item.name];
            if (override?.src) return override.src;
            if (!this.images.has(item)) {
                this.images.set(item, null);
                const dimension = this.dimension;
                this.resolveImage(item)
                    .then((info) => {
                        if (dimension !== this.dimension || !this.active)
                            return;
                        this.images.set(
                            item,
                            typeof info === 'string' ? info : info?.path || ''
                        );
                        this.renderer?.render(this.clock.time);
                    });
            }
            return this.images.get(item);
        }
        async resolveImage(item) {
            const override = this.explorerImages?.[this.dimension]?.[item.name] || this.assets.images?.[this.dimension]?.[item.name];
            if (override?.src) return override.src;
            const path = this.app.getImagePath(item.name);
            return path ? this.app.checkImageExists(path, true) : null;
        }
        label(item, x, y) {
            const text = svg('text', {
                x,
                y,
                'text-anchor': 'middle',
                class: 'object-label'
            });
            // Two short lines keep the two object lanes from overlapping.
            const words = item.name.split(' ');
            let line = '',
                lines = [];
            for (const word of words) {
                if ((line + word).length > 28 && line) {
                    lines.push(line);
                    line = '';
                }
                line += `${word} `;
            }
            lines.push(line.trim());
            lines
                .slice(0, 3)
                .forEach((part, i) =>
                    text.append(svg('tspan', { x, dy: i ? 20 : 0 }, part))
                );
            this.stage.append(text);
        }
        addTooltip(item, parent) {
            parent.querySelector('.experience-tooltip-extra')?.remove();
            const extra = dom('div', 'experience-tooltip-extra');
            if (['angle', 'visual-angle'].includes(this.dimension))
                ScaleRenderers.angleDiagram(extra, Number(item.value));
            if (this.dimension === 'sound-intensity')
                this.audio.controls(extra, item);
            parent.append(extra);
        }
    }
    root.DimensionExperiences = DimensionExperiences;
})(globalThis);
