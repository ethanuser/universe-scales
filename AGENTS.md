# Agent Handoff Guide

## 2026-12-05 Compressed web copies of the models (Claude)

- GitHub Pages serves GLBs at roughly 100-500 KB/s, so a view's ~8 neighbouring models took 9-20 s each.
  `scripts/compress_web_models.mjs` writes a copy of every registered GLB to
  `content/visualizations/models-web/` (gltf-transform 4.5.1: textures resized to at most 2048 px and
  WebP q88, geometry quantized and `EXT_meshopt_compression`). 265 sources: 179.1 MB, served 56.1 MB.
  Six small or already-dense models keep no copy (null in the manifest); a copy must save 10%.
- The sources in `content/visualizations/models/` and `models.json` are unchanged; the sources stay
  decoder-free for their builders, `fetch_model_assets.py --verify`, the geometry audits and the Python
  tests (which also compare registry entries to handoff entries exactly, so copies are not recorded
  there). `content/visualizations/models-web.json` maps each source path to
  `{ src, bytes, sha256, source_sha256 }`. `models.js` joins a copy to its entry only while
  `source_sha256` equals the entry's `sha256`, so a rebuilt model whose copy was not refreshed falls
  back to its source. After changing a GLB run `node scripts/compress_web_models.mjs` (only stale copies
  are rebuilt; `--check` lists them).
- `GLTFLoader` gets the vendored three r180 `MeshoptDecoder` (`js/vendor/three/addons/libs/`).
- Load order: `queueSource` still runs four loads, but the focused item's model (`ModelStage.focus`, called
  from spatial.js and motion.js `render`, and `ModelPreview.show`) goes to the front of the queue and may
  start in a fifth slot.
- Checked: all 259 copies render beside their sources with the same bounds (within 8e-5 of the extent)
  and a mean pixel difference of at most 3.8/255; transmission (wine bottle, housefly), skins, the
  animated shuttle and the point clouds survive. `tests/web-models.test.cjs` checks the copies' hashes.

## 2026-12-05 Depth look for the radial explorers (Claude)

- Owner's chosen default for Length, Area and Volume (`js/experiences/depth-lab.js`): mild lens (camera 700
  viewBox units back instead of 8000), studio light (low fill, warm key, cool rim, room environment at 0.3,
  Neutral tone mapping), CSS drop shadows on the model canvas and stage SVG. No parallax, focus ring or haze.
- `?depth` adds a lab panel (lens flat/mild/wide, parallax, light, shadows, focus ring, haze, and a
  hold-to-compare with the old flat look). Choices persist in `localStorage.depthLab` only with the flag.
- Models keep their front on the label plane; the body recedes behind it, so the eye position must be passed to
  the placement (`this.eyeX`/`eyeY` in models.js `draw`). The eye stays at screen center (pans move the layout).
- Options > 3D quality (`scale-quality`) now also drives the size explorers: Low renders at 1x with no
  shadows, High holds full resolution, Auto keeps the dynamic resolution and hides shadows while it is lowered
  (`scale-quality-reduced` class).

## Owner TODO: scientific rigor and descriptions (open)

The main remaining work, in the owner's words:

- Make the site more scientifically grounded and accurate.
- Redo most of the descriptions: they are not always the most interpretable and could be better
  linked and sourced. Each description should be nearly as good as a Wikipedia article in rigor,
  linking and sourcing, but much more concise, relevant to the dimension it is in and easy to
  understand, with links for the technical jargon so readers can read up on it.
- Redo many of the images.

See also `DESCRIPTION_STYLE_GUIDE.md`.

## 2026-11-27 scientific source pass (Codex)

- First checkpoint: 1,989/2,390 -> 2,036/2,345 displayed drafts; 44 of 63 dimensions
  have no displayed stubs. This is not owner review. Weak or redundant legacy benchmarks
  taken off-display remain in the authoring data. See `handoff/draft-1127a/REPORT.md`.
- Absorbed Dose names the absorbing tissue or medium; Entropy distinguishes a signed system
  change from the chart's magnitude; Intensity uses received or emitted flux with a named
  surface; Pressure names the vacuum, ambient, or model reference. Precision separates
  bias, tolerance, stability, sensitivity, and expanded uncertainty.
- Artemis I has a separately credited NASA launch photo and broadcast audio alongside a named
  acoustic station's measured pressure; the audio is not the station recording. The source
  pass also adds verified image pairs for egg-white lysozyme and four Intensity anchors.
- Second checkpoint: 2,048/2,347 displayed drafts and 45/63 dimensions without stubs.
  Added nine historical prevalence plaques, two atlas-backed cell counts, a circular-orbit
  jerk reference and the NIRCam field angle; audited 18 Acceleration, 11 Counts and ten
  Speed entries. See `handoff/draft-1127b/REPORT.md`.
- Third checkpoint: 12 Area, eight Brightness, nine Force, seven retained Frequency and
  eleven Young's Modulus examples were revised. `audit_content.py --source-triage`
  reports source metadata gaps without changing editorial status. See `handoff/draft-1127c/REPORT.md`.

## 2026-11-26 third scientific description pass (Codex)

- Displayed drafts: 1,893/2,406 -> 1,988/2,390. Attention, Friction Coefficient,
  Physiological Density and Torque now have no displayed stubs. No owner reviews.
  `handoff/draft-1126c/REPORT.md` links the value ledgers, sources and remaining issues.
- All Physiological Density examples use the official 2023 World Bank API numerator and
  arable hectares; five old duplicate rows remain off display to preserve existing IDs.
  Micromorts uses historical cohort rates with named exposure denominators.
- Attention hides 14 former reach-times-runtime or unbounded scenarios, retaining all
  raw records. New measured watch-time anchors and named capacity ceilings do not claim
  focus. No models changed.

## 2026-11-26 follow-up scientific description pass across 19 dimensions (Codex)

- Coverage rose from 1,759/2,409 to 1,893/2,406 displayed drafts; 33 of 63 dimensions
  now have no displayed stubs. These are not owner reviews. See `handoff/draft-1126b/REPORT.md`
  for the dimension ledger, scoped rebuilds and unresolved plaques.
- Corrected Flow Rate gauge locations, molten-metal reference temperatures, white-dwarf and
  neutron-star density proxies, genome reference storage, Jerk specification limits and
  spin-down-derived stellar fields. Kept the existing IDs and hid five displayed duplicates;
  two previously unselected Information records now appear without displacing existing entries.
- Reused three appropriate image pairs under revised names; do not reuse Sirius B or generic
  magnetar art as photos of different catalog stars. No 3D models changed.

## 2026-11-26 scientific description pass across eight dimensions (Codex)

- Catalog drafts rose from 1,591/2,406 to 1,759/2,409. Every displayed item in Counts, Frequency,
  Hardness, Information Rate, Mass, Strain, Temperature and Thermal Conductivity has a draft.
  These are not owner reviews. Hardness still mixes test methods and has unsupported values;
  the dimension now warns against using it as a quantitative material ranking.
- Corrected the cosmic baryon and relic-particle counts, the present-horizon matter mass and
  Andromeda/Milky Way estimates, the ALICE effective-temperature proxy, and PCIe 6.0 x16
  one-direction flit capacity. Authoring sources remain separate from generated exports.
- Mass and Information Rate retain their old displays plus newly sourced observations. Seven
  unsupported Strain examples and duplicate generic Aerogel are hidden, not deleted. Reused
  existing original/thumbnail pairs for four planets and the two renamed Counts items. No GLBs
  changed. See `handoff/bulk-1126/REPORT.md` for the value and coverage ledger.

## 2026-11-26 Area and Volume plaques; two Volume models (Codex)

- Revised 13 Area and 14 Volume plaques. Area is 47/47 drafted and Volume is 56/57. Ten primary
  source links replaced Wikipedia. All catalog IDs, names, values and counts are unchanged. NYC
  keeps its rounded 2010 Census land area, not the slightly smaller 2020 figure.
- Golf ball uses Innerscene's CC0 42.67 mm model, with dimples in the normal map. It shows the
  catalog's smooth minimum-diameter envelope, not a measured displacement.
- The Mediterranean uses a 1.05 MB closed ETOPO1 water mesh in Equal Earth, no depth exaggeration.
  Seed a connected basin from the NOAA depth samples after gating the outlets, rather than clipping
  the seabed with generalized named polygons. Raw mesh 3.8271 million km3, uniformly reduced by
  1.05% in length to match the separate 3.708 million km3 benchmark. No Marine Regions geometry.
- Added originals and thumbnails for both models and the USGS Toutle River photograph. St. Helens
  and Everest remain photo-only; neither a view of modern terrain nor the Length block measures
  the Volume observation. Dinkinesh is still photo-only pending compatible shape-data terms.
- Browser lab checked Markdown-backed entries, both GLBs, their rotations, and the ruler at desktop
  and phone widths. See `handoff/area-volume-1126/REPORT.md` for source and verification details.

## 2026-12-05 item evidence: citations and the Σ bar (Claude)

- Descriptions can cite inline: `[^n]` markers in the body and `facts.citations` /
  `facts.derivation` in the front matter (format in `content/descriptions/README.md`). The item
  panel and the chart's pinned or docked tooltip render the prose with numbered citation links; a
  citation opens its source (tier, publisher and year linked, locator, title, quote or figure)
  under its sentence by splitting the paragraph there, and the paragraph rejoins once it closes.
  A bar under the prose opens one fold at a time: Σ derivation, Sources (citations, or the item's
  source and trace, plus model credits) and Assumptions. Folds ease open by grid rows. This
  replaces the panel's "How It Was Estimated" section and its row of source links; the chart's
  hover tooltip shows the prose alone. Code: `js/item-evidence.js`; styles in css/experiences.css.
- Pop-out window: clicks on citations and the bar are forwarded to the page's panel
  (`ItemEvidence.setOpen`), which the window mirrors (`data-open` is in the mirror's filter).
- The model note's heading carries its Basis link on the same line.
- Example: Jet Flight (per passenger) in Energy has three citations and a two-line derivation.
  The ICCT ones were checked against the PDF (2026-12-05): Table 6 on PDF page 21 (printed 14)
  gives U.S. domestic 2019 at 96 g CO2/RPK, and the conversion factors on PDF page 6 (printed iv)
  say "1 kilogram of jet fuel consumed = 3.16 kilograms of carbon dioxide emissions". The IPCC
  44.1 MJ/kg is still only as the trace recorded it: ipcc-nggip.iges.or.jp answers 403 to
  automated requests. ICCT also answers 403 to WebFetch but serves plain curl. Fact-sheet jobs
  should expect such refusals and must not disguise their client to get past them.
- Adjacent citations ("...fuel.[^2][^3]") split together after the run, open sources stack in
  the order opened, and the paragraph rejoins only once all of them have closed.
- The card's header, edges and dock preview move into the fullscreen element on
  `fullscreenchange`, so the header shows in real fullscreen. A docked card has no Float button (drag it off the
  edge to float it); Pop out stays.
- Later the same day: every fold is a full-width, lightly shaded box (no side rule), tinted by its
  kind (`data-kind`, CSS var `--ev`): derivation violet, sources blue, assumptions amber, model
  teal. The bar buttons take the same color. "What this 3D model shows" is no longer at the top of
  the panel but a fourth bar button (box icon) whose fold holds the note, the model's sources
  (credit, license, basis, reference), its processing steps, and two nested folds that load on
  first open: Source notes (`processing.provenance` markdown) and Code (`processing.script` or
  `generator`, shown with its command and line count). Opening any fold scrolls the panel just
  enough to show it (`reveal` in item-evidence.js).
- Values (number and unit together) are drawn as LaTeX everywhere, as in the unit selector:
  `js/unit-math.js` (`UnitMath`) typesets each TeX string once off screen (cache of 600) and clones
  it into `.unit-math` placeholders (`quantity`/`html` plus `hydrate`). `numberLatex` turns every
  notation into TeX: `×10<sup>n</sup>` to `\times 10^{n}`, `6.12e+9` to `6.12\mathrm{e}{+}9` (sign
  kept tight), `27,000` to `27{,}000`, words to `\text{}`. Requests made in one task share one
  MathJax pass, and a closed other-units list is typeset only when opened. The scale bar uses
  `UnitMath.show`: typesetting every zoom frame's value made zooming lag, so its leading digits
  are plain text in MathJax's font (`.unit-math-num`, MJXTEX) and only the rest (×10ⁿ part and
  unit) is typeset and cached. Square and cube sides (`\sqrt{}` / `\sqrt[3]{}`) are typeset
  whole, throttled to one every 150 ms, keeping the last value meanwhile. `markProse` wraps a number and the unit
  after it in description prose and folds (it skips links, quotes, code and pending `$...$` math,
  and symbols that are also words: in, A, a, at, T). script.js reaches it as `globalThis.UnitMath`
  so the vm tests keep the plain HTML path.
- Shaded boxes and the other-units list run edge to edge in the card: the card's side padding is
  the CSS variable `--detail-pad-x` (px, vw and rem only, never ch or em, since it resolves inside
  boxes with a smaller font), and the boxes take `margin-inline: -pad` with the same padding
  inside, so their text stays in line with the prose. The chart's details panel does the same.
  The fold (not the box inside it) takes the negative margin: the fold's inner wrapper has
  overflow hidden for the slide, and clipped a widened box back to the text column, which
  bounding-rect checks do not show. Check such layouts with a screenshot.
- Bar buttons toggle independently; a box opened later moves below the open ones (`data-group`
  'bar'). Open boxes are touching bands, each headed by its icon and name, tinted translucently
  from the kind colour over a thin layer of the card colour; links in a box take its colour. While one is open the card drops its bottom
  padding (CSS `:has`), so the shading reaches the bottom. The model box lists credits one per
  line and opens Notes and Code from labelled chips. Scale bar label is 18px.
- Powers notation keeps trailing zeros (1.80×10⁷, three figures; 9.999e7 carries to 1.00×10⁸).
  Letters after a number (M, K, B in Words) are typeset upright, and the scale bar rounds Words to
  three figures. The scale bar's digits sit in a right-aligned slot as wide as "8.88", so the unit
  holds still from 1.22 to 122.
- The pop-out window rebuilds one style element from the page's runtime style sheets each time it
  shows, because MathJax adds its glyph rules through the CSSOM, not as text.
- Length pilot (five smallest items: Planck length, quark radius limit, weak force range, tau
  Compton wavelength, proton radius) ran the rewrite pipeline end to end: Codex fact sheets with
  citations and derivations, Gemini (agy) prose then a shortening edit pass and a claim review,
  Claude interactives. Everything is in `handoff/pilot-length-5/`; `assemble.py` writes
  `content/descriptions/length/<slug>.md`, refusing a prose marker with no citation or a "·", "•"
  or "—", then `rebuild_dimension length` merges the facts. New facts fields: `interactive`,
  `interactive_sources`, `assumptions`, `measurements` (see content/descriptions/README.md).
  Figures live in `js/interactives/length-pilot.js` on the helpers in `js/item-interactives.js`;
  `controller.updateDetail` inserts one between the prose and the bar. Long derivation lines
  scroll sideways inside their box (MathJax CHTML does not wrap).
- Figure and image style (owner, 2026-12-05): item images should be professional photographs or
  artworks with little or no text, never text cards; the ten pilot-era images are text cards and
  need replacing. Interactives follow the site theme and the Nature figure guide (neutral ground in
  the card's ink, grey axes, two muted accents for the quantities that matter, every element
  labelled in place, short caption). Planck length is done: an original labelled zoom diagram, atom to
  nucleus to proton to a Planck-length span (the owner tried a text-free glass-sphere render and
  chose the labelled diagram) (scripts/build_planck_length_image.py; credits in
  images/credits/length.json). The owner rejected a space-time foam illustration (a different idea
  from the length) and a portrait of Max Planck: an item image should show the physical thing, and
  for a scale with no object, where it sits among real objects and a log-log graph of wavelength against
  horizon radius. The other four pilot figures keep the old dark panel through a CSS
  `:not([data-interactive='planck-probe'])` block until they are redrawn the same way; remove the
  block when the last one is done.
- Lay-reader rewrite of Planck length (owner, 2026-12-05): the prose explains in plain words and
  leads into the figure, which sits inside the prose (`[^figure]` paragraph) and uses only the
  words the text has introduced; every number in the figure is MathJax (`math()` for changing
  values via UnitMath.show, `tex()` placeholders for fixed labels, `sciTex`). The derivation is
  worked steps (`{say, tex, cite}`) rendered as a numbered list, equations in display style,
  broken onto `aligned` rows so nothing scrolls sideways. Prose stays HTML text with inline math,
  not all-LaTeX (links, citation chips, wrapping and screen readers depend on it). This prose
  was written by Claude, not the Gemini step; the other pilot items still need the same pass.
- Planck second pass (owner, 2026-12-05): the figure is no longer a shaded box but sits in the
  prose; its labels are HTML over the SVG so they keep the card's type size; the two dots on the
  number line are the controls (drag, or arrow keys) and it plays one sweep the first time it is
  seen (once per page view, not with reduced motion). Superscripts inside the boxes open the
  Sources box at their source. Model notes are Markdown with inline math, and the prose unit pass
  now typesets "1.6e-35 m" as 1.6 × 10⁻³⁵ m. The units list starts with every digit and the
  standard and relative uncertainty when facts.uncertainty is set (script.js fullDecimal).
- Number format everywhere (owner, 2026-12-05): figures and prose format numbers through
  `app.formatQuantity(value, unit, precision)` (returns html/tex/plain in the current notation),
  and descriptions write quantities as `[[value unit]]` tokens (`app.formatProseQuantities`; the
  chart tooltip gets the plain text). Notation changes rebuild the card, so everything follows.
  UnitMath now waits for MathJax instead of caching a blank when asked before MathJax loaded
  (that is why figure ticks showed "10^-50"). The Planck figure has a play/pause button beside
  the drag hint (Lucide play/pause/rotate-ccw added to scripts/vendor_icons.py).
- Evidence boxes remember and return (owner, 2026-12-05): which bar boxes are open is saved in
  localStorage 'evidence-open' and restored for every item (ItemEvidence.restoreOpen, called by
  the controller). After a superscript jumps to Sources, a sticky Back button (.evidence-back)
  scrolls back and flashes the superscript; it leaves once used or once that spot is in view.
  Visited external links in the detail panel are purple (--link-visited, theme-aware).
- Boxes, enlarged image, centre (owner, 2026-12-05): evidence boxes are unshaded, a hairline
  rule over the coloured heading (no tint). The image modal lives at the page root (so the panel
  header no longer draws over it), checks the server before showing a full image (a replaced
  image kept its cached old copy), and shows a caption from images/credits/<dimension>.json:
  title, author, licence link and a source icon. In the radial explorer the smallest item (the
  Planck length) sits exactly at the centre (journey.js radialPlacement).
- Links in the description (owner, 2026-12-05): every link in the card, its boxes and figure
  sources is blue (--accent-color), purple once visited, through one rule at the end of
  experiences.css. Figure sources sit centred under the figure: a library icon, then each work's
  name with its year quieter beside it.
- Description parts as headers (owner, 2026-12-05): the derivation / assumptions / 3D model /
  sources button bar is gone. Each part is a neutral header (icon, name, chevron) over its box,
  all open by default, sources last; closed ones are remembered (localStorage 'evidence-closed').
  Adjacent superscripts get a comma (1,6). The uncertainty rows carry a superscript to
  facts.uncertainty.cite.
- Citations open in place everywhere (owner, 2026-12-05): superscripts in the prose, in the
  derivation / assumptions / model boxes and in figures open their source right under the line
  (ItemEvidence.linkCitations, `nested` inside boxes and figures). A run like 1,6 stays together
  when split; the opened source shows its number as a chip that closes it, with a rule below.
  Figure sources (facts.interactive_sources) are numbered after the citations, listed in
  Sources, and shown as superscripts on the part named by `for:` (data-cite-for in the figure).
  The Planck figure plays and loops while in view; a reader's pause, drag or key holds it.
- Citation numbers (owner, 2026-12-05): citation `figure:` lines use `[[value unit]]` tokens too,
  typeset by MathJax in the Options number format. Tokens keep every written figure and a
  concise uncertainty (`[[1.616255(18)e-35 m]]`). Under Prefixes a simple unit takes the prefix
  (beyond yocto/yotta the rest is a power of ten); a compound unit (`m^3 kg^-1 s^-2`, `m/s`,
  `J s`) keeps its unit and writes the number in powers of ten (formatQuantity, `exact`).

## 2026-12-04 description panel modes (Claude)

- `js/panel-dock.js` and `css/panel-dock.css` (rebuilt 2026-12-05): the description is one card
  over the view, never a grid column. It is docked against the left or right edge (`mode` 'auto':
  the same card with the same header, flush against its side from the toolbar or top to the
  bottom, with no border on the window side, its width the panel resizer on its inner edge) or floating where it was left ('float'),
  or popped out ('window'). There is no separate side-panel look any more. Pin is a
  flag, not a mode (`scale-panel-pinned`, default off): unpinned, the card hides when the explorer
  lets go of the item (a docked card slides to its side over 520 ms, a floating one fades);
  pinned, it stays until closed. Any explicit selection opens it; closing (its X or P) keeps
  where it is. The card is solid, with no glass or blur (owner, 2026-12-06; the Glass/Solid
  setting was removed).
  The old Pinned mode migrates to a pinned docked card. Keys: `scale-panel-mode`,
  `scale-panel-side`, `scale-panel-pinned`, `scale-panel-card`. The chart
  keeps its docked details panel only for a pinned docked card. Phones keep their sheet.
- Framing a selection (`freeFrame` in js/experiences/spatial.js): at the moment an item is
  selected, the explorer takes the largest part of the stage left free by the toolbar (if shown)
  and the card (`PanelDock.frameRect()`, where it will be once shown), sizes the item to 55% of
  that space's smaller side and centres it there (`frameShift`, pixels, applied in `panAt` while
  the selection holds). It is not re-done when the card or toolbar later moves.
- A docked, open card moves the whole view's centre (where zooming converges) to the middle of
  the space beside it: `viewShift` in `navigation()` eases there and back (quick in, slower out)
  and is applied only to what is drawn (`drawnPan`, exported as `radialPan`); the stored pans stay
  raw. A selection's `frameShift` is measured from that centre (`viewShiftTarget`).
- Zooming in more than 0.15 decade from a panned view (which heads back to the shared centre)
  lets the selection go, so an unpinned card hides, as zooming out half a decade already did.
- An open docked card changing side glides straight across (`left`, 480 ms), with the scale bar
  and view centre following. The stage grid is one column with no transition in every card mode
  (a transitioning second column briefly collapsed the stage and flashed white on a side
  switch); in Window mode the detail element stays in the DOM but absolute and hidden.
- The scale bar and camera slider move out of the card's way on the card's own timing: the
  theme `--motion` when it opens, 520 ms when it closes, 480 ms while `is-panel-moving` (a side
  switch, set by `setSide` for 500 ms).
- A selection's glide (`glidePan`) folds any change in the view centre into its start point and
  sets `viewShift` at once, so an item picked while the docked card is hidden zooms on one
  straight path to its spot beside the card instead of sliding sideways first.
- The controller asks `PanelDock` for `is-panel-hidden` (every mode but Pinned drops the grid
  column) and reveals the panel only for selections made after the explorer opens
  (`panelReady`). The chart view uses its docked panel when Pinned and its floating tooltip
  otherwise, on either side. Tests: `tests/panel-dock.test.cjs`.
- Window mode (`panel.html`, `js/panel-window.js`): the page opens a popup and pushes the panel's
  HTML, item name and theme into it through `PanelWindow.show` on every change (MutationObserver);
  the popup's arrows click the page's Previous/Next, and closing it returns to the last mode.
  Window is never stored, so a reload starts docked. The in-app preview browser opens popups in
  the same tab, so test it in a real browser or with an iframe standing in for `window.open`.
- A docked panel's content starts below the toolbar while it is shown and rises when it hides.
- Window mode: Options > Card > Pop-out chooses On top (Document Picture-in-Picture in Chrome
  and Edge: no address bar, always on top, but the browser caps its size and no page can raise
  that) or Any size (the plain pop-up panel.html, resizable without limit); key
  `scale-panel-window` ('pip' or 'popup'). Other browsers always get the pop-up; both are built
  by `PanelWindowSetup` in js/panel-window.js. No header bar: one small floating button in the top
  corner takes the card back into the page (P); the arrow keys still step items (owner did not
  want arrow buttons there). It gets the page's styled tooltips
  (`window.AppTooltips.install(doc)` from js/app-shell.js), centres the same 75ch column as the
  card, keeps the image the phone layout drops below 700 px, and is mirrored on a microtask
  (animation frames pause while the page is covered), including the units list's `hidden`.
  Closing it leaves the card closed where it was. The in-app preview has no real pop-ups; test
  with an iframe of panel.html set up via `PanelWindowSetup(frame.contentWindow, window)` and
  `window.open` stubbed to return it (and `documentPictureInPicture` removed).
- The card has no grip (its header drags), resizes from every edge and corner, and may sit at the
  window's edges. Dragging docks it to a side when the pointer reaches that side, or when the card
  is already against it and the pointer pushes 24 px further (`PUSH` in js/panel-dock.js). `--panel-card-top` eases a card under the toolbar down below it while the toolbar
  shows. Wide cards and windows centre a 75ch column by side padding. An open auto-hide panel moves
  the scale bar (left side) or camera slider (right side) out from under it.
- Card controls live in the card's header, docked or floating: Pin, then Move to the other side and
  Float (docked) or Dock (floating, icon showing the side), Pop out and Close. The header drags:
  pull a docked card off to float it, drop a floating one on a window side to dock it; a double
  click swaps the two. `PanelDock.tools()` and `closer()` now return null. The card is square in
  both modes (owner, 2026-12-05; rounded corners also let square ones show through the blur while
  it faded). A drag ends on any release: the bar's pointerup, a window-level pointerup or cancel,
  lost capture, window blur, or a move with no button down, since a release at or past the window
  edge (where docking happens) often never reached the bar. The edge tabs are gone. The chart view keeps its own toolbar
  panel button. Tooltips are short (one to three words, key in brackets); keep new ones that way.
- Units list (`formatValueInUnit`): each value stays in its listed unit. In SI notation it shows
  plain digits from 0.001 to under a million and scientific notation otherwise, never a prefix
  (which had turned kilometers into "1.39 Gm" and miles into "kmi").
- Tab cannot scroll the explorer away: `.app-main` around a spatial explorer is `overflow: clip`,
  and hidden chart tooltips are `visibility: hidden` so their links take no focus.
- The scale bar's scroller (and a typed size) zooms about the middle of the view: it releases the
  selection's lock as a pan would (`releaseLock`), keeping the item selected. Clicking outside the
  size field or Escape cancels it and leaves nothing focused.
- Interface icons are Lucide (ISC), kept in `js/icons.js` and generated by
  `scripts/vendor_icons.py` (edit its NAMES, then run it; `--check` in CI-style checks). JS uses
  `window.Icons.svg(name)`; static HTML marks each icon `data-lucide="name"` and the script
  refreshes it. Shapes are rewritten as `<path>` so existing icon CSS (written for paths) styles
  them. The logo, notation glyph and dimension symbols stay hand-drawn.
- Card dragging follows the pointer one move per frame with every card, header and edge
  transition off (`is-panel-dragging`), starts from the card's drawn top (`shownRect`), stops at the
  toolbar while it shows (`cardFloor`), and docks only when the pointer reaches a window side (6 px).
- The status row (with the panel's tools and meter) does not rise in with a new item, so its icons
  stay still. The value's other units open in place: `enableUnitConversions` adds a chevron to the
  value and a `.unit-list` under it (value and unit name in two columns); a click toggles it and
  the open state (`scale-units-open`) carries over to every item, in the panel and chart tooltip.
  The pop-out window forwards clicks on the value to the page. The hover popover is gone.
- Scale bar (`js/experiences/spatial.js`, `.experience-scalebar` in `css/experiences.css`): bottom
  right with no box, only a halo (drop-shadow in `--journey-label-halo`, ink `--journey-ink`), a fixed 160 px open-top bracket (the owner prefers it to a solid
  bar) with the length it spans to three significant figures over it. The bracket is also the
  scroller: the zoom range input fills it, so the whole range lies across it, a small accent stub
  (the thumb) marks the camera, and dragging or clicking along it moves there. Round 1, 2, 5 bars,
  a landmark track, drag-to-zoom on the bar and a separate scroller were tried and dropped on
  2026-12-05. The + and − zoom buttons are gone everywhere (`.experience-zoom-buttons` hidden).
  Clicking the label (or Enter or Space on it) opens a field: type a size such as `5 km`, `3e8 m`,
  `2 ly` or `1 mm`, with any unit symbol or name and SI prefixes (`parseSize`); Enter zooms so
  the bar spans it, a bad entry shakes, Escape cancels. Areas and volumes take the area or volume.
  The label is the app's sans (Inter) with tabular figures, so digits are monospaced while letters
  keep their shapes (owner found a monospace font plain). The number keeps a 3.4 ch right-aligned
  slot (1.23, 12.3, 103 all fit), the unit follows after a space (the rest span is
  `white-space: pre`, since an inline block drops a leading space), and the label is centred.
- A hidden toolbar comes back with a click in the top 8 px of the window (not on hover); controls
  sitting there keep their clicks.
- Icon motion (`css/icon-motion.css`): each Lucide icon has a hover hint (mouse only) and, where a
  click changes something, a click motion. `js/icons.js` marks a control `.is-clicked` for 700 ms
  from the press itself (pointerdown; keyboard clicks too), so the motion never lags; while it is
  set, icons skip their hover easing (one motion per click). The pin has no hover or click motion,
  only its tilt as it pins (owner found it too busy); rules key on `svg[data-lucide="name"]` and pick parts by their order in the icon (paths
  carry `pathLength="1"` for draw-ins). Reduced motion stills it. Flipped icons (toolbar handle) use the `rotate` property so hover transforms compose with the flip.
- Top bar is an overlay (`.app-bar` fixed; `--app-bar-height` is always its height): spatial
  explorers run under it, the chart and other views and the docked panel start below it, so
  hiding or showing it never resizes or moves anything. A hidden bar comes back only when the
  mouse rests on the window's top 4 px for 300 ms (or via its tab, B, or Tab focus), and once back
  it stays until the next zoom gesture instead of leaving when the mouse moves away.

## 2026-12-04 fifth Codex round merged (Claude; 11 Codex jobs)

- Every displayed item is now at least a Draft: 2,388 of 2,399 -> 2,401 of 2,401. Drafts finished
  cell-count, scoville, jerk, current (railgun stub hidden, NSTX 1 MA added), precision and volume.
  Audits: Length (Challenger Deep, Deimos, LHC, F ring and Sgr A* values plus three unit
  conversions; model `reference_size` values follow), Mass (17 values, Wikipedia sources
  replaced), Energy and Information Rate. `new-item-images-1130` added image pairs for the 63
  items that had none (24 credited, 39 CC0 diagrams). Details per job in `handoff/<job-id>/`.
- Everest's volume is now Steven Fry's 79 km³ above a 5,170 m base (`draft-volume-1202`). The
  older model branch that redefined it as rock above 8,000 m (0.83 km³) was dropped; any new
  Everest model must enclose the 79 km³ footprint.
- Held back: `codex/draft-speed-1203` (30 Speed drafts, six value changes) overlaps uncommitted
  Speed race-world work in 32 description files. Reconcile it after that work is committed.
- Removed the October and November manual Codex worktrees (area2, rigor1, rigor2, deepsky3d,
  earth3d4, terrain3d2, retry3d, upgrade3d, length3d3, volume3d) and their `briefs/`, `logs/` and
  run scripts; all of their work had already landed. The pacer is the only Codex runner now.

## 2026-11-30 fourth Codex round merged (Claude; 19 Codex jobs)

- Drafted 2,048 -> 2,388 of 2,399 (the owner's own 2026-11-26/27 commits had already drafted much
  of the catalog). Drafts: angle, charge, flops, odor-concentration, population-density,
  historical-time, specific-heat, agricultural-density, correlation, event-rate, jerk,
  absorbed-dose, disease-rarity. Audits: energy, costs, information-rate, Length
  (`audit-length-1123`) and the first Length primary-sources batch (`length-sources-1-1123`:
  29 Wikipedia measurement sources replaced, five values corrected, cone model recalibrated to
  its outer segment). Where the two Length jobs disagreed (small protein, T4, Mimivirus, cone
  cell) the primary-sources job's value won. Details per job in `handoff/<job-id>/`.
- Spin explorer (`spin-models-1123`, `build_spin_models.py`, `tests/spin-models.test.mjs`): new
  dimensioned models for both hard-drive platters, the ultracentrifuge rotor, the W&H dental
  turbine, the London Eye, the car wheel and the fastest pulsar, NASA axial tilts for Earth,
  Jupiter and Saturn, and slow-motion labels. Its PSR J0437−4715 "Pulsar" model was dropped:
  the owner's commits define Pulsar as PSR B1509−58 (41.9 rad/s), so it falls back to the
  existing beam diagram. Rebuild a B1509−58 model with `build_spin_models.py` if wanted.
- Renamed items (correlation, absorbed-dose, flops) keep their old images, copied by observation
  id. Items added by jobs have no image yet; `handoff/codex-queue/jobs/05-new-item-images.md`
  asks Codex for sourced images or CC0 diagrams.

## 2026-11-23 third Codex round merged (Claude; 3 Codex jobs) and terrain blocks

- Drafts for torque (watch and toothbrush values use patent figures), probability (two gap
  benchmarks, seven labels matched to their populations) and roughness (28 values updated, Coarse
  sandpaper added, duplicate Human skin record deprecated). Drafted 1,468 -> 1,564 of 2,406.
- Lake Baikal and Mauna Kea are now cut-away blocks (`build_length_relief.py`): the front face runs
  through the deepest sounding or the summit, with earth-coloured walls, translucent water and a
  height or depth guide. Mauna Kea's guide runs 10,211 m from the sampled summit to the block
  base. Notes in their source files; `tests/test_length_relief.py` shares the cut rule.

## 2026-11-23 second Codex pacer round merged (Claude; 12 Codex jobs)

- Drafted items 1,210 -> 1,468 of 2,400. Drafts: concentration, magnetic-field, visual-angle,
  sound-frequency, viscosity, angular-velocity, salinity, sound-intensity. Details per job in
  `handoff/<job-id>/`.
- `audit-length-1121`: 83 Length plaques revised, 90 source links, six values, 11 image pairs,
  Halley and Sedna orbit models rebuilt (the Sun label no longer bakes "Sun, marker"). It notes
  Wikipedia is still the main measurement source for 87 Developed Length entries.
- New model: Putative Giant Arc from Lopez et al. absorbers (`build_giant_arc_model.py`).
- Codex declined, again, to model Paedophryne, Bumblebee Bat, Bee Hummingbird (MorphoSource
  scans are noncommercial), Meganeura, Mammoth Cave and the Magellanic Stream. These and the
  other declined items are in `skipModelItems` in `handoff/codex-queue/config.json` so the
  generator stops reassigning them.
- Torque's draft job failed three times on 2026-11-21 because the Mac was offline; the pacer now
  backs off 30 minutes on connection failures without counting an attempt.

## 2026-11-20 first Codex pacer round merged (Claude; 23 Codex jobs)

- Merged on `codex/merge-1120`. Each job's details: `handoff/<job-id>/REPORT.md` and
  `AGENTS_ENTRY.md`. Drafted items 744 -> 1,210 of 2,382; Length models 237 -> 247 of 258.
- **Drafts** (30 stubs each, sourced plaques, value corrections listed in each report, some gap
  items added): counts, frequency, information, information-rate, mass, temperature, volume,
  surface-tension, current, density, friction-coefficient, moment-of-inertia, scoville, flow-rate.
  Scoville now keeps sweet bell pepper at 0 SHU: `plot.js`/`script.js` draw zero values as a
  selectable off-axis label on log scales, and the picker has a "No heat" band.
- **Audits**: Length (the 21 photo-only items' plaques and sources, 15 image pairs), Duration
  (60 observations, 41 CC0 diagrams), Energy (56 plaques, `build_energy_images.py`).
- **Models** (each with a `scripts/build_*.py`, a source note and a test): Titan Beetle (155 mm
  published male) and Queen Alexandra's Birdwing (`build_specimen_insect_models.py`), Wandering
  Albatross and Giant Pacific Octopus (`build_animal_span_models.py`), Lake Baikal and Mauna Kea
  from ETOPO 2022 (`build_length_relief.py`), Hunga Tonga plume top and Danyang-Kunshan alignment
  from OSM (`build_hunga_plume.py`, `build_danyang_bridge.py`), the GOES-16 megaflash and the
  Planck BAO sound horizon at 147.09 Mpc (`build_length_measurement_models.py`). Still photo-only
  by choice (no honest geometry): Dust Mite, Cat Flea, Paedophryne, Bumblebee Bat, Bee
  Hummingbird, Meganeura, Giant Siphonophore, Dinkinesh, Mammoth Cave, Magellanic Stream,
  Putative Giant Arc.
- **Merge rules used**: where `audit-length` and a model job edited the same Length item, the
  model job's item (value, source, plaque, overrides) won for items it modeled, so values match
  geometry; otherwise the audit won. `models.json` entries were merged by id. Shared exports were
  rebuilt with `rebuild_dimension` for all 17 touched dimensions. Node 285 pass, Python 185 run
  with one skip, dataset verifier, asset verify, status and version checks pass.
- **Known**: Baikal and Mauna Kea are true-scale terrain about 17x wider than the listed
  depth/height (model lab flags them); Mauna Kea reads as a flat tile at that scale. Codex's
  sandbox cannot launch Chromium, so model jobs cannot run the model lab; check renders at merge.
- **Held back**: `codex/models-volume-1118-mount-everest-envelo` redefines the Everest envelope as
  rock above 8,000 m (1e13 m3 -> 0.83 km3); needs the owner's decision.

## 2026-11-18 Codex pacer (Claude)

- `scripts/codex_pacer.mjs` runs unattended Codex jobs so this project uses 75% of the weekly
  Codex limit. The launchd agent `~/Library/LaunchAgents/com.ethan.codex-pacer.plist` runs
  `tick` hourly and at login, so a Mac that was off catches up. Commands: `status`, `tick [--dry]`,
  `next`, `merged <id>`, `drop <id>`, `retry <id>`. Pause with `touch ~/.codex-pacer/PAUSE`.
- Pace: the weekly % comes from Codex's rollout logs (`~/.codex/sessions`, read incrementally;
  some files exceed 500 MB). This project's share is the weekly % times its weighted token share.
  Starts a job when behind 75% x (elapsed week / 0.9); two at once when more than 12 points behind;
  never above 85% total (97% in the last 24 h) or 80% of the 5-hour limit. Settings:
  `handoff/codex-queue/config.json`.
- Jobs: hand-written briefs in `handoff/codex-queue/jobs/*.md` (front matter `id`, `kind`,
  `effort`, `claims`) run first; otherwise jobs are generated: 60% `draft` (30 Stub items of the
  dimension with most stubs), 30% `model` (photo-only items), 10% `audit` (rigor pass on a drafted
  dimension). Every prompt starts with `handoff/codex-queue/RULES.md`. Codex may build models from
  scratch, but each needs a saved deterministic generator and a source note.
- Each job runs in `../universe-scales-codex/<id>` on `codex/<id>` from `design-polish`. Codex's
  sandbox keeps `.git` read-only, so the wrapper commits after a clean exit. Interrupted jobs
  retry in the same worktree (3 attempts). Logs: `~/.codex-pacer/logs/<id>/`.
- Review: check the diff, `handoff/<id>/REPORT.md` and tests; merge on the owner's OK; fold
  `handoff/<id>/AGENTS_ENTRY.md` in here; when shared exports (sqlite, jsonl) conflict, take the
  base and rerun `rebuild_dimension` for each merged dimension; then `codex_pacer.mjs merged <id>`
  so the dimension can be queued again; it also removes the job's worktree (the branch stays).
- Review workflow: `git worktree add -b codex/merge-<date> ../universe-scales-codex/_merge
  design-polish`, then `scripts/codex_merge/merge.sh ../universe-scales-codex/_merge <ids...>`
  (drafts, then audits, then model jobs). Where an audit and a model job both edited a Length item
  the model job built, run `scripts/codex_merge/take_items.py <model-job> "Item"` in the worktree
  so the value matches the geometry. Rebuild every touched dimension, `build_status.cjs`,
  `bump_versions.py`, run the Checks and `model_lab.cjs audit`/`sheet` (Codex cannot run Chromium),
  then fast-forward `design-polish`. `codex_pacer.mjs burst [hours] [jobs]` runs several jobs at
  once regardless of pace, for a fresh 5-hour window.

## 2026-11-18 Volume display corrections (Codex)

- Both pools draw only the water surface over the opaque liner, not five coincident submerged
  faces. Olympic floor lines meet their crossbars without overlap. Depth and capacity are unchanged.
- `Bathtub` is the sole selectable canonical entry. `Bathtub volume` remains a non-display raw
  observation; `register_volume3d.mjs` now registers only the canonical name.
- The can and bottle use exterior dimensions (122.22 x 66 mm and about 298 x 75 mm) rather than
  making the tallest side equal to the cube root of fill capacity. Human Body reuses the textured
  Length scan at 1.7 m. The 70 L reference is not the measured volume of the scan.
- The salt grain keeps its equal-volume halite cube, without fake hopper rings; the Area face
  shares that asset. The CC0 PRI halite upload `f4ad6bcfbf7c4f88829c68273197175c` is a multi-grain
  aggregate, not a substitute for the grain. HeLa now has a single translucent, outward-wound
  shell and illustrative nucleus. Zenodo 4590903 cuts through the cell at both ends; the Janelia
  HeLa ECS masks examined did not establish a complete cell. Do not treat either as a whole-cell scan.
- Only Volume was rebuilt; the other 54 observations are unchanged. New regressions check pool
  faces and actual GLB dimensions. The eight affected items rendered at desktop and phone widths.

## 2026-11-18 scientific descriptions and Tahoe bathymetry (Codex)

- Recovered the USGS DDS-55 numeric Lake Tahoe grid at the original
  `pacmaps/exports/lt_bathy.e00.gz` link. It reports bed elevations, not depths;
  the 1998 survey used a 1,899 m water level. The uncompressed E00 format pads
  **every** raster row to a multiple of five values. The SHA-pinned builder and
  parser regression are `scripts/build_tahoe_bathymetry.py` and
  `tests/test_tahoe_bathymetry.py`.
- Volume now has a compact surveyed Tahoe water shell (36,044 triangles,
  1.08 MB) and depth-map JPEG/thumbnail. No invented shallow data or vertical
  exaggeration. The mesh encloses 154.44 km³ before uniform normalization to the
  historical 151 km³ catalog estimate; the survey and estimate are separate
  sources. Method and rebuild: `content/visualizations/models/sources/usgs-lake-tahoe-volume.md`.
  Volume is 54/55. Everest remains photo-only: define the envelope's footprint
  and base before claiming a source-backed volume; do not stretch the Length block.
- Rewrote nine dimension-specific plaques (Tahoe Area and Volume, oceans, Moon,
  Earth, Jupiter, Saturn, Sun, Betelgeuse). Replaced six Volume Wikipedia sources
  with USGS, NASA and the ocean-volume paper. Only Area/Volume exports were
  rebuilt. Display item IDs, counts and numeric values are unchanged.
- Browser lab verified the rendered Tahoe model, normalized enclosed volume and
  selected-unit ruler at desktop and mobile widths. Node: 280 pass; Python:
  176 run, one existing skip. Scoped dataset verification, geometry asset audit,
  completeness/version checks and reproducible GLB hash pass.

## Versioning

The site uses `0.y.z` while it is under development (the old "1.3" is 0.1.3): `y` for a release
with new features, `z` for fixes. Set it in `index.html` (About dialog) and `CITATION.cff`
together. 0.2.0 is the app-shell redesign merged to main on 2026-10-30. Save 1.0.0 for when the
TODO above is done.

## 2026-11-12 second follow-up: Area models, empty scales, toolbar, pinch (Claude)

- **Area explorer shows 3D models.** `spatial.js` `areaModel()`: an Area item without an equal-area map
  uses a model whose registry entry matches `area` (maps win). `scripts/register_area_reuse.mjs [--check]`
  reuses Length models with `area_semantics`: `cross_section` (drawn diameter 2 sqrt(A/pi): DNA helix seen
  end-on, SARS-CoV-2, Local Group, Virgo), `square` (salt cube face-on) and `true_size` (red blood cell,
  sand grain, human skin). Proton, hydrogen atom and water cross-sections are `proceduralModels.area`.
  Influenza (arloopa, CC BY) is a new true-size model. Notes: `sources/area-reuse.md`. Area is 47/47.
- **Manhattan and Rhode Island** are back as land-only outlines: `scripts/prepare_land_outlines.py`
  (Census cb_2024 counties minus TIGER/Line AREAWATER; needs shapely and pyshp, which the repo venv
  lacks). Manhattan encloses 58.5 km2 (Census land 58.7). Rhode Island 2,748 km2 (2,678): the Census
  server refused Providence County's water file, so its reservoirs remain; rerun to pick it up.
- **Volume:** the oil tanker (factorydottcat, CC BY) is drawn at a 245 m Aframax length. Lake Tahoe
  (no reachable bathymetry) and the Everest envelope (the Length block holds far less than the
  order-of-magnitude 1e13 m3) stay photos. Volume is 53/55.
- **Empty scales**: the detail panel lists the nearest smaller and larger item as buttons
  (`clearFocus(neighbors)`; lab `empty-scale`). Thumbnails only use images already known to exist.
- **Toolbar**: a hidden bar peeks back while the mouse rests over its area and hides again on leaving.
  After it is shown, wheel input only re-hides it after a 220 ms pause (a new gesture), so momentum
  does not hide it right after B. Lab `toolbar` dispatches 16 ms wheel streams (Playwright's wheel is
  too slow under software rendering).
- **Trackpad pinch (Ctrl+wheel) direction is reversed** at the owner's request; touch pinch is unchanged.
- **Containment**: in `radialPlacement`, objects within 1/8 of a container's size are placed first, largest
  first (keeping their size-order angle), may give up the clear center, and must fit with their label box
  inside 0.47 of the container's size. JADES-GS-z14-0 now sits at the center of the universe's cutaway.
  Collision neighbors are objects within 60x in size both ways; without the upper bound, the big objects
  placed first displaced every smaller one. Objects over 12x the stage are not drawn (non-containers).
- **Pan return is one-way** (`settlePan` in `spatial.js`): once a manual pan has eased back to the center it
  is forgotten, and reversing the zoom partway keeps the current view. Lab `pan-return` reproduces the old
  snap-back with the fix disabled.
- The toolbar momentum guard lifts only after a pause followed by growing wheel deltas, or 700 ms of
  silence: model loading can stall momentum events for 300-400 ms.
- The universe container fades from 0.75x to 1.6x the stage's smaller side.

## 2026-11-12 follow-up: real terrain, layout culling, universe container (Claude)

- **Culling uses the shown area.** The stage viewBox is a fixed 1000x500 (560x500 narrow) letterboxed
  with `meet`, so wide or tall windows show more than the viewBox. `viewport()` in `spatial.js` now returns
  `bounds` (the shown area); `radialLayout` and the in-view test cull against it. Objects no longer pop in
  ~10% inside the edge. Tall stages (shown height/width > 1.15) get a `tall<ratio>` placement that spreads
  the ring vertically (`ScaleJourney.radialAspect`).
- **Container.** `presentation.container` on the observable universe (Length and Volume) puts the largest
  item at the origin so every smaller object sits inside its cutaway; `ModelStage.setFade` dissolves it from
  1.2x to 3.5x the stage's smaller side, and it stops drawing once the cutaway covers the stage.
  `remove_nodes` drops its observer marker and guide circles there. (Fade range later narrowed; see above.)
- **No middle dots in names.** Dotted `display_label`s were dropped (generators fixed); baked GLB labels with
  `·` render as commas (`models.js`); `tests/display-names.test.cjs` guards names.
- **Real terrain** from CMPLab (Sketchfab `secad`, CC BY, ALOS AW3D30 + Esri imagery):
  `scripts/build_sketchfab_terrain.py` for Angel Falls, Victoria Falls (replacing the measured
  illustrations) and Mount Thor (new). The uploads state no scale or exaggeration; each is fitted to Mapzen
  tiles (r 0.98-0.996, recorded and re-checked per build), rebuilt in metres unexaggerated, cropped,
  resampled to ~55k triangles. Stage the originals to `/private/tmp/us-sketchfab-terrain` first (see the
  script docstring). The Esri imagery derivation is the author's; flag it if licensing is tightened.
- **Honeybee** is now ETAIN's winged CT-based scan (`sketchfab-etain-honeybee`, not AI), replacing
  `bio3d2-honeybee`. **Titanosaur Cast** uses soysascha's life-size Patagotitan replica (a fleshed
  restoration, not the skeleton). **Contiguous US Longest Distance** is a computed great circle inside
  Natural Earth's outline (4,417 km; listed 4,509 km on the ruler), `build_route_models.py usgc`.
- Rejected: Hawaii DEM (no seafloor, so no Mauna Kea base), the albatross photogrammetry scene (broken),
  dust mites (cartoons), Meganeura uploads (unclear provenance), Mapzen at Lake Baikal (no lakebed).
- `sketchfab_models.py audit` stops at `sketchfab-statue-of-liberty-monument`: its author name changed on
  Sketchfab (external; not fixed). The streaming lab's photo-only sample is now Longest Lightning Flash.
- Length coverage 237/258 (was 234): Mount Thor, Titanosaur Cast and the US great circle are new.

## 2026-11-12 model completion round and dataset audit (Claude; Codex `rigor1`, `area2`)

- **Dataset audit (Codex `rigor1`, applied uncommitted)**: 21 sourced value corrections across
  Length/Area/Volume (Betelgeuse 764 solar radii in both dimensions; Virgo, Oort, Orion, Local
  Group and Milky Way Volume/Area made consistent with Length; SARS-CoV-2 91 nm envelope; salt is a
  0.5 mm canning-salt grain; ISO A5 and ID-1 card areas; Census land areas for Texas and Rhode
  Island) and five text fixes. Report, worksheet and scope verifier: `handoff/rigor1/`. Branch
  `codex/rigor1` holds the same change as two commits. Unresolved: water molecule, E. coli and
  human cell volume definitions; Solar System and Astronomical Unit prose (owner decisions).
- **Area diagrams (Codex `area2`, applied uncommitted)**: nine plan-view PNGs built from their
  standards by `scripts/build_area_diagrams.py` (ISO 216 A4/A5, ISO/IEC 7810 card, iPhone 16 Plus
  drawing, a 2.5 x 5 m bay, ITF tennis, FIBA basketball, NFL and IFAB fields); the alpha footprint
  equals the listed area. `area-maps.js` now keeps an entry's own width/height and uses the sphere
  rectangle only for planet maps. Laptop screen and postage stamp were added after `rigor2`
  named a device and an issue. Claude added "Observable universe boundary area" as WMAP's
  9-year ILC microwave sky unfolded in the planets' Equal Earth frame (`build_cmb_area_map.py
  [--check]`, merged by `register_area_maps.cjs` from `handoff/area-cmb/entries.json`), and
  plan-view disks for "Milky Way stellar disk area" (NASA/JPL PIA10748 cut to the 50,000 ly radius,
  scaled as in `build_milky_way_model.py`) and "Solar system disk to Neptune" (JPL orbits to scale)
  via `build_disk_area_maps.py [--check]` and `handoff/area-disks/entries.json`. NASA's
  Photojournal moved: images are now under `assets.science.nasa.gov/content/dam/science/psd/photojournal/`.
  Two more outlines, added by hand to `handoff/area-gis/entries.json` and pinned in
  `area-sources/manifest.json`: Paris (commune 75056 from geo.api.gouv.fr, Etalab licence, 105.1 km2)
  and Central Park (NYC Parks property M010 from NYC Open Data, 3.39 km2). `prepare_area_gis.py`
  regenerates both files from its own config and would drop them: add them there before rerunning it.
  The Texas note now says it is calibrated to Census land area, matching the rigor1 value. Rebuild with `build_area_diagrams.py`, then
  `node scripts/register_area_maps.cjs [--check]`.
- **Definitions (Codex `rigor2`, applied uncommitted)**: named, sourced representatives for the laptop
  screen (Dell Latitude 5420, 309.4 x 173.95 mm), postage stamp (2007 USPS American Flag, 21.336 x
  25.146 mm with perforations), water molecule volume (bulk liquid per molecule at 20 C), E. coli
  (BW25113 in M9 glucose, 1.4 x 3.0 um spherocylinder), human cell (HeLa mean 3,700 um^3) and
  influenza (120 nm). Report: `handoff/rigor2/`; branch `codex/rigor2` builds on `codex/rigor1`.
  Claude then added the laptop and stamp diagrams (`build_area_diagrams.py`; the flag artwork is not
  reproduced), the E. coli capsule and an equal-volume HeLa sphere (`build_volume_models.py`).
  `tests/test_volume_models.py` fails if a catalog value moves away from its built model.
- **Coverage**: Length 234/258 modeled (was 218), Volume 52/55 (was 29), Area 33/47 (was 17). Run
  `node scripts/model_lab.cjs coverage --gap 1 --json` and `audit`; Volume coverage is the
  registry's `matches.volume` plus `proceduralModels.volume`.
- **Volume models built from stated dimensions** (`scripts/build_volume_models.py --register`,
  CC0): room 4 x 3 x 2.5 m, classroom 10 x 6 x 2.5, apartment 8 x 6 x 2.5 and 10 x 8 x 2.5,
  two-storey house 2 x 10 x 8 x 2.5, backyard pool 8 x 4 x 1.25, Olympic pool 50 x 25 x 2
  (World Aquatics), an 80 um halite cube, a 5 mm falling raindrop (Pruppacher & Beard axis ratio,
  flattened base, enclosed volume exact) and Earth's oceans as one sphere. The shown air or water
  equals the listed value; `reference_size` = V^(1/3) in model units. Large flat models (pools) must
  face the camera side-on (yaw 0) and look down (pitch 45-60): models wider than their slot reach
  toward the eye and clip.
- **Volume reuse**: `register_volume_reuse.mjs` adds the measured Great Pyramid (closed mesh,
  scaled under 0.1%) and spheres of the listed volume for Orion Nebula, Local Group and observable
  universe (`measure_fraction` x (pi/6)^(1/3)). `proceduralModels` in `procedural-models.js`
  replaces the Length-only `proceduralLength` lookup in `models.js`; Volume reuses the hydrogen
  Bohr sphere (exact), the NIST water molecule (equivalent span) and the Oort cloud (sphere).
  The proton charge sphere (exact, procedural) and the Milky Way disk at true scale
  (`trueScale` in `register_volume_reuse.mjs`; alone in its size range) were added later. Still
  photo-only in Volume: E. coli and human cell (undefined shapes), oil tanker, Lake Tahoe (the USGS
  bathymetry page is gone) and the Everest envelope (need real geometry).
- **New Length models** (`build_measured_models.py` / `register_measured_models.py`): LHC ring
  (26,659 m with the four experiments and the length unrolled), spider silk (3 um, cut to show
  fibrils), Vivian hailstone (from NWS diameter, girth and weight), the 1 nm nanotube gate (13,0),
  Virgo Cluster distance (16.5 Mpc, Mei et al. 2007), the Hubble radius (c/H0, H0 = 68), the Lituya
  Bay spur with its 524 m trimline (Miller 1960) and the Fermi bubbles (25,000 ly each way, about
  20,000 ly wide; Su et al. 2010). Betelgeuse, Virgo Supercluster and Oort Cloud volumes are mapped
  as spheres now that the audit made their values agree with Length. Also JADES-GS-z14-0 (comoving
  33.8 Gly, checked by integrating Planck 2018), Porphyrion (7 Mpc jets), Andromeda's gas halo
  (1.3 Mly, Project AMIGA), the Milky Way bar (Wegg et al. 2015) and Typhoon Tip (2,220 km, JTWC).
  Routes from OpenStreetMap via `build_route_models.py`: the Trans-Siberian (relation 2128634, 4,172
  ways summing 9,273 km against 9,289; simplified to ~1 km with `simplify_deg`) and the Channel
  Tunnel's two running tunnels (50.41 km against 50.46, drawn in plan on the surface). Overpass is
  often at capacity; retry `overpass-api.de` later. The Danyang-Kunshan bridge is not findable there.
- **Scale references follow the catalog**: where a model's `reference_size` encodes the old listed
  value in model units, a value change silently rescales it. After `rigor1`, the Milky Way map
  (30.660 kpc), Local Group (3,066.0 kpc) and Orion Nebula (24.0 ly) references were updated, and
  `register_volume_reuse.mjs` re-run so the Volume spheres copy them. Check this after any value edit.
- Explorer labels (radial and Counts) keep their size proportional to the object but are capped so
  a long name is never wider than 90% of the stage (`spatial.js`, the `fontSize` lines).
- `model_lab.cjs streaming` needs a photo-only Length item; it now uses Contiguous US Longest
  Distance (the Trans-Siberian has a model). Change it again if that item gets one.
- **Replaced Codex terrain**: Angel Falls and Victoria Falls DEM tiles showed neither cliff nor
  water; measured illustrations replace them (979 m with the 807 m plunge; 1,708 m curtain, 80-108 m
  drop). Their configs are retired in `build_terrain3d_models.py`.
- **Fixes**: A4 paper turned and lit so it is visible; Pleiades stars no longer conserve brightness
  like gas (rebuilt from the VizieR mirror, `vizier.cfa.harvard.edu`; the main host was down);
  Kola labels lose their middle dots; an item opened by link now frames large models
  (`navigationControl.target()` instead of the current zoom).
- **Declined**: the best open honeybee replacement (animalica on Sketchfab) is AI-generated
  (Tripo), so the micro-CT scan stays until the owner decides. No suitable CC models were found
  for the other photo-only animals. Hoover Dam (Codex's authored schematic) is unchanged: canyon
  walls would hide its section or triple its width.
- Remaining audit flags are the documented exceptions plus the pyramid's declared width and the
  DVD/Blu-ray track diagrams (pitch-calibrated, several tracks wide).

## 2026-10-31 toolbar hiding, phone fixes and full screen (Claude)

- **Toolbar**: `.app-bar` hides while zooming and returns from `#app-bar-handle` (tap, drag or the `B` key). The block is "Hide and show the top bar" in `js/app-shell.js`, and Options has a Hide or Keep choice stored as `scale-bar-auto`. Zoom means wheel or pinch on a spatial stage, the zoom buttons, the camera slider, `+` and `-`, and only Ctrl or Command with the wheel on the chart, where a plain wheel scrolls.
- **Layout rules for the bar**: never leave a resting `transform` on `.app-bar`, because it would capture the `position: fixed` menus inside it. `is-bar-hidden` slides it and `is-bar-collapsed` removes it from the layout. The stage resizes once: `.app-main` moves by half the bar height with a Web Animation, so the scene does not jump and the canvas does not resize every frame. Anything that needs the bar reveals it through the capture listeners on the bar or `revealBar()`. Other code uses `globalThis.AppBar.setHidden()`.
- **`--app-bar-height` is now live**: the shell publishes the measured height, and 0 while collapsed. `--app-bar-rest` is the CSS resting height. Use `--app-bar-rest` for the bar's own size and `--app-bar-height` to position things under it.
- **Full screen**: iPhone Safari has no element Fullscreen API, and embedded browsers can leave a request unanswered, so `enterFullscreen` falls back at once or after 1 second. For the app shell the fallback (`enterWindowFill`) hides the bar and the description panel and shows a one-time toast. `manifest.webmanifest` and `icons/` make the site installable, which is the only way to lose the iPhone address bar.
- **Segmented controls**: the `.segment-thumb` is the only thing that paints the selection. Do not give a selected button its own background. Hover styles belong in `@media (hover: hover)` and must exclude the selected state, because hover sticks after a tap on touch screens. The thumb is a `<span>`, so rules for labels must say `button span`.
- **Phones**: the unit selector shows only the symbol when closed and opens as a sheet below the bar. The unit menu marks the current unit with the same tint as the item picker.
- **Tests**: `node scripts/model_lab.cjs mobile` now taps the handle before using toolbar buttons, since the pinch step hides the bar. Real iPhone Safari has not been tested: Xcode is not set up on this machine, so all phone checks ran in Chromium emulation.

## 2026-10-30 explorer scroll performance (Claude)

Measured with a scripted wheel sweep at 1728x1000, DPR 2, on an Apple M4. In order of impact:

- Any visible `transmission` material makes three.js render the whole scene twice. A housefly 17 px
  wide took the 1 mm to 1 m band from 69 draw calls to 138 and 34% slow frames. `cheapenMaterials`
  (models.js) converts transmission to plain transparency when a model loads, and sets
  `forceSinglePass` on transparent materials so double-sided meshes do not draw twice. Do not add
  transmission back to a model.
- Rebuilding text nodes every frame was most of the layout work. Item names now live in a separate
  SVG layer (`.experience-label-layer`) and only their transform and opacity change. They are in
  the stage frame, not the stage, so query `stageFrame` for them. Keep
  `text-rendering: geometricPrecision`, or scaling re-shapes the text.
- `ModelStage.pick` runs every frame for hover and forced a layout: it now caches the canvas rect
  (`canvasRect`, cleared when the canvas resizes). `resolveLabelCollisions` works out boxes without
  measuring. Do not read layout during a render.
- `adaptResolution` bounced up and down every 12 frames, and each `setSize` stalls. It now only
  lowers resolution during motion, at most every 1.5 s, and restores it after 400 ms of stillness.
- `viewport()` sets `viewBox` only when it changes.

## 2026-10-30 interaction feedback (Claude, branch `design-polish`)

- `js/feedback.js` (`AppFeedback`): `toast`, `progress` (line under the top bar, used by
  `setDimension`), `confirm` (result on the button itself), `busy`, `segmented` (sliding highlight;
  used by the view switch, editor tabs and `.app-choice`), `ripple` (where an object was picked),
  `replay` (restart a one-shot CSS animation), `crossfade` (View Transitions; `main` fades the
  content under a live top bar, `root` fades the page for a theme change). Use these instead of
  `alert()`; editor.js no longer calls it. Every animation needs a reason: it reports a change.
- Editor: Save is disabled until something changes; `editor-saved`, `editor-invalid` and
  `editor-reset` are document events from editor.js. Fields have error and warning states
  (`checkFields`). Closing with unsaved edits warns that they were discarded.
- Explorer: names and annotation text stay fully visible at any size and shrink with the object
  (annotations stop below `MIN_ANNOTATED_PX`, where they are under a pixel). Marker rings still
  fade. The zoom buttons disable at their limits and the slider nudges when a zoom is refused.
- `--danger`, `--success` and `--warning` are for meaning only. In dark mode floating surfaces use
  the lighter `--bg-elevated`. Six type sizes: `--text-xs` to `--text-2xl` (24px at most).

## 2026-10-30 design tokens, completeness levels, proportional labels (Claude, branch `design-polish`)

- Design system: the tokens at the top of `css/app.css` (`--space-*`, `--radius-*`, `--text-*`,
  `--shadow-*`, `--motion*`, the neutral ramp and accent) are the only values to use. Spacing in
  app.css sits on a 4px grid and type on the `--text-*` scale. The old
  `* { border-radius: 0 !important }` reset is gone: floating surfaces and cards use
  `--radius-lg`, controls `--radius-md` or `--radius-sm`, and surfaces touching the window edge stay
  square; slider tracks and thumbs stay square. White text sits on `--accent-solid`, not
  `--accent-color`, which is lighter in dark mode. Text passes WCAG AA in both themes.
- Completeness (`js/item-status.js`): four levels shown as a bar meter. Items: Stub, Draft (200+
  character description and a web source), Developed (Draft with a 3D model), Reviewed
  (`owner_reviewed: true`, set by nobody yet; check the export keeps the field when first used).
  Dimensions: Stub, In progress, Complete (100+ items, 90% past Stub), Reviewed. The data's
  `review_status: accepted` is a pipeline flag, not a review. `content/dimension_status.json` is
  generated by `node scripts/build_status.cjs` (`--check`, also run in the tests).
- Dimension browser: explorers have a colored icon and a target mark (`ScaleExplorers`, the
  controller registry); a frozen search bar and legend sit above the list.
- Explorer names are exactly `LABEL_EM` of the object's size at every zoom, with no pixel clamps,
  and `labelFader` in spatial.js fades colliding names over
  0.22 s; `resolveLabelCollisions` does the same for model annotations and never hides names.
  Annotations are `LABEL_PER_PIXEL` of the drawn model.
- Chart: with the docked panel, hovering an item pins it, like a click, and updates the selector.
- `makeResizer` (app-shell): drag handles for the description panel, Options drawer and editor
  list; widths are CSS variables saved in localStorage; double-click resets.
- Band headers stay while searching (`ScaleSearch.syncHeaders`); the best match is highlighted.
- Tooltips linger 220 ms and show the full text of anything cut off by an ellipsis. Help left the
  top bar: it is `?` or Options.

## 2026-10-30 editor bulk selection, sliders, frozen headers, 0.2.0 merge (Claude)

- Item list: rows are `.data-editor__nav-row` (checkbox plus button). Plain click opens one item
  and clears the selection; checkboxes, Cmd/Ctrl-click and Shift-click (range) fill `checked`, a
  set of card keys; band headers have a checkbox too. Any selection swaps the detail for the bulk
  pane (`.data-editor.is-bulk`): Multiply values and Set source URL write into the cards (saved by
  Save all changes), model adjustments are relative and apply at once, Delete uses
  `editor.deleteCards(cards)`, which removes cards directly so unsaved edits elsewhere survive.
- `adjuster()` in app-shell: a `step="any"` range plus a number field. `wheelSlide` eases toward
  the wheel target; it only acts if the wheel gesture began on that slider (`wheelOrigin`, set by
  scroll latching), so a page scroll crossing a slider keeps scrolling the page.
- Editor textareas auto-size (`fitText`). Section actions and the open item's header are sticky.
- `ScaleSearch.power` makes `10⁵` strings and `ScaleSearch.writePowers` renders them with real
  `<sup>`, since Unicode superscripts are uneven in Inter. `ScaleModels.baseEntry(dimension, name)`
  is the one model lookup for the preview, the model panel and bulk adjustments.
- app.css starts with `* { border-radius: 0 !important }`: any rounded control needs its own
  `border-radius: ... !important`. `.data-editor input:not(...)` is also strong, so style special
  inputs with higher specificity (checkboxes use `#data-editor-dialog input...`).

## 2026-10-30 full-page data editor, scale bands, options choices (Claude)

- Data editor is a full page (`#data-editor-dialog`, default tab Items). app-shell builds a
  sidebar (`.data-editor__nav`: filter, Add item, rows grouped by scale band, Delete all items)
  and shows only the selected `.item-editor-card` (`.is-selected`) in the detail pane. All cards
  stay in `#items-list` because editor.js saves by reading every card; the sidebar is rebuilt from
  them by a MutationObserver (keeps the selection by card key; selects a newly added item; starts
  on the explorer's current item). Detail = Details and Image blocks plus the 3D model panel.
  One scroll region per pane (no nested `#editor-content` scroll).
- `ScaleModels.ModelPreview` (models.js): one item's model on its own canvas, resolved like the
  explorer (registry match, `proceduralLength`, `angularEntry`, `overrideEntry` for uploads and
  size/rotation) and refreshed on `scale-model-override`. Drag turns, wheel zooms, double-click
  resets. app-shell keeps one instance and disposes it when the editor closes.
- `ScaleSearch.band(value, dimension)` / `groups(items, dimension, value)`: length/area/volume use
  named bands over the equivalent length (Subnuclear ... Human scale ... Cosmic); other dimensions
  use powers of a thousand (Thousandths, Thousands, Millions, then 10^n ranges). Used for headers
  in both item pickers (hidden while searching) and the editor sidebar; skipped on linear scales.
- Options: number notation, theme (Light / Dark / Auto, which follows the system) and music are
  segmented choices (`.app-choice`, `aria-checked`), so every option and the current one are
  visible. `app.setTheme`, `app.setNotation`; shortcuts T/N/M still cycle.
- The explorer opens unlocked at human scale (Human Height / Human skin area / Human body volume)
  via the renderer's `overview(index)`: camera at the item's ring size, nothing selected, nearest
  object choice resumes on the first zoom or pan. A `?item=` link still opens selected.

## 2026-10-30 model adjustments, full-width item picker (Claude)

- `js/model-overrides.js` (`ModelOverrides`): per dimension+item size (`display_scale`) and
  rotation (`yaw`/`pitch`/`roll`) overrides in localStorage, uploaded GLBs in IndexedDB served as
  object URLs; fires `scale-model-override`. `ModelStage.applyOverride` merges them into the entry
  (uploads replace src with an `upload:` id); draw multiplies size by `display_scale`; uploads
  dispose the old instance. Browser-only: they never change the registry or exports.
- Data editor item cards get a "3D model" panel when opened: model id, author, license, source,
  basis and item source; Download GLB; Upload / Replace upload; Reset; Size/Turn/Tilt/Roll sliders
  that preview live. Global editor actions moved to a footer bar; section headers are plain rows.
- Item picker (explorer and chart) opens as a full-width sheet with a multi-column grid. The chart
  toolbar has a panel toggle (P), sharing `scale-panel-hidden` with the explorer.
- Owner dislikes the middle dot as a separator: link groups use flex gaps, titles use words
  ("Edit Length data"). Only the unit-multiplication sign in symbols like N·m remains.

## 2026-10-30 data editor dialog, lock vs selection, input polish (Claude)

- Data editor: `#editor-content` lives in `#data-editor-dialog` (app-shell moves it there) with
  Dimension / Units / Items tabs (counts from the lists), an items filter, item cards collapsed to
  one row until opened, section headers that no longer collapse. Closing the dialog calls
  `editor.toggleEditor()` so editor.js state stays consistent. The drawer row only opens it.
- Scroll latching (app-shell): a wheel gesture stays with the pane it started in for 400 ms;
  inner scrollable fields under the pointer do not take over.
- Explorer: `lockActive` separates the view lock (centering + 1-decade zoom-in limit) from the
  selection. Panning ends the lock but keeps the item selected; zooming 0.5 decades out still
  deselects.
- Chart: horizontal wheel/swipes are prevented in chart mode and `overscroll-behavior-x: none`
  stops browser back/forward; found items pulse once.
- Solid carets for all dropdowns; one masked clear (x) for every search input; unit picker is a
  menu (name, muted symbol, check on current); item list scrollbar sits in its own gutter.
- `setDimension` clears the controller's debounced detail timer (stale item + new dimension made
  404 image requests).

## 2026-10-30 UI cohesion pass (Claude)

- Typeface: Inter (Google Fonts) for all UI and SVG text (`--app-font`), tabular digits for values.
- One chevron (CSS mask) for every dropdown/collapsible: dimension, item and unit pickers, the data
  editor and its sections. Collapsed sections point right.
- Chart mode has the explorer's item picker in the top bar (dropdown with thumbnails + search,
  previous/next, arrow keys). Choosing an item calls `app.focusChartItem`, which zooms the value
  axis to the item and ~3 neighbors each side (`zoomChartToLogRange`; it sets
  `isResettingView` during the animation so handleZoom's range clamp does not cancel it),
  centers the row and pins the panel. `chart-selection` events keep the picker label current.
- Axis ticks: `thinTicksByLabelWidth` keeps exponent multiples so labels never overlap; pinned
  axes hide labels that would be clipped at the edges.
- Search: `[hidden]` results really hide; description-only matches appear only when nothing
  matches by name. Tooltips measure at the left edge (no squish) and stay on one line.
- Data editor restyled in the drawer (drawer widens to 680px while open): flat sections, one solid
  Save, quiet secondary buttons, red-text destructive actions, soft cards. Rows renamed
  "Edit this dimension's data" and "Related links" with icons.
- Dimension browser decluttered (no group boxes, borderless entries, colored headings with a
  hairline). Shortcuts dialog uses two roomy columns. About dialog: no scale-note box; links use
  the accent color. Chili icon redrawn.

## 2026-10-29 search, re-lock fix, desktop-style controls (Claude)

- `js/item-search.js` (`ScaleSearch.rank`): normalized name matching (word starts, prefix,
  initials prefix such as "lhc"/"iss", plural stemming incl. -ies), a curated synonym list, then
  word-start matches in summary/hook/description. Explorer picker reorders by rank; arrow keys move
  the highlight, Enter selects. Chart mode gets a search box in the top-bar item slot
  (`app-shell.js`) that scrolls to the row and pins it (`app.focusChartItem`); / and Ctrl/Cmd+K
  focus it. Tests: `tests/item-search.test.cjs`.
- Chart: a ResizeObserver on the plot container refits the SVG whenever its width changes
  (details panel, rail, full screen), fixing clipped large items and the first-click resize.
- Re-lock fix (root cause): a locked selection's pan now eases to the shared center as you zoom
  out (over 0.5 decades, `panAt`), and the lock releases there with no anchor left, so returning
  toward the item's size never re-centers it.
- Controls styled like the Claude desktop app (owner's exception to square corners for buttons):
  borderless icon buttons with rounded hover highlight, rounded segmented view switch, round zoom
  buttons, soft-filled selector triggers; panels/menus/dialogs stay square. Native title tooltips
  are replaced by `.app-tooltip` (shortcut shown as a key cap). Phones keep 40px touch targets.

## 2026-10-29 chart details panel, zoom limit, ISS (Claude)

- Chart view (desktop): no floating tooltips. `#tooltip` docks as a left panel (`tooltip--panel`,
  `chartPanelMode()`); hover previews, click pins until another item is clicked; leaving an item
  keeps it shown; `showChartPanelPlaceholder()` prompts when nothing is selected. Touch keeps the
  old pinned tooltip.
- Chart lines (item and grid) span the full SVG height and meet the pinned axes; the plot
  container has no padding.
- Locked selection: zoom-in is capped 1 decade past the framing (`lockLimit` in `navigation`) and
  no longer releases; zoom-out still releases after 0.5 decades.
- ISS: `sketchfab-iss-calebcram` (CC BY, textured, 4.3k tris) replaced the grey NASA model; the
  angular "ISS orbit" view uses it too (`angular-orbits.js`).
- Icons: full screen back to corner brackets; the chart's reset is a "home" icon. The first-visit
  gesture hint shows only in the size explorers.

## 2026-10-29 chart v3, no re-lock, icons (Claude)

- Chart axes: `setupStickyTopAxis` now draws two pinned axes (`#sticky-top-axis`,
  `#sticky-bottom-axis`, class `chart-axis`) from the chart's own scale and ticks on every plot
  update/resize; the SVG's own axes are hidden (`#plot-svg .axis`). No swap-in transition.
- Chart right column (`--chart-rail` 64px): overview rail flush right, the five chart controls
  docked under it as a 2x3 block (`--chart-control` 32px). Rail, controls and axes are appended
  to `.app`, so they show in full screen. The plot container reserves the column and axis bands.
- Chart tooltips: `chooseTooltipPosition` tries below-right, above-left, above-right, below-left of
  the cursor and keeps the one covering the least area of other item groups, inside the chart.
- Explorer: a selection releases after 0.5 decades out or 1.5 in; a frozen view (drag or
  released selection) now also eases back to the shared center when zooming out (over 1.5
  decades), so returning to an item's scale never re-centers on it.
- Full-screen icons: diagonal arrows with solid triangular heads. Dimension group titles are
  colored text (no swatch).

## 2026-10-29 dimension icons, colors, shared full screen (Claude)

- `js/dimension-icons.js`: a stroke icon for every available dimension (`DimensionIcons.icon(slug)`,
  fallback for new slugs; add one when adding a dimension) and a light/dark color per dimension
  group. Used in the dimension browser chips, group titles and the picker toggle; the current
  group color (`--dimension-color`) marks the panel's value and model-note border.
- Item search lists each item's photo thumbnail (lazy `images/thumbs/...jpg`) as its symbol.
- Full screen: one `#fullscreen-toggle` in the top bar (F) works in Explore and Chart and stays on
  across view and dimension switches (controller only exits when there is no app shell).
- Chart: `.app-main` scrollbar hidden in chart mode (the overview rail replaces it), no horizontal
  overflow, chart buttons use the toolbar's stroke icons. Explorer zoom: opaque track, knob and
  +/- buttons without an enclosing box.

## 2026-10-29 pan, pinch, selection lock, chart rework (Claude)

- Radial explorers: drag on empty space pans (frozen world-point anchor, `manual: true`, returns
  toward the origin over 2 decades of zoom-in); Shift-drag or middle-drag pans over objects; two
  touch points pinch-zoom (`createSpatialInput` `onPinch`); Ctrl+wheel (trackpad pinch) zooms
  faster. Linear layouts keep drag-to-zoom.
- A selected object stays centered while zooming into it (`panAt` returns its world point while
  `pinnedFocus` matches); the lock releases after 0.5 decades out or 3 decades in, freezing the
  current view first. Framing: `frameZoom(ctx)` puts the object at ~55% of the stage's smaller
  side (renderer `frameOffset()`; model_lab navigation/mobile use it).
- Explorer zoom bar is an opaque strip. Help dialog and first-visit hint describe pan/pinch.
- Logarithmic chart in the shell: plain wheel scrolls rows inside `.app-main` (d3 zoom only takes
  Ctrl/Cmd wheel and pinch); horizontal swipe / Shift+wheel pans the value axis; the sticky top
  axis pins under the bar and listens to `.app-main` scroll; `js/plot-overview.js` draws an
  overview rail (all items + current rows/value window; click or drag to jump). Chart buttons are
  one compact row.

## 2026-10-29 app shell v2: one toolbar, left panel, shortcuts, performance (Claude)

- One top bar: logo (inline SVG, follows theme) | dimension picker + (i) popover | item toolbar
  (panel toggle, item search, prev/next, full screen, center) | Explore/Chart | unit | help | options.
  The controller mounts its toolbar into `#app-item-slot` when present (else into the host, as
  before). The (i) popover (`#dimension-info`) holds the dimension and unit descriptions plus
  "This view" (caption and model attribution, moved from the old toolbar info button).
- Description panel is on the left (`--app-panel-width`), toggled with P / the panel button
  (`ctx.togglePanel`, saved as `scale-panel-hidden`). Phones keep it below the stage.
- Full screen targets the whole `.app` (`ctx.fullscreenTarget()`), so the bar stays usable; the
  no-API fallback only overlays when there is no app shell. model_lab checks follow the target.
- Shortcuts (js/app-shell.js, help dialog lists them): arrows, / or Ctrl/Cmd+K search, D dimension,
  U unit, L explorer/chart, C center, P panel, F full screen, + and - zoom (`renderer.zoomBy`),
  T theme, N notation, M music, O options, ? help, Esc closes. Ignored while typing.
- Zoom +/- buttons beside the camera slider; one-time controls hint (`scale-hint-seen`).
  Explicit selections update `?item=` with replaceState. Spatial explorers never scroll the page;
  scrollbars are thin. Favicon (favicon.svg) follows the system light or dark setting through a media query in the SVG, not the site theme (owner, 2026-12-05).
- Performance: `ModelStage.adaptResolution` lowers the pixel ratio in 0.25 steps (to 1) when
  back-to-back frames run slower than ~40 fps and restores it when they keep up.
- Storage: `scripts/optimize_images.py` capped item photos at 2400 px / q85 (only files over
  2400 px or 1 MB); images/ went from 732 MB to 284 MB. Thumbnails are unchanged. Git history
  still holds the old originals (.git ~1 GB); the deployed site no longer does.

## 2026-10-29 measured models and Codex round 7 (Claude)

- `scripts/build_measured_models.py` + `register_measured_models.py` (CC0, by Claude): Great
  Pyramid (Petrie base 230.33 m, height 146.6 m, ~210 courses as texture), Earth's Inner Core
  (PREM 1221.5 km, cut open to the ~650 km innermost inner core), Kola borehole (SG-3 column,
  Proterozoic/Archean contact at 6,842 m), DVD and Blu-ray track pitch (ECMA-267 / BD-ROM pitch,
  channel bit and run-length limits; pit sequences are deterministic examples) and TON 618
  (Schwarzschild horizon for 4.07e10 suns with Neptune's orbit and the heliopause to scale).
  Citations live in each `sources/measured-*.md`. Re-run the register script after edits.
- Codex round 7 (public data only): volume3d added sugar-cube scan (enclosed-volume calibrated),
  NIAID influenza and SARS-CoV-2 virions and a clawfoot bathtub to Volume (29/55 covered).
  `node scripts/register_volume3d.mjs` re-adds the coronavirus entry, which reuses an existing GLB
  (the merge helper only re-registers entries with their own GLB). length3d3 found no new
  qualifying Length source; see `handoff/length-source-completion/ledger.json`.
- model_lab `spatial-models` and `area-maps` ruler checks now use `RADIAL_SIZE` (all spatial
  dimensions are radial).

## 2026-10-29 app shell, radial Area/Volume/Counts, selection model (Claude)

- **App shell** (`index.html`, `css/app.css`, `js/app-shell.js`): the site is a full-window app.
  Top bar: brand, dimension picker, view switch, unit picker, Options. The explorer fills the
  rest. The Options drawer holds notation/theme/music toggles, the dimension and unit
  descriptions, Edit Plot and Explore More; the About dialog holds credits and the scale note.
  There is no footer. All original element ids are unchanged, so script.js/editor.js wiring is
  untouched. `app.css` loads last and sets `border-radius: 0` everywhere (owner preference:
  no rounded corners in UI; SVG content shapes are unaffected).
- **Radial everywhere**: Area, Volume and Counts use the radial layout (`radial = true` in
  `R.spatial`; `R.counts` uses `radialPlacement/radialLayout` with `exponentFactor: 0.5`).
  Area maps feed `widthFactor`/`extentFactor` from their projected width/height.
- **Selection model** (`navigation` in spatial.js, `controller.js`): `ctx.focus(i, true)` is
  an explicit selection (bold label, `ctx.explicitSelection`). It holds through small manual
  zooms and is released beyond +0.5 / -0.4 decades from where it was framed. Otherwise the
  panel follows the on-screen object nearest the ring size (renderers report it via
  `navigationControl.observe`), never bolded; with nothing in view `ctx.clearFocus()` shows a
  "No objects at this scale" panel.
- Labels: `LABEL_EM` is 0.1 (placement and drawn labels agree), font clamped 9..40 px, fading
  only between 12 and 28 px of drawn object size.
- model_lab `mobile` waits 4 s before its final navigation: aborting in-flight prefetched
  texture decodes logged GLTFLoader errors that were not app errors.

## 2026-10-29 sourced Area and Volume expansion (Codex)

- Added seven paired Area/Volume observations (Mercury, Venus, Mars, Saturn,
  Uranus, Neptune, Pluto), derived from pinned JPL equivalent-volume mean radii.
  Input radii/formulas remain in raw qualifiers and the 14 new plaques are separate
  Markdown files. Existing values and plaques are unchanged. Scoped rebuilds only
  changed Area/Volume outputs; Volume's target is 60 so Earth/Jupiter are retained.
  Current display counts: Area 47, Volume 55.
- Seven Volume entries reuse existing NASA GLBs, independently normalized by
  enclosed mesh volume. No new/duplicated GLB or scratch mesh. Rebuild/check with
  `node scripts/register_planet_volumes.mjs [--check]`. The original Length
  calibrations are unchanged; Saturn retains its oblate body without rings.
- `area-maps.js` and `content/visualizations/area-maps.json` provide 17 equal-area
  views: 11 whole-globe textured Equal Earth maps and six source GIS outlines
  (Tahoe, NYC, Caspian, Texas, Greenland, Australia). The actual colored footprint
  is normalized to area, not the bounding rectangle. Regional projections rotate
  the sphere to local latitude first to avoid severely flattening Greenland.
  The maps have separate source/interpretation notes and no Area WebGL context.
- `build_planet_area_maps.cjs` samples actual NASA GLB UVs, including cube atlases,
  into 11 local PNGs (8.27 MB total). `prepare_area_gis.py` prepares 855 kB of
  public-domain boundaries. The first Manhattan/Rhode Island shapes were rejected because their
  water conflicted with the listed land areas; they are back as land-only outlines (Census county
  minus TIGER area water) from `prepare_land_outlines.py` (2026-11-12). NYC is a
  generalized land outline, uniformly calibrated, not a cadastral shoreline.
  GeoJSON/output/source hashes and reproduction: `handoff/area-gis/REPORT.md`;
  projection conventions: `content/visualizations/area-maps/README.md`.
- `register_area_maps.cjs [--check]` merges the sources. Planet photo aliases and
  inherited credits are reproducible with `prepare_planet_area_volume_images.cjs`.
  `model_lab.cjs area-maps OUT [names...] [--mobile] [--unit "square kilometers"]`
  checks filled area, images, source note and selected-unit ruler, and screenshots
  the production view. All 17 maps and seven new Volume mappings pass desktop/
  mobile checks without load/page errors. Screenshots were visually reviewed.
  A Luna visual critic scored both dimensions 9/10 execution and 8/10 accuracy;
  mobile checks are Chromium emulation, not physical-phone guarantees.
- 262 Node tests pass; Python runs 169 with one existing skip; two optional GIS
  tests pass with Shapely/pyshp preparation dependencies staged outside the repo.
  All 212 registry asset entries/223 exact matches, calibration/version checks,
  scoped dataset verification, 13 touch/fullscreen checks and navigation pass.
  Remaining Length/Volume sourcing decisions are in `handoff/length-source-completion/`
  and `handoff/volume-source-completion/`; no new Length candidate qualified in
  this bounded review. These ledgers do not claim internet-wide exhaustion.
  No push performed.

## 2026-10-28 source review and Volume calibration (Codex)

- Added three Volume mappings using existing licensed binaries: Sand Atlas's
  micro-CT Caicos ooid, IMU eLearning's educational red blood cell, and NASA's
  Jupiter. No new mesh geometry, duplicated GLBs, dataset values or plaques.
  The RBC remains explicitly an illustration, not a measured specimen. The
  scanned grain is scaled to a representative volume, not its original volume.
- `scripts/mesh_volume.mjs` checks a closed, oriented single shell and computes
  enclosed volume using the vendored loader. Separate Volume entries normalize
  the sand/RBC using `reference_size = cbrt(meshVolume)`; original Length entries
  are unchanged. Topology checks do not certify absence of self-intersections.
  `node scripts/register_volume_reuse.mjs --check` verifies the pinned source
  hashes and calibration; write mode preserves unrelated registry formatting.
- `model_lab.cjs spatial-models OUT "Item" ... --dimension volume [--mobile]`
  checks visible production instances, normalized enclosed volume and the ruler,
  and captures resting/rotated views. All three passed desktop/mobile checks
  without page/load errors; screenshots were visually reviewed. Area/Volume
  rulers now express square/cube roots of the correct selected-unit quantity
  instead of labeling a linear length as an area/volume. Two missing Volume
  photo/thumbnail aliases were restored with credits in `images/credits/volume.json`.
- No new Length source passed this bounded review. Dust-mite candidates failed
  anatomy/quality/calibration review; NCAR's Vivian hailstone has noncommercial
  terms; Dinkinesh's numerical source/version and mesh rights remain unverified.
  Rejected binaries are not bundled. Search decisions: `handoff/source3d-bio/`,
  `source3d-hail/`, `source3d-space/`. Existing photos remain.
- Checks: 256 Node tests pass; Python runs 167 with one existing skip; all 205
  registry asset entries/216 exact-name matches verify (entries reuse binaries).
  All 13 touch/fullscreen checks and version hashes pass. The full Length audit
  still loads 212 models with 46 photo-only items and the same five existing
  size flags (Weak Force Range, Proton Radius, Electron, DNA Helix Width, Virus).
  The mobile Volume ruler also passes with liters selected. No push performed.

## 2026-10-25 inward zoom and bounded model caches (Codex)

- Radial inward zoom returns a selected-object pan to the shared world origin
  over one decade, with monotonic screen-space offset and an exact zero endpoint.
  `journey.js` `radialReturnPan` includes magnification in its decay; wheel events
  no longer reset the anchor exponent. Only an interrupted selection glide freezes
  a new reference. Outward zoom keeps the selected world point; click/arrow glides
  still center objects. Models remain drawn down to 4 CSS px (previously 14),
  then disappear without photo substitution. No new opacity fade was added.
- `model-cache.js` is an async, reference-counted LRU. Renderer instances target
  32 entries/96 MiB on desktop and 20/48 MiB for coarse pointers. The shared parsed
  source cache targets 64/192 MiB, reduced to 40/96 MiB for coarse pointers. These
  are decoded-buffer/texture estimates per cache, NOT hard combined CPU/GPU caps.
  Visible models and pending leases are protected and can temporarily exceed
  targets. Inactive least-recently-used entries are evicted first; prefetching
  fits its nearest candidates into remaining estimated instance capacity.
- `model-resources.js` reference-counts source resources and closable image data.
  Original source snapshots release removed/flattened geometry and unused image
  data after normalization. Shared soft-point/yard-number textures are persistent.
  Environment materials are stage-local; stage eviction disposes overlays, these
  materials and skin textures, then releases its source lease. A four-job global
  source queue skips abandoned queued work; mode disposal releases pending pins.
- Shader warm-up now uses cancellable polling of the pinned vendored renderer's
  compile/program readiness API. Its old `compileAsync` timer could access a
  disposed material after a mode change. Abort warm-up before destroying contexts.
- New model-lab commands: `zoom-origin OUT [--mobile]` checks repeated-wheel return
  to zero without drift; `cache OUT` uses 2-instance/3-source budgets to exercise
  eviction, reacquisition, warm reuse and final pin release. `streaming` now
  checks persistence between 4 and 14 px and permits instance recreation after
  a long zoom journey. `ModelStage.cacheStats()`/`setCacheLimits()` aid diagnostics.
- Browser checks: desktop/mobile origin return, cache eviction/reload/disposal,
  mobile streaming, all 13 touch/fullscreen checks and navigation pass. Sourced
  clock, record deck, Earth rotation and Moon-orbit motion remain correct.
  Node: 250 tests pass. Python: 167 run, one existing skip. All 203 GLBs/213
  exact-name matches verify. No dataset values, plaques or model geometry changed.
- Whole-Length production audit loads all 212 modeled items (46 photo-only) with
  no page/load errors. Existing size flags remain Weak Force Range, Proton Radius,
  Electron, DNA Helix Width and Virus; this runtime pass does not redefine them.

## 2026-10-23 Codex round 6 merged (Claude)

- upgrade3d: of 32 illustrated models reviewed, only Basketball had a clearly better open scan
  (robin.sculac CC BY photoscan, replaces earth3d-basketball). The rest stay; see its REPORT.md.
- retry3d: M87 Jet now has the XJET Hubble WFPC2 F555W image as a flat sky-plane point map.
  Mauna Kea and Lake Baikal ETOPO 2022 (CC0) terrain GLBs are in the repo but **unregistered**:
  at true horizontal scale they are 18x / 26x wider than the listed height/depth, which would
  need a measure_axis framing decision from the owner. 22 other items still lack open data.
- Merge helper now lives at ../universe-scales-codex/merge_codex.py (the scratchpad copy was
  cleared); it re-registers every handoff entry, so unregister rejected candidates afterwards.

## 2026-10-23 explorer smoothness and click-to-center (Claude)

- Prefetch: `spatial.js` `prefetchModels` loads models (3 at a time, nearest the current
  scale first) from about a decade before they reach the 14 px draw threshold, including
  larger offscreen items that zooming out brings in. `ModelStage.prefetch/ensure/warm`:
  hidden instances get textures uploaded (`initTexture`) and shaders compiled
  (`compileAsync`) before their first visible frame.
- `renderer.debug.checkShaderErrors` is off (add `?shaderchecks` to debug). Its
  synchronous `getProgramInfoLog` was most of the main-thread time when models appeared.
- Pick outlines are lazy: `finish` stores a bounding circle per model and projects the
  convex hull only when the pointer is inside it (was the top script cost while zooming).
  The stage size comes from a ResizeObserver (`ScaleRenderers.stageSize`) instead of a
  per-frame `getBoundingClientRect`.
- Side panel: the thumbnail box reserves its 160 px height and fades the image in;
  the same element is reused when the panel rebuilds for the same item (registry
  arrival, units). Automatic selections during zoom rebuild the panel after 160 ms.
- Click-to-center (radial): an explicit selection (click, arrows, search, `?item=`) pans
  the view so the object sits at the center. `radialLayout` takes `pan` in world units;
  `navigation` glides it as one zoom about the fixed point shared by the start and end
  views (straight-line motion, monotonic navigation checks). The pan holds while zooming
  out, decays when zooming in past the item, and manual zoom freezes it first.
- GPU benchmark (headless Chrome on Metal, wheel zoom over ~13 decades and back):
  empty model slots 114 -> 0 (from Rafflesia) and 260 -> 129 (from Earth); worst frame
  134 -> 50 ms. Swiftshader has no parallel shader compile, so it still stalls.

## 2026-10-20 explorer streaming/performance continuation

- Modeled spatial objects never fall back to photos while loading or below the
  radial 14 CSS-pixel readability threshold. Until the registry is ready, defer
  spatial photos too, preventing an initial photo-to-mesh flash. Genuinely
  photo-only items and the no-WebGL fallback retain images; Area is unchanged.
- Registry matches (including misses) are cached per item after readiness.
  Radial placement/dimensions are prepared once per viewport class and registry
  readiness, instead of rebuilding presentation lookups/cache keys every frame.
  Ruler markup/credits update only when changed; model load completions share a
  redraw. Geometry, quantities, plaques and radial positions are unchanged.
- Explicit radial selections now remain pinned after glides/remounts, even with
  nearby-sized items. Wheel, slider or panning resumes automatic scale selection.
  Rotation does not clear the pin. The navigation harness now measures the
  radial layout and includes each entry's focus-scale factor.
- Parsed models already live in a page-wide promise cache; stage instances stay
  available offscreen. This batch preserves that behavior, without preloading
  the whole catalog. The cache remains unbounded; decoded geometry/textures can
  consume much more memory than GLB bytes. GPU state is recreated on mode
  remounts. A future bounded cache needs resource ownership/refcounts before
  disposing shared textures/geometries, not blind offscreen disposal.
- `node scripts/model_lab.cjs streaming OUT [--mobile]` deliberately delays the
  registry/Earth mesh, checks tiny-model hiding and photo-only preservation,
  then verifies instance reuse and shared parsed geometry across a mode remount
  with just one model request. Both desktop/mobile pass all eight checks.
- Milky Way rotation CPU median fell from ~3.4 to ~1.3 ms; desktop/mobile
  Chromium SwiftShader frame medians stayed ~16.7 ms. These are emulation results,
  not physical-phone guarantees. All 13 touch/fullscreen checks pass.
- Repaired Hyperion Moon's missing original/thumbnail using NASA Photojournal
  PIA17194, with NASA/JPL-Caltech/Space Science Institute credit in length.json.
  Older handoff integration claims were checked against main, not reimported.
- Checks: 236 Node tests pass; Python runs 161 with one existing skip. All 202
  GLBs/212 exact-name matches and version hashes verify. Existing NumPy/SQLite
  warnings remain. No dataset values, descriptions or model geometry changed.

## 2026-10-20 sourced clock/deck continuation

- Imported Innerscene's CC0 Round Time clock (894 kB, 9,468 triangles) and Walnut
  Spin deck (1.223 MB, 13,688 triangles) for five angular observations. Existing
  hour/minute hands and record/mat/groove parts rotate about the source hub;
  the case/dial/tonearm stay fixed. The source has no second hand, so that slot
  retains Claude's illustration. The deck motor pulley is omitted.
- `prepare_angular_imports.py` pins source hashes and groups existing parts
  without generating mesh geometry. Follow with glTF Transform 4.5.0 `tangents`
  for portable normal-map shading. Both GLBs validate with zero errors/warnings.
  Full provenance/rebuild/limitations: `sources/angular-imports.md`.
- Clock variants use distinct cache IDs and hide the other hand. Angular model
  creation now waits for the registry to prevent an early procedural fallback
  from persisting over a downloaded model. Failed registry loads still allow
  fallbacks. `model_lab.cjs angular --start "Item name"` verifies fresh deep links
  and checks actual loaded IDs against the selected registry entry.
- Reviewed production rest/rotated and 393 px screenshots. A Luna visual critic
  scored clock execution/accuracy 8/8 and deck 9/8. Existing symmetric grooves
  and a plain label make the small phase dial useful. No dataset values, plaques
  or authored mechanisms were changed in this batch.
- Checks: 232 Node tests; Python ran 161 with one existing skip; all 32 angular
  observations passed the browser audit. Final tangent-corrected imports passed
  all five examples at mobile width. Asset verification covers 202 self-contained
  GLBs and 212 exact-name matches; version hashes and diff whitespace pass.

## 2026-10-20 display deduplication

- Display selection now recognizes explicit `display_equivalents` groups in
  dimension profiles. Moon orbit, clock rounding, washing-machine spin, bicycle
  variants, 7200-rpm spindle and 716-Hz pulsar duplicates are consolidated. Angular
  Velocity exports contain 32 distinct examples and seven orbital examples.
- Generic quantity/derivation qualifiers do not split identical examples;
  conditions, dates and unknown measurement definitions remain distinct. The
  selected site corpus has no repeated display labels. Original alternate source
  records remain in the database with `selected_for_display: false`.
- Rebuilt 18 affected dimensions through staged scoped merges; 135 unrelated
  per-dimension files stayed byte-identical. The non-flagship `data/` deployment
  copy is now refreshed by scoped rebuilds, fixing stale duplicate lists. The
  acceleration fallback is synchronized with the existing canonical export.
- 230 Node tests pass; Python runs 159 tests with one existing skip. Dataset
  verification without determinism passes, and all 32 angular observations pass
  the production browser audit. No description Markdown or GLB was edited.
- Removed four obsolete registry aliases for retired soda-can/container/bicycle
  labels; the surviving entries keep the same models. All 200 GLBs and 207
  remaining exact-name matches verify.

## 2026-10-20 angular sourced-body continuation

- All eight orbital observations now reuse existing local NASA/public-source
  assets: Pluto, Mars, Earth, Venus, Mercury, Moon (two labels), and ISS. Sun/Earth
  centers also use their existing models. No mesh, dataset value or plaque changed.
- `angular-orbits.js` maps source IDs; `ModelStage.orbitalBodies` keeps distinct
  per-lane instances. `drawOrbit` positions/fits them without axial spin. Existing
  circular mean-speed guides remain illustrative, not ephemerides or size scales.
- Both asset source links appear in details. Source scope, assumptions and the
  Claude collaboration boundary: `sources/angular-orbits.md`. Existing authored
  mechanisms and Earth/Jupiter/Saturn spin rigs are preserved.
- Model lab angular mode now checks both orbital bodies at four phases, including
  fixed centers/attitudes and moving orbiters. Desktop and mobile-width orbital
  captures succeeded in this main-checkout session; earlier worktree sandbox
  failures do not apply to these new captures.
- Verification: 230 Node tests; all 38 displayed angular observations pass the
  browser motion audit (8 orbital, 30 spin). All 200 GLB asset checks and content
  hashes pass. Mobile gesture/fullscreen checks pass, but the suite exits nonzero
  for unrelated missing `length_hyperion_moon` original/thumbnail requests.

## 2026-10-18 earth3d4 handoff

- Public scans only: ETAIN's female Drosophila micro-CT and Rigsters' T. rex
  skeleton replica scan. The latter is a different replica, not SUE; the note
  states this. Nineteen targets remain photo-only for license, scope or data gaps.
- `scripts/prepare_earth3d4_imports.mjs` processes pinned external staging files;
  `audit_earth3d4_models.mjs` uses the vendored loader. CPU review:
  `./venv/bin/python scripts/preview_earth3d4_cpu.py`. Sources, final entries,
  detailed search/skip audit and lead integration: `handoff/earth3d4/REPORT.md`.
- Both assets are under 3 MB, validate with zero errors/warnings and pass CPU
  resting extents. No dataset/exports/images/runtime JS/CSS edits. Node: 228
  passing; Python: 140 run, one skip. Browser coverage hit the documented sandbox
  block; production WebGL/explorer/mobile review remains pending. Uncommitted.

## 2026-10-16 terrain3d handoff

- Nine geographic Length assets: Angel/Victoria Falls terrain, Gibraltar with
  explicit NOAA ETOPO1 bathymetry, Tanganyika shoreline/rift terrain, Grand Canyon
  from direct USGS 3DEP, Suez, 8,042 separate USGS San Andreas trace features,
  northern-African Sahara terrain, and 3,811 Reef Authority reef polygons.
- Offline builder: `scripts/build_terrain3d_models.py`; optional `--prepare`
  acquires sources. Pinned grids, compressed original vectors, source hashes,
  raster requests and reef license snapshot: `models/sources/terrain3d/`.
  No geographic footprint is stretched to a route length. Rulers are independent;
  vertical exaggeration is documented per entry. Waterfalls are terrain only.
- `scripts/audit_terrain3d_models.mjs` loads the actual vendored GLTFLoader;
  `scripts/preview_terrain3d_cpu.py` renders rest/quarter CPU previews. These
  do not certify WebGL, the production size audit, explorer or mobile behavior.
  Known browser/git sandbox limits were not retried; work remains uncommitted.
- Sources, final entries, integration commands, checks and deferred targets:
  `handoff/terrain3d/REPORT.md`. No dataset/exports/images/runtime JS/CSS changes.
- All nine are below 1.8 MB/44k triangles and validate with zero errors/warnings.
  Node: 228 passing; Python: 122 run with one skip. Asset/version checks pass.

Start here if you are an AI agent (Codex, Claude, ...) or a new contributor picking
up this repo. It is the shortest path to being productive; the longer READMEs linked
below hold the details. Keep this file current when you change workflows.

## 2026-10-16 space3d2 handoff

- Fourteen new Length entries: NASA Saturn globe and ringed-system views,
  Cassini hexagon cap, Juno Great Red Spot patch, measured Ryugu/Dimorphos shapes,
  Eris and three stellar size spheres, a CHARA-constrained Vega Roche surface,
  JPL Halley/Sedna orbital diagrams, and 4,615 actual selected Kuiper-region
  catalog locations. No synthetic filler points or invented asteroid terrain.
- A measured Cassini Hyperion asset/entry is ready but **unregistered**: the
  existing `Hyperion` item is a redwood. Add distinct `Hyperion Moon` first.
  Dinkinesh remains unchanged; a usable authoritative shape download was not
  obtained. Exact integration/data notes: `handoff/space3d2/REPORT.md`.
- Offline builder: `scripts/build_space3d2_models.py`; source refresh:
  `prepare_space3d2_sources.py` (preparation-only spiceypy needed for DSK).
  Pinned coordinates, element snapshots and identities: `models/sources/space3d2/`.
- Both rings and globe preserve physical source proportions, so the body item
  omits rings to satisfy its diameter extent rule. Ringed Saturn is shown under
  `Saturn's Rings`. Sedna's pinned solution gives ~1,011 AU, rather than the old
  catalog ~937 AU. The neutron star is explicitly the 2024 NICER estimate;
  a newer analysis differs. Cloud imagery is draped, not reconstructed cloud relief.
- All 15 GLBs validate with zero errors/warnings; Node: 225 passing; Python:
  103 tests with one skip. Asset/version checks pass. Vendored-loader and CPU
  rest extents pass; all rest/quarter CPU previews were viewed. These do not
  certify WebGL, production model-lab size audit, explorer/mobile or lighting.
  Known Chromium/git sandbox limits were not retried; work is uncommitted.

## 2026-10-16 earth3d handoff

- Added 14 Length models: eight dimensioned everyday/optical objects, four
  credited Sketchfab imports (egg scan, 747-8, Komodo dragon, Hindenburg), a
  weighted-catenary Gateway Arch and unexaggerated Meteor Crater terrain.
- Offline builders: `scripts/build_everyday_models.py`, `build_gateway_arch.py`,
  `build_meteor_crater.py`; imported asset preparation:
  `scripts/prepare_earth3d_imports.mjs`. Source notes are `sources/earth3d-*.md`.
  Final entries, integration commands and review limitations: `handoff/earth3d/REPORT.md`.
- No dataset, export, image or runtime JS/CSS changes. All 14 GLBs are under 3 MB,
  self-contained and validate with zero errors/warnings. CPU resting extents
  satisfy 0.6–1.3×; these are orthographic geometry checks, not model-lab approval.
- 224 Node tests pass; Python runs 88 tests with one existing skip. Asset and
  version checks pass. Full glTF validation still finds 17 errors in the existing
  `em-mitochondrion-jurkat` asset; that asset was not changed here.
- Chromium and git commits are documented sandbox limits. Per the lead's brief,
  neither was retried. All rest/quarter-camera CPU previews were viewed; WebGL
  shots, the actual explorer, the production size audit and mobile review remain
  pending. Changes are uncommitted for the lead to review and commit.

## 2026-10-15 neuron worktree handoff

- Neuron now uses the uncropped NeuroMorpho.Org NMO_109111 Feldmeyer archive
  reconstruction (CC BY 4.0), with measured process radii, original soma outline
  and a path-distance action-potential annotation. Soma depth and pulse timing/
  AIS location are authored proxies. Archive completeness does not rule out
  biological truncation in the source brain slice.
- Offline builder: `scripts/build_reconstructed_neuron.py`; optional source
  preparation: `scripts/prepare_neuron_source.py`. Source and license details:
  `content/visualizations/models/sources/neuron-model.md`.
- **Pending integration:** the items job must change Neuron from 100 µm to
  0.8 mm before publishing. Exact dataset text and entry JSON are in
  `handoff/neuron/REPORT.md`. No dataset/exports/images were edited here.
- `extras.hoverOverlay: false` excludes an annotation mesh/cloud from hover
  highlighting; used by the initially transparent electrical halo.
- 214 Node tests pass; Python suite runs 78 tests with one existing skip.
  Neuron glTF validation: zero errors/warnings. Chromium launch is sandbox-
  blocked (MachPortRendezvous permission denied), so production screenshots,
  model-lab size audit and mobile validation remain pending. CPU geometry
  previews are explicitly labeled and are not browser verification.
- Git staging/commit is also sandbox-blocked at the worktree `index.lock`.
  Files remain uncommitted; `handoff/neuron/commit.sh` prepares the requested
  local commit when run outside this sandbox. It does not push/change branches.

## 2026-10-13 continuation

- Explorer arrows are grouped after the item selector; Left/Right navigate items
  and Ctrl/Cmd+K opens its search. Info/fullscreen controls are both 44 px. Native
  range inputs have custom theme/sky-aware styling. Footer repository URL corrected;
  music uses `preload="none"`.
- `FocusTransition` in `journey.js` eases the lateral framing correction alongside
  zoom. It preserves the current pose through equal-size hops, repeated presses,
  and interrupted glides. Do not immediately replace the focus correction when
  starting a camera hop: that caused the reported teleport.
- `model_lab.cjs navigation /tmp/navigation` tests immediate position continuity,
  held target selection, repeated keys, arrow order, equal buttons and search.
  `performance --gpu --trace /tmp/trace.json` measures actual frame intervals,
  isolates visible models, and captures Chromium graphics work. JS timings alone
  missed the Milky Way slowdown. Tiny neighboring Tarantula points were submitted
  twice; opted-in clouds now use a single pass and deterministic full-cloud LOD
  prefixes. Full detail returns at 240 CSS px; desktop Milky Way frame intervals
  improved from ~50 to ~33 ms in SwiftShader and mobile emulation measured ~16.7 ms.
  These are software-renderer results, not hardware-phone guarantees.
- Angular rigs align the spindle with the camera and use clockwise display motion,
  retaining relative gear ratios. Earth/Jupiter/Saturn are south-polar views. The
  blender lid is omitted to expose its blades. Imported NASA Saturn (727 kB) and
  devkrsm's CC-BY engine crankshaft (406 kB); rings stay fixed context, and engine
  pistons/rods are omitted. No fabricated replacement geometry was added.
- `scripts/extract_glb_node.py` retains a named subtree and ancestor transforms;
  follow it with glTF Transform prune. It rejects skinned/animated sources.
- Browser navigation and 13 mobile/fullscreen checks pass. Asset GLBs verify;
  full provenance verification still reports the pre-existing Kenney license
  checksum mismatch. No dataset quantities or plaque prose changed.
- Final Node suite: 207 passing tests. Length audit loads all 65 models without
  errors, with Laniakea still photo-only; size flags are the proton profile,
  DNA and virus representations. This batch does not revise those definitions.

## 2026-10-15 angular inspection continuation

- Angular framing uses `angularSweepBounds` across a full turn, fixing the thin
  drone propeller's large change in projected height. The engine has an oblique
  inspection view (`angular_motion.view_tilt`) to expose its journals.
- `angular-additional-models.js` adds original observation-wheel, gas-turbine,
  dental-turbine and pulsar diagrams. Capsules counter-rotate to keep floors level.
  All bicycle labels reuse the existing CC0 city bicycle. Source/limitations:
  `content/visualizations/models/sources/angular-inspection.md`.
- `angular_motion.repetitions` freezes repeated spoke/blade patterns above the
  display threshold; Fit time still gives a quarter turn per real second.
- `model_lab.cjs angular OUT --times 0.1,1,2` now preserves all observations,
  including duplicate labels and orbital diagrams, and samples multiple phases.
  Chromium launch was blocked by the macOS sandbox in this worktree session.
  Browser-free geometry audit: `node scripts/audit_angular_models.mjs OUT --previews`,
  then `./venv/bin/python scripts/render_angular_preview.py OUT`. Those flat
  previews do not verify WebGL materials, perspective or UI. See handoff/angular.

## What this is

A static site (no build step, GitHub Pages) that visualizes quantities across many
dimensions. Each dimension has a log plot plus, for some, an interactive "explorer".
Current focus: the **Length size explorer**, a continuous camera from the Planck
length to the observable universe that shows each item as a calibrated 3D model,
a procedural model, or a photo.

Run it locally from the repo root:

```sh
python3 -m http.server 8000
# open http://localhost:8000/?dimension=length&item=Astronomical%20Unit
```

`?item=<exact item name>` deep-links to one item (first load only).
Bump the `?v=` query of any JS/CSS file you change in `index.html`; browsers cache hard.

## Map of the code

| Area | Files |
| --- | --- |
| App shell, plot, units, images, URL | `js/script.js`, `js/plot.js`, `js/formatting.js`, `js/constants.js`, `js/editor.js` |
| Explorer framework (mode registry, detail panel, picker, deep link) | `js/experiences/controller.js`, `controls.js`, `math.js` |
| Length/Area/Volume explorer (camera, layout, SVG labels) | `js/experiences/spatial.js`, `journey.js` |
| 3D models (loading, calibration, rotation, picking, overlays) | `js/experiences/models.js` |
| Procedural models (molecules, hair, solar system, field), distance bracket | `js/experiences/procedural-models.js` |
| Orbital atom and animated electromagnetic-wave models | `js/experiences/atomic-models.js`, `wave-models.js` |
| Particle-scale measurement diagrams (not hard particle boundaries) | `js/experiences/particle-scale-models.js` |
| Catalog-positioned nearby-space diagrams | `js/experiences/nearby-space-models.js` |
| Other explorers | `motion.js`, `perception.js`, `audio.js` (+ `*-math.js`) |
| Angular-velocity mechanisms and rotor binding | `angular-models.js`, `angular-machine-models.js`, `angular-rig.js` in `js/experiences/` |
| Model registry (runtime + provenance) | `content/visualizations/models.json` |
| Model files and licenses | `content/visualizations/models/` (see its README) |
| Dataset source of truth | `dataset/raw/` → built into `exports/` and `data/` (see `DATASET_PIPELINE.md`) |

Scripts: `scripts/sketchfab_models.py` (search/stage/import Sketchfab), `scripts/preview_glb.cjs`
(headless textured GLB preview), `scripts/model_lab.cjs` (audit, screenshots and contact
sheets of the production renderer; see Model lab), `scripts/register_model.py` (add/replace a registry entry),
`scripts/audit_glb_geometry.mjs` (bounds), `scripts/build_earth_moon_model.py` (orbital diagrams),
`scripts/build_everest_dem.py` (Mapzen elevation tiles → opaque sea-level block), `scripts/texture_padding.py`
(fix atlas seams), `scripts/fetch_model_assets.py --verify` (offline registry check).

## How a Length model is drawn

`models.js` picks a registry entry whose `matches.length` contains the exact item name
(or a procedural entry in `proceduralLength`). On load it removes `remove_nodes`,
applies `pre_rotation`, measures the bounding box, and scales so the calibrated extent
equals the item's value:

- `measure_axis` `x|y|z` chooses the extent (default: longest). `measure_fraction` says the
  calibrated part is that fraction of it (e.g. 0.8 for a body without its tail).
  `reference_size` overrides both with an explicit model-unit length.
- `yaw`/`pitch`/`roll` set the resting pose (degrees). Users can drag-rotate; the model
  springs back. The lowest point sits on the ground line.
- `layout_width_factor`, `focus_scale_factor`, `display_extent_factor` adjust spacing and framing
  for models much wider than their calibrated length.
- `display_label` optionally qualifies an explorer/review heading without renaming the
  dataset item or breaking exact-name matches and deep links (e.g. a putative structure).
- Material overrides: `tint`, `color_gain`, `roughness`, `metalness`, `opaque`, `double_sided`,
  `emissive` (+ `emissive_intensity`), and `environment` (reflection strength from a studio
  room map; metals look black without it).
- `distance_bracket: {"bodies": [A, B]}` (orbital diagrams) adds a white U-shaped bracket
  under two named sphere nodes: vertical lines drop from each body's center (distances are
  center to center) to a joining line below. It is part of the model, so it rotates with it.

Overlay conventions (set on any node's `userData`, including glTF `extras`):
`screenLine: {axis, length}` draws a box at a constant 1.4 px width; `label` (+ `labelClass`)
draws upright SVG text at the node; `outline` + `sphere` circle a unit-sphere node with a thin
line (so sub-pixel planets stay findable); `pointSize: {max, perPixel}` scales a point cloud
with the drawn model. `softPoints: true` opts into a shared, locally generated soft
circular sprite (`model-points.js`); hover overlays preserve it. Other clouds and
their shared materials are unchanged. See the header of `procedural-models.js`.

The model's projected convex hull (including the bracket) is its hover/drag/click area.

## Model lab (use this to see what you changed)

`scripts/model_lab.cjs` serves the repo itself and drives the production renderer in
headless Chromium, so no dev server or visible browser is needed:

```sh
node scripts/model_lab.cjs audit                       # every Length item: size vs listed value, load, triangles
node scripts/model_lab.cjs coverage --gap 1 --json      # provenance, photo fallbacks and logarithmic gaps
node scripts/model_lab.cjs shot /tmp/lab "Carbon Atom" --views rest,front,side --bg dark --time 1.5
node scripts/model_lab.cjs sheet /tmp/lab/all.png      # contact sheet of all models, red = flagged
node scripts/model_lab.cjs explorer /tmp/lab "Solar System"   # the real explorer after the camera settles
node scripts/model_lab.cjs angular /tmp/angular              # rest/quarter-turn screenshots and fixed-housing audit
node scripts/model_lab.cjs mobile /tmp/mobile                # real touch gestures and fullscreen lifecycle/screenshots
node scripts/model_lab.cjs performance "Galaxy Diameter" --mobile # continuous-rotation CPU/frame timings
```

`audit` reports each model's on-screen extent (the larger of width and height at its resting
pose) in units of its listed value (1.00x means it renders at the listed size) and flags anything over 1.3x, under 0.6x, wider than its
`layout_width_factor`, or failing to load, plus 404s and page errors. **Rule: a model should
render close to its listed size**; models much larger than their value overlap neighbours
and break framing while scrolling. Where a quantity is a radius (e.g. an atom's radius),
list the diameter the model shows. `model-review.html` is the same view for humans
(`?item=&view=&bg=&time=&zoom=`), and `window.modelLab` is its automation API.

`coverage` uses the production registry but does not load every mesh or certify
accuracy. It lists absent models, missing references/notes, unclassified
`representation` fields, large assets and adjacent gaps in decades. Use it to
plan new anchors, then run `audit` and inspect actual explorer screenshots.
A survey-window diagram is not a member catalog or a measured structure boundary;
a measurement diagram must not be labeled as a literal particle surface.

After editing JS/CSS run `python3 scripts/bump_versions.py`; it sets every `?v=` to the
file's content hash (HTML and nested module imports), so nothing is served stale and no
module loads twice under two version strings. It also adds missing hashes to local
first-party ES imports; vendored imports stay unchanged. `--check` fails if any are stale.

## Adding or replacing a model (proven workflow)

**Owner rule (2026-10-18), for Codex jobs only: public data only, no 3D models made from scratch.**
Claude may still build models (procedural, schematic, diagrams). A Codex model must be either an existing openly licensed model or scan (Smithsonian 3D, NASA/PDS, NIH 3D, MorphoSource,
museum scans, Sketchfab CC BY/CC0, Wikimedia Commons), lightly processed, or a direct conversion of a
public dataset whose values set the geometry (DEM/bathymetry, star and galaxy catalogs, 3D dust/gas
maps, CT volumes, public GIS vectors), optionally textured with public imagery. No procedural or
hand-authored geometry, schematics, scale diagrams, stand-in primitives or depth invented from a
photo. If no public source exists, the item keeps its photo. (Earlier procedural/diagram models
predate this rule.)

1. Find candidates: `SSL_CERT_FILE=/etc/ssl/cert.pem python3 scripts/sketchfab_models.py search 'query'`
   (CC-BY or CC0, downloadable). Prefer scientific sources (NIH 3D, PDB, scans) when they look good.
2. Stage outside the repo with the owner's token file (never commit or print the token):
   `... sketchfab_models.py stage --token-file ~/.config/universe-scales/sketchfab-token --uid UID --output-dir /tmp/x`
3. Clean and simplify with `npx @gltf-transform/cli@4.5.0` (weld, simplify, prune, resize, quantize).
   Do not use Draco/Meshopt/KTX2/WebP: the vendored GLTFLoader has no decoders.
   Budget: ideally ≤ 1.5 MB, ≤ 60k triangles, textures ≤ 1024 px.
4. Look at it: `node scripts/preview_glb.cjs model.glb out.png` (then view the PNG), and after
   registering, `node scripts/model_lab.cjs shot /tmp/lab "Item name" --views rest,side` and `audit`.
5. Copy the GLB to `content/visualizations/models/`, add a registry entry (copy an existing
   Sketchfab entry's shape; `bytes`/`sha256`/stats come from `inspect_glb` in
   `scripts/fetch_model_assets.py`), write an honest `note`, and credit the author.
6. Check it in the browser with `?item=`, run the checks below, commit.

## Checks

```sh
node --test tests/*.test.cjs tests/*.test.mjs
./venv/bin/python -m unittest discover -s tests -p "test_*.py"   # venv deps: requirements.txt
python3 scripts/fetch_model_assets.py --verify
python3 scripts/bump_versions.py --check
node scripts/compress_web_models.mjs --check
node scripts/model_lab.cjs audit
```

## Known issues and traps

- **Dataset rebuild drift.** The full builder still changes unrelated dimensions, and
  `verify_dataset.py` fails on the pre-existing `torque.yaml` selected-count mismatch.
  Use `./venv/bin/python -m scripts.dataset.rebuild_dimension length` for a Length-only
  edit; it stages a full build and merges only the requested dimension. Do not use a
  full rebuild or restore unrelated outputs as a workaround.
- The repo is ~720 MB, mostly `images/` originals (some over 30 MB). Runtime loads thumbnails, but
  GitHub's recommended repo limit is 1 GB.
- `models.json` mixes runtime fields with provenance (hashes, processing). Keep both; the
  site only reads a few fields.
- Hidden browser panes can pause `requestAnimationFrame`; inspect the visible explorer
  after the page and camera settle, not immediately after navigation.
- Never hand-edit `?v=` numbers; run `python3 scripts/bump_versions.py`.
- Import policy is CC-BY/CC0 only (`ALLOWED_LICENSES` in `sketchfab_models.py`). The owner's chosen
  sand grain (Sketchfab 8e7caaef…, "Sand Grain scaled to 75mm") is CC BY-NC-SA, so it was not imported;
  the CC-BY Sand Atlas micro-CT grain remains. Lincoln Financial Field and the suggested Everest
  model were not downloadable. The field is now a procedural NFL-sized diagram; Everest is derived
  from Mapzen elevation tiles with Mapzen/USGS attribution.

## Session log

- 2026-09-26 (Claude): 3D distance bracket for Earth-Moon/AU (replacing the SVG overlay), `?item=`
  deep links, red blood cell rests unrotated, metallic Eiffel Tower (`environment`), procedural
  light wave for Visible Light Wavelength, recolored-Sun Betelgeuse, Virus → SARS-CoV-2 (91 nm),
  Football Field corrected to 91.44 m (100 yd), `scripts/preview_glb.cjs`, junk files removed.
  Later the same day: bracket lines switched to center-to-center with thin body outlines; hydrogen
  cloud cut at its 95% sphere (3.15 Bohr radii) with the Bohr radius marked; light wave with E (red)
  and B (blue) arrows and labels; SEM-style procedural hair; date-accurate procedural solar system
  (JPL elements); weathered Eiffel Tower; football field (Milton Frank Stadium scan); Everest as a
  block diagram on sea level; DNA deduplicated (3.4 → 0.37 MB); new Statue of Liberty item (46.05 m)
  with a cropped replica scan (`scripts/crop_glb.py`). See the git log for details.

## 2026-09-27 continuation

- SI-prefix notation is capped at three significant figures; the notation toggle
  cycles through scientific, mathematical, human-readable, and SI modes.
- Hydrogen is bounded at one Bohr radius (about 32.3% enclosed probability), and
  carbon has a labeled independent-electron 1s²2s²2p² orbital diagram. Seven
  wavelength anchors were added to Length, with separate Markdown plaques.
- The animated EM wave uses E/B unit-vector labels. The bacterium is a CC-BY
  illustrative pilose rod, with species uncertainty stated. The mitochondrion
  and football field use procedural illustrations instead of the prior cartoon
  cutaway/stadium scan. Everest uses a 602 kB DEM-derived opaque terrain block.
  The Statue of Liberty now uses a hand-modeled CC-BY asset with an illustrative
  pedestal; its 46.05 m data value still measures the statue alone.
- `node --test tests/*.test.cjs tests/*.test.mjs` passes, as does model verification.
  Python dataset and Sketchfab tests pass separately under `venv` and system
  Python respectively; the combined invocation lacks Pillow or PyYAML in one
  environment. Full dataset verification still fails on the baseline torque drift.

## 2026-09-28 (Claude)

- Model lab + content-hash versioning (see above). Precise bounds for calibration/grounding.
- Size rule applied: hydrogen and carbon are listed as diameters (106 pm, 140 pm) and drawn
  inside those spheres (32.3% and 53.8% of electron probability inside); EM waves show one
  wavelength; Statue of Liberty is e-sfera's whole monument at 92.99 m ground to torch.
  Remaining intentional exceptions: DNA (one helical turn is 1.7x its 2 nm width) and the
  virus (spikes beyond the calibrated 91 nm envelope).
- New procedural models: iron-56 nucleus (Atomic Nucleus), Milky Way (Galaxy Diameter),
  Milky Way-Andromeda distance diagram. Andromeda Distance corrected to 2.37e22 m (2.5 Mly).
- Data note for the owner: Heliosphere is listed at 2.4e14 m (about 1,600 au) although the
  heliopause is about 120 au out; left unchanged pending a decision on the definition.
- Planet labels are placed at fixed offsets and hidden by priority (no per-frame shuffling);
  model annotations fade out below 240 px and item names below 12 px text.

## 2026-09-29 (Claude)

- Camera hops between items now `glide` (fixed 0.75-1.7 s smootherstep by pixel distance) instead of the
  spring; similar-sized neighbors previously slid a whole object width almost instantly. Similar-sized
  items keep a 0.2 (was 0.08) clearance. The renderer's near plane now hugs the nearest model, which
  removes z-fighting on thin decals.
- Football field: `football-model.js` (yard numbers, goalposts, dimension brackets), merged by material.
- Procedural `organelle-models.js`: lengthwise-cut mitochondrion (17 lamellar cristae) and a pyramidal
  neuron with an animated action potential (animation registry: `model-animation.js`; live mV readout).
  The Neuron dataset text now describes the neuron plus local dendrites (about 100 um), which is what the
  model spans.
- E and B labels carry vector arrows. Pillars of Creation (NASA/STScI) added.
- Sourcing results: no usable public model exists for Orion, Tarantula or Carina nebulae, Proxima, the
  Heliosphere or the Oort Cloud (build procedurally). Geography: Manhattan (OSM + Mapzen, value corrected to 21.6 km) and
  the Panama Canal strip (8x vertical exaggeration) were added via `scripts/build_manhattan_block.py` and
  `build_panama_canal_block.py`. Skipped as inaccurate at the size rule: Great Wall (route ~3,000 km of
  21,196), Amazon, Marathon.

## 2026-09-30 (Codex)

- Goalposts now have connecting gooseneck elbows, closed ground pads and protective
  sleeves; the old support stopped short of the crossbar and stood outside the turf.
- Added Proxima's distance diagram (Gaia DR3 distance quoted by Lauer et al. 2025)
  and a 16-member Local Group scene from McConnachie's catalog. Galaxy glyphs are
  enlarged eightfold, not physically sized. Reviewed the Jan-2021 FITS subset and
  corrected WLM/NGC 6822 distances and Leo I's coordinates. References and assumptions:
  `content/visualizations/models/sources/nearby-space-models.md`.
- Added a 672 kB Orion GLB sampled from the credited NASA/ESA Hubble field. The image
  stays 13 ly across within the listed ~25 ly region; a lower bracket indicates that
  full span. Only sky-plane color/position is observed; the shallow blister depth
  is authored from O'Dell et al. 2009, not NASA's inaccessible fly-through geometry.
  Rebuild with `scripts/build_orion_model.py`; provenance is `sources/orion-model.md`.
- Fixed optional callout offsets/leader lines keep Local Group labels from collapsing
  over the central galaxies. `labelAxis: {axis, length, minPixelLength}` hides depth
  annotations until their projected span is legible; Orion uses a side-on depth cue.
- GLB packing now handles valid nonindexed point/line primitives. Model source and
  separate scientific-basis links both appear in explorer details when provided.
- Visually inspected rest/side and actual-explorer views with the model lab. All
  157 Node tests and 21 Python tests passed; model asset/hash verification passed.
  No Length data/plaque text was changed. The audit has no page/load errors; its only
  flagged resting poses remain the documented DNA/virus size exceptions.
- Luna critic final execution/accuracy scores after three visual refinement passes:
  Proxima 8/9, Local Group 7/8, Orion 9/8. Local Group's central satellite callouts
  remain somewhat crowded; inferred nebula depth is explicitly not measured geometry.

## 2026-09-30 next model batch (Codex)

- Added an 810 kB Tarantula point cloud from ESO/R. Fosbury (ST-ECF)'s CC-BY image.
  The published angular field and distance calibrate a ~951 ly viewing aperture;
  sky-plane color/position is observed, depth is explicitly authored, not tomography.
  Rebuild with `scripts/build_tarantula_model.py`; provenance is `sources/tarantula-model.md`.
- Added AU-coordinate Oort Cloud and heliosphere scenes in `outer-solar-models.js`.
  Oort shows a flattened inner component and a diffuse outer sample, not cataloged
  comets. Heliosphere is a nose-side cutaway with a radial ruler and upwind arrow;
  no downstream boundary or physical tail length is claimed. References/assumptions:
  `content/visualizations/models/sources/outer-solar-models.md`.
- Corrected two mismatched Length definitions and values: Oort now explicitly uses
  the representative upper-range 200,000 AU diameter (2.991957414e16 m); heliosphere
  uses a 240 AU nose-region proxy (3.5903488968e13 m), not a full-tail extent.
  Existing plaque prose was retained except the necessary definition fixes.
  `scripts.dataset.rebuild_dimension length` regenerated Length only.
- Diffuse clouds opt into a generated 32px soft point sprite (`model-points.js`).
  Shader/texture behavior is local and tested; the rest of the model materials remain unchanged.
- Visually reviewed rest/side and actual-explorer screenshots. The whole-Length
  audit reports 52/66 modeled, 14 photo-only, no page/load errors. Node tests: 163;
  Python tests: 24; asset verification: 45 GLBs/53 exact-name registry matches.
- Researched Cosmicflows/SDSS/Virgo scientific catalogs; no new supercluster data
  were bundled because usable selection/redistribution rights remain unresolved.
- Independent Luna critic scores (execution/accuracy): Tarantula 8/8; after a
  second visual refinement, Oort 9/8 and heliosphere 9/8. All reached the requested
  8/10 threshold. Ruler-label separation in the heliosphere is optional remaining polish.

## 2026-09-30 Carina and horizon batch (Codex)

- Added Carina as a 735 kB, 10,400-triangle image-derived surface from ESO/J. Emerson/
  M. Irwin/J. Lewis's CC-BY VISTA field. The 193 by 157 ly image stays calibrated
  within a 300 ly context bracket. It is explicitly a gently bowed 2.5D sheet,
  not a reconstructed gas-density volume; a granular point-cloud prototype was
  replaced after visual review. Rebuild: `scripts/build_carina_model.py`;
  provenance: `sources/carina-model.md`.
- Corrected Carina's erroneous 3e20 m span to an approximate 300 ly
  (2.83821914177424e18 m) from NASA, retaining its plaque except the opening
  size definition. Only Length outputs were rebuilt.
- Added a 750 kB, 9,120-triangle Observable Universe cutaway with actual WMAP
  nine-year ILC sky data. `scripts/build_observable_universe_model.py` validates
  the original Galactic NESTED FITS, averages 64 child pixels into Nside=64,
  and samples an embedded equirectangular texture with tested HEALPix mapping.
  The original 24 MB FITS is a temporary build input, not a hosted asset.
- The textured 45.6 Gly last-scattering shell and ~46.5 Gly particle-horizon
  guides retain proportional present-distance radii. The smooth amber-rimmed
  cone is an authored viewing cut, not a hole or edge in the universe. Polar
  mesh UVs preserve Galactic directions and unwrap the longitude seam. Reference:
  `sources/observable-universe-model.md`. The existing diameter is unchanged;
  qualifiers and the plaque's misleading superluminal-recession explanation
  were corrected without a wholesale prose rewrite.
- Visually inspected rest/side and actual-explorer views and iterated with Luna
  critics: Carina execution/accuracy 8/8 after three passes; horizon 8/9 after
  two. Audit: 54/66 modeled, 12 photo-only; no page/load errors. All 163 Node
  and 34 Python tests pass. Asset verification: 47 GLBs/55 exact-name matches;
  content-hash version check passes. Baseline SQLite ResourceWarnings remain.
- A CC-BY scientist-authored CF2 nearby-Universe mesh was staged outside the repo,
  but not imported: its +/-80 Mpc/h density field is not Laniakea's boundary.
  No verified CC-BY/CC0 geometry for the original 2014 basin was found. Do not
  calibrate the wider field as a Laniakea model or invent a boundary around it.

## Open work (as of 2026-09-30, after the horizon batch)

- Intentional size exceptions flagged by `model_lab audit`: DNA (one helical turn is 1.7x its
  2 nm width) and the virus (spikes beyond the 91 nm envelope).
- The CC BY-NC-SA sand grain was declined; keep the existing CC-BY grain.
- Photo-only Length items include large-scale structures, route-length geography
  and subatomic cases without well-defined hard sizes. Carina and Observable
  Universe now have explicitly diagrammatic, calibrated assets.
- Cosmicflows-4 has a downloadable Laniakea watershed grid, but its data-reuse terms
  need confirmation. Virgo/Sloan need a documented member selection and distance basis.
- Investigate the full-build dataset drift (use `scripts.dataset.rebuild_dimension` meanwhile).

## 2026-09-30 route batch (Codex)

- Added three rotatable geographic GLBs with `scripts/build_route_models.py`:
  Boston Marathon course/terrain (638 kB), partial Amazon mainstem/basin (880 kB),
  and the mapped Great Wall network on a true-sized Earth (1.15 MB). Each is
  below 1.5 MB and 34k triangles, embeds its textures, and has no decoder/runtime
  source-data dependency. Inspect with `model_lab.cjs shot` and `explorer`.
- Route/inventory length is not geographic extent. No coordinate geometry is
  stretched to the catalog value: each has a separate straightened total-length
  ruler. The Amazon's selected 3,053 km reach ends inland, not at the Atlantic;
  tributaries are separate context. The Great Wall data is incomplete community
  mapping, not the official heritage inventory or one continuous wall.
- Boston's OSM relation has one connected 265-way start-to-finish path. Its
  42.417 km road-centerline sum is not the certified 42.195 km shortest running
  line. Drape on the rendered terrain triangles, not finer DEM samples that can
  be buried by the coarse mesh. Relief is 12x and bare-earth, not road grade.
- Minimum Length definition/source fixes only: Amazon now uses the NASA/ESA
  approximate 6,400 km estimate; Great Wall uses the reported 21,196.18 km
  combined walls-and-trenches survey total, explicitly not meter-level precision.
  Marathon remains 42,195 m. Only Length outputs were rebuilt.
- Geometry/source/license/rebuild details: `sources/route-models.md`. Compact
  GeoJSON inputs live under `content/visualizations/models/sources/routes/`.
  OSM-derived inputs retain ODbL and their machine-readable derivative databases;
  these are separate from the project's CC0 quantitative facts. Natural Earth
  land is the existing `content/visualizations/land.geojson`, public domain.
- Three visual refinement passes and separate Luna critics: all final execution
  and accuracy scores 8/10. Remaining limitation: exactly edge-on terrain/rulers
  compress naturally; Amazon's inland-end label is culled in the smaller scrolling
  view but remains visible in the isolated/rest review and stated in the note.
- Verification: 163 Node tests, 42 Python tests, 50 self-contained GLBs/58 exact-name
  matches. Length audit: 57/66 modeled, no page/load errors; only the previously
  documented DNA/virus resting-size exceptions. Content-hash check passes.

## 2026-10-01 remaining Length batch (Codex)

- Added five explicit particle-scale measurement diagrams in
  `particle-scale-models.js`: derived Planck length, HERA effective quark-radius
  upper limit, proton rms charge radius, classical electron radius, and a 1 MeV
  neutrino wavelength. They do not claim solid particle boundaries. The proton
  profile is schematic and continues beyond its rms marker. Definitions and
  primary sources: `sources/particle-scale-models.md`.
- Added SDSS DR17 catalog windows for Virgo (937 galaxies, 30 kB) and Sloan
  (7,998 galaxies, 200 kB). Native coordinates stay in comoving Mpc; calibration
  uses the item's reference length, not a stretched bounding box. The cuts are
  survey windows, not structure/member boundaries, explicitly labeled on stage.
  BOSS/eBOSS use the recommended NOQSO classification/redshift/warning fields;
  legacy spectra use their regular fields. Source CSVs and exact queries are
  retained. Rebuild offline with `build_large_scale_catalog_models.py
  --catalog-dir content/visualizations/models/sources/catalogs --output-dir /tmp/x`.
- Added a 40 kB Hercules-Corona Borealis evidence diagram: actual Swift
  spectroscopic GRB directions (42 at z=1.6-2.1), a separate comoving-distance
  inset, and a calibrated reported-extent ruler. It is not invented wall geometry.
  The 16 amber events are inside the broad 2020 sky guide, not the original
  2014 one-eighth-sky membership. The explorer title says "Putative ... structure".
  The immutable October 1 catalog snapshot and extraction/bias qualifications
  are in `sources/catalogs/` and `sources/grb-structure-model.md`.
- Corrected mismatched Length definitions/values for Virgo, Laniakea, Sloan,
  the putative GRB structure and particle scales; retained existing plaque prose
  except fact/definition corrections. Renamed the misleading intrinsic
  "Neutrino" size to "1 MeV Neutrino Wavelength" and copied its original/thumbnail
  to the new slug. Rebuilt Length only, not unrelated dimensions.
- Laniakea remains photo-only. `build_laniakea_model.py` can stage the credited
  CC-BY CF4 figure as a reference preview, but its metadata is intentionally
  non-importable. A flat article figure is not a calibrated 3D basin; the public
  grid's redistribution terms remain unverified. See `sources/laniakea-model.md`.
- Added `model_lab.cjs coverage --gap 1 --json` and `model_coverage.cjs` for
  model/provenance inventory and largest adjacent log gaps. `window.modelLab.catalog()`
  exposes the same inventory. This supports planning 200-300 meaningful anchors,
  not scientific approval or artificial gap-filling. Review source rights,
  quantity definitions, calibration, rest/rotated views and actual explorer views
  before importing; popularity/votes cannot replace those checks.
- Independent Luna critics after two refinement passes: all five particle
  diagrams execution/accuracy 8/9, Virgo and Sloan 8/8, GRB diagram 8/9.
  Own visual checks used isolated/rest/side and settled production explorers.
  Corrected a caption-transform bug: Python uses Three.js intrinsic XYZ ordering
  and maps pitch/yaw/roll explicitly; regression-tested with mixed-axis rotation.
- Verification: all 170 Node and 65 Python tests pass; 53 self-contained GLBs
  and 61 exact-name registry matches verify. Whole-Length audit: 65/66 visualized,
  only Laniakea photo-only, no load/page errors. Only the documented DNA/virus
  size exceptions remain flagged. Content hashes and diff whitespace pass.
  Pre-existing SQLite ResourceWarnings and full-dataset torque drift remain.

## 2026-10-02 Angular and mobile batch (Codex)

- Angular models now bind an absolute phase to named mechanical pivots through
  `angular-rig.js`; housings, coils, brake calipers, clock faces and fixtures stay
  fixed. Downloaded a CC-BY arsdever drone motor/propeller (338 kB, 6,300 triangles).
  Added illustrative clock-hand, record-player, microwave, bicycle/car wheel,
  washer, hard-drive, blender and centrifuge mechanisms. Existing fan blades and
  NASA planet models have angular-only bindings, leaving Length poses unchanged.
  Source and representation notes live in `sources/angular-motion.md` and
  `sources/angular-machines.md`. High apparent rates freeze rather than alias;
  the fitted-time control makes their rotation visible.
- Spatial touch gestures capture one pointer immediately, preserve vertical model
  rotation, snap the camera to the finger while panning, and retain release inertia.
  Touch hover is disabled; native controls and normal page/detail scrolling remain
  separate. Rotation redraws are coalesced without discarding velocity samples.
- All explorers have a fullscreen control: native element fullscreen where supported,
  an immersive fixed-viewport fallback otherwise. Escape, browser exit and
  mode/dimension changes restore overflow and scroll. Mobile toolbar rows and
  bounded detail panes keep controls reachable.
- Renderer resizing now happens only when dimensions change; projected picking
  hulls are cached by transform/viewport, using a combined projection matrix.
  Coarse-pointer devices cap rendering at 1.5 device pixels per CSS pixel and
  galaxy clouds at 4,500 points, retaining their structure and calibration. Mobile
  Chromium Milky Way rotation CPU render times fell from about 4.2 ms to 1-2 ms;
  this is not a physical-phone frame-rate guarantee.
- Reusable model-lab `angular`, `mobile` and `performance` commands exercise the
  production renderer. All 22 modeled angular labels passed rotor, fixed-fixture,
  pivot and high-rate checks; an independent visual critic rated execution 8/10
  and accuracy 9/10. No dataset values or plaque prose were changed in this batch.
- Every GLB, including the new drone, verifies. Full asset verification still fails
  on a pre-existing committed `licenses/kenney-food-kit.txt` provenance checksum
  mismatch; the license file and its lock entry were not changed here.
- Final checks: 198 Node tests and 11 Sketchfab Python tests pass; the mobile lab
  passes 13 touch/fullscreen/lifecycle checks with no page errors. Content hashes
  and diff whitespace checks pass. Chromium touch emulation is verified; actual
  iOS/Android hardware testing remains necessary.

## 2026-10-15 session (Claude + Codex): wonder pass

Models (all checked in the real explorer with model_lab):
- Nebulae as 3D glowing volumes from real photos: Orion (Hubble + KPNO wide image; O'Dell 2009 /
  Pabst 2019 geometry), Carina (NOIRLab/N. Smith), Tarantula (ESO), Crab (Hubble; prolate filament
  shell), Ring (Webb; barrel seen end-on), Pillars (STScI 3D mesh wearing Hubble's image).
  Pipeline: scripts/nebula_volume.py + build_nebula_volumes.py (crab/ring/orion/carina/tarantula),
  build_pillars_model.py. Sprites are calibrated so the front view reproduces the photo
  (tests/test_nebula_volume.py). `pointSize.conserve` keeps brightness when capped/thinned.
- Also from real catalogs: Local Group (74 McConnachie galaxies + M31 gas halo + MW dark halo,
  build_local_group_model.py), Virgo Supercluster (869 2MRS galaxies, build_laniakea_galaxies.py
  --region virgo), Pleiades (1,280 Gaia members, build_pleiades_model.py), Andromeda (KPNO image on a
  77-degree disk, build_nebula_volumes.py andromeda). New items Muonic Hydrogen Atom and Weak Force
  Range (procedural, atomic-models.js / particle-scale-models.js); Length caps now 300/320.
- Milky Way (NASA/JPL concept + 26k 3D stars), Laniakea (11,733 real 2MRS galaxies,
  build_laniakea_galaxies.py), Hercules-Corona Borealis (reported region as a light-cone slab,
  build_hcb_lightcone_model.py), Electron (field-energy picture of r_e), Compton wavelengths
  (electron/muon/proton/tau), Human Height (Renderpeople photoscan, CC BY).
- From Codex jobs: Neuron (NeuroMorpho NMO_109111 with axon + action-potential wave; item now
  0.8 mm), Fruit Fly Brain (2,200 FlyWire neurons, CC BY Zenodo deposit; 0.8 mm), angular models
  (34/42 observations animated), Mitochondrion (OpenOrganelle FIB-SEM, item now 4.3 um,
  build_em_mitochondrion.py; procedural override removed).
Data:
- Length now has 255 items (Codex items job + review). Pillars of Creation fixed to 5 ly.
  New photos are credited in images/credits/length.json (CC BY / CC0 / PD only).
- 25 items still show a gray placeholder; queued for Codex (images2 / space3d / bio3d / earth3d).
  Those worktrees branch from a15f1ff, before the later model commits: expect version-hash and
  models.json conflicts when merging (resolve as described below).
Tools: scripts/repair_glb.py (validator fixes); asset lock records Kenney licenses as stored (LF).

Codex workflow (the owner has spare Codex capacity):
- Worktrees in ../universe-scales-codex/<job> on branches codex/<job>; briefs in
  ../universe-scales-codex/briefs (common.md + <job>.md); run with ../universe-scales-codex/run.sh <job>
  (codex exec, workspace-write sandbox with network). The sandbox blocks git commits and Chromium:
  the lead commits each worktree, runs model_lab on it, then merges into main. Version-hash merge
  conflicts: keep either side and rerun scripts/bump_versions.py. models.json conflicts: keep main's
  and re-register from handoff/<job>/<id>.entry.json. Registering needs the dataset item to exist.
- Round 2 (2026-10-16, merged): earth3d (14 models), bio3d (9 PDB/COD molecules), space3d (29 NASA
  bodies/spacecraft + MOLA terrain; no report, Codex hit its usage limit), images2 (17 photos).
  The lead browser-checked every model (model_lab shots; extents 0.8-1.3x) before merging.
  129 of 257 Length items now have models; 6 still have no photo.
- Round 3 (merged 2026-10-16): space3d2 (15), earth3d2 (7; caveat labels hidden via
  presentation.remove_nodes, display labels plain), bio3d2 (12; OpenAI's bio filter refused a brief
  that listed viruses/bacteria, so keep microbes out of Codex briefs), images3 (4 CC0 diagrams plus a
  review of every Length photo: see handoff/images3/REPORT.md for wrong-subject findings).
  163 of 258 items now have models. Merge helper used: a script that keeps main's models.json /
  validation.json, union-merges sketchfab-length.json, appends AGENTS.md sections and re-registers
  handoff entries.
- Round 4 (merged 2026-10-16; Codex hit its usage limit after ~20 min, three jobs without reports):
  images4 (16 wrong-subject photos replaced, 9 added), earth3d3 (7), terrain3d (9 DEM models),
  space3d3 (15 diagrams; found Sun-Neptune stored in km, fixed to 4.515e12 m), micro3d (4 kept; six
  bare primitives left out because their photos/diagrams explained more). Lead added T4 phage and
  mimivirus (Sketchfab CC BY) and a Mycoplasma schematic (scripts/build_mycoplasma_model.py): OpenAI's
  bio filter blocks microbe briefs. 201 of 258 items modeled.
- Round 5 (merged 2026-10-18), under the owner's Codex-only public-data rule (see "Adding or replacing
  a model"): earth3d4 (fruit fly micro-CT, a T. rex replica scan scaled to SUE), terrain3d2
  (Appalachian Trail, El Reno, Chicxulub gravity), deepsky3d (Gaia LMC and Omega Centauri, Edenhofer
  dust Orion Arm, 2MRS Local Void, SDSS Bootes Void). Lead rejected after WebGL review: Mount Thor
  (DEM reads as a draped sheet), Hunga Tonga (sparse floating stereo samples) and the BOSS BAO slice
  (141 points read as noise); their builders keep them in `UNREGISTERED` with pinned inputs. Dataset
  wording fixed for Bootes Void (H0 = 50 convention) and Porphyrion (6.43 Mpc projected, ~7 Mpc total,
  checked against arXiv:2411.08630). 211 of 258 items modeled. Each job's REPORT.md lists what it
  searched for the 47 photo-only items; most lack openly licensed scans or data, so further models for
  them are Claude's to build (procedural is allowed for Claude, not Codex).

## 2026-10-16 radial Length explorer (Claude)

- journey.js `radialLayout`/`radialPlacement`/`radialFocus`: Scale-of-the-Universe layout. Each item
  sits at a fixed position whose distance from the center is proportional to its size (golden-angle
  directions; deterministic search over nearby angles and radii so boxes, including labels, of items
  within 60x in size never overlap; cached per item set and aspect). The camera only zooms; the
  selected item is the one at the camera's scale; hops glide the zoom. Used for Length only
  (spatial.js `radial`); area/volume/counts keep the linear layout. tests/radial-layout.test.cjs.
- Labels: readable minimum (11 px), max 26 px, fade in from 28-56 px objects, greedy collision culling.
  Objects under 14 px show photos instead of loading 3D models.
- Clip planes use a per-model bounding sphere (models.js boundRadius); additive glow writes
  premultiplied color with alpha = brightness (model-points.js) so Safari/Firefox show it.
- Note: the Hindenburg model keeps its historical swastika tail markings; the owner may want them
  removed. The 747 carries an Air China livery from the CC BY source.

Open questions for the owner: CF4 Laniakea basin mesh rights (unused; galaxies used instead);
alternative human models (X-ray skeleton, walking woman) available on request; public repo history
still contains an email address (removing it needs a history rewrite).
## 2026-10-16 bio3d worktree handoff

- Nine CC0 coordinate-derived assets add C60, graphite interlayer spacing,
  actin, nucleosome, spike ectodomain, microtubule, yeast ribosome, human nuclear
  pore scaffold and TMV. Native model units are nm, with explicit physical
  `reference_size` calibration. Do not normalize their bounding boxes to 1.
- Offline builders: `scripts/build_bio3d_models.py` and
  `scripts/build_graphene_spacing.py`. Source refresh is separate:
  `scripts/prepare_bio3d_sources.py`. Compact pinned coordinates, deposited
  assembly transforms and citations live in `models/sources/bio3d/`.
- `scripts/audit_bio3d_models.mjs` uses the actual vendored GLTFLoader and checks
  normalized geometry; `scripts/preview_bio3d_cpu.py` renders labeled CPU
  rest/side previews. These do not verify WebGL, perspective or mobile UI.
- Actin/microtubule/TMV ends are authored cuts; spike lacks the unresolved stalk;
  NPC is an integrative C-alpha scaffold envelope. Full notes, skipped items,
  final entry JSONs and integration checks: `handoff/bio3d/REPORT.md`.
- No dataset/exports/images changed. Browser and commit checks remain for the
  lead outside this sandbox. All nine new GLBs validate without errors/warnings;
  full validation encounters 17 existing non-unit normals in the unchanged
  `em-mitochondrion-jurkat` asset, owned by the mitochondrion job.

## 2026-10-16 earth3d2 handoff

- Added seven Length assets: African elephant and sperm-whale artistic exteriors,
  an original dimensioned Ever Given, Golden Gate **main span only**, Arecibo's
  **pre-collapse reflector only**, FAST's **nominal spherical reflector only**,
  and a true-relief Kilimanjaro **summit window above sea level**. No existing
  models replaced and no dataset/exports/images/runtime JS/CSS edits.
- Offline builders: `build_earth3d2_structures.py`, `build_earth3d2_ship.py`,
  `build_earth3d2_terrain.py`. Imported animals use the Python bind-pose bake and
  JS optimization in `prepare_earth3d2_imports.*`. The JS tool takes an optional
  `elephant` argument to preserve its original base color/textures. Regenerate
  tangents after skin baking. `display_label` belongs at registry top level.
- The elephant measures Y because its neutral pose's highest point is the withers,
  not the head; rest is almost frontal. Broadside body length is naturally larger
  than shoulder height. Kilimanjaro's sea-level walls are arbitrary display cuts,
  not real cliffs or the mountain's base. Telescope panel patterns are illustrative.
- Seven GLBs under 3 MB, zero validator errors/warnings; all CPU resting extents
  within 0.6–1.3×. Node: 225 passing; Python: 104 tests with one existing skip.
  All assets and version references verify. Browser/commit sandbox failures were
  not retried per the lead. CPU previews are not WebGL approval; production shots,
  size/picking/grounding audit, actual explorer and mobile review remain pending.
- Final entries, sources, deferred targets, integration and review details:
  `handoff/earth3d2/REPORT.md`. Official SUE scan is CC BY-NC and was excluded.

## 2026-10-18 terrain3d2 handoff

- (Lead: Thor and Hunga were later unregistered, see round 5 above.) Five direct public-data additions: Mount Thor terrain, the NPS Appalachian
  treadway over relief, an NWS El Reno damage-survey crop over USGS terrain/NAIP,
  measured NASA Hunga Tonga stereo cloud tops, and a Chicxulub gravity-anomaly
  surface. Ten other targets were skipped with specific source/calibration
  reasons in `handoff/terrain3d2/REPORT.md`. No dataset/exports/images/runtime
  JS/CSS changes; no invented rulers, blocks, walls, traces or plume volume.
- Offline builder: `scripts/build_terrain3d2_models.py`; `--prepare` optionally
  acquires sources (NASA preparation alone needs netCDF4). Pinned grids, original
  vectors, requests and rights metadata: `models/sources/terrain3d2/`.
- Thor's height map cannot resolve its overhang; Hunga intentionally retains
  sparse retrieval gaps; El Reno shows damage coverage, not a funnel-width
  boundary. Chicxulub's plotted vertical coordinate is 500 display m/mGal,
  **not crater depth**. The trail is the June-2023 alignment, not a 2024 inventory.
- Existing audit/CPU scripts now accept the new handoff: `node
  scripts/audit_terrain3d_models.mjs terrain3d2` and `./venv/bin/python
  scripts/preview_terrain3d_cpu.py --job terrain3d2`; original defaults unchanged.
- Five GLBs below 2.34 MB / 42k triangles, zero validator errors/warnings.
  Vendored-loader CPU resting extents pass 0.6–1.3×; all final rest/quarter CPU
  previews were viewed. Node: 228 passing; Python: 145 run, one skip. Asset and
  version checks pass. Full validation has zero errors and existing warnings in
  nine unchanged assets. Browser/mobile/production audit remain for the lead;
  known Chromium/git sandbox limits were not retried. Work is uncommitted.

## 2026-10-18 deepsky3d handoff

- (Lead: the BAO slice was later unregistered, see round 5 above.) Six additions from public data: inclined Gaia LMC candidates, bright Gaia Omega
  Centauri members on an explicitly flat distance plane, Edenhofer's actual local
  3D dust grid for Orion Arm, 2MRS Local Void and SDSS Bootes/BOSS BAO sections.
  No synthetic objects, depth, rulers or boundary shapes. Existing models untouched.
- Offline builder: `scripts/build_deepsky3d_models.py`; source preparation:
  `prepare_deepsky3d_sources.py` and `prepare_deepsky3d_dust.py`. Pinned numeric
  sources, original hashes and dust FITS byte-range hashes: `sources/deepsky3d/`.
  Dust acquisition uses exact source ranges rather than the entire 15.66-GB FITS.
- Native physical coordinates are calibrated by explicit `reference_size`, never
  stretched to the bounding box. Bootes retains its source's historical H0=50
  convention; BAO is a real catalog sample at the separation scale, not a shell.
- Six GLBs total 781 kB, each below 0.4 MB, with zero validator errors/warnings.
  Node: 228 passing. Python: 149 run, one existing skip. Assets/versions pass.
  All CPU rest/quarter/small previews viewed and vendored-loader extent checks pass.
  These do not certify WebGL, production size audit, radial explorer or mobile.
- Final entries, skipped-source research, exact Bootes/Porphyrion wording fixes
  and review limits: `handoff/deepsky3d/REPORT.md`. No dataset/exports/images or
  runtime JS/CSS changes. Browser/git sandbox restrictions were not retried;
  changes remain uncommitted for the lead. No shared-venv dependencies installed.

## 2026-10-23 upgrade3d handoff

- Reviewed 32 illustrated Length targets; only Basketball was replaced, using
  robin.sculac's CC-BY 3DF Zephyr photoscan. It retains the photographed wear,
  colors and proportions, uniformly calibrated to the representative catalog
  diameter; the source's own specimen size is unknown. No new geometry authored.
- Import: `scripts/prepare_upgrade3d_imports.mjs`; vendored-loader audit:
  `scripts/audit_upgrade3d_models.mjs`; old/new CPU comparisons:
  `scripts/preview_upgrade3d_cpu.py --old-model OLD.glb`. Source pins and full
  per-item search/skip decisions: `handoff/upgrade3d/REPORT.md`.
- Final scan is 434 kB / 16,472 triangles, with zero validator errors/warnings
  and 1.000x CPU resting extent. Titanic already has a black upper hull.
  Football Field's procedural override still precedes its stored scan; unchanged.
- Node: 236 passing; Python: 161 run, one existing skip; all 202 GLBs / 212
  matches and version hashes verify. Full validation has no errors and existing
  warnings in nine unchanged assets. No dataset/images/runtime JS/CSS edits.
  Browser and git sandbox limits were not retried per the lead; changes remain
  uncommitted, with production WebGL/explorer/mobile review for the lead.

## 2026-10-23 retry3d handoff

- Registered M87 Jet as a direct XJET HST/WFPC2 FITS sky-plane intensity map:
  9,689 original pixels, zero inferred depth, 156 kB, 1.041× resting extent.
  Source WCS/physical scale, public-domain grant, display cuts and date mismatch
  are documented in `sources/retry3d-m87-hst-map.md`; no jet volume was invented.
- `build_retry3d_m87.py` rebuilds/registers that map offline. The separate
  `build_retry3d_models.py` prepares NOAA ETOPO 2022 Baikal/Mauna Kea surfaces
  but deliberately does not register them: vertical ranges are faithful while
  overall footprints exceed the size rule. Axis/framing proposals, all 25 target
  searches and a rejected new Giza scan are in `handoff/retry3d/REPORT.md`.
- `preview_retry3d_cpu.py` and `audit_retry3d_models.mjs` supply CPU review and
  actual vendored-loader checks. All three GLBs validate without errors/warnings;
  236 Node tests and 167 Python tests (one existing skip) pass. Browser review
  and commit remain for the lead under the brief's known-sandbox instructions.
  No runtime, dataset, exports or image files changed.

## 2026-10-29 volume3d source imports

- Four independent Volume entries add five exact matches: Arkify's sugar-cube
  scan, NIAID influenza/SARS-CoV-2, and renderartestudio's tub for both bathtub
  labels. Coverage is 29/55; all 31 prior gaps are dispositioned in
  `handoff/volume3d/ledger.json`. Existing entries and Length calibration remain
  unchanged; SARS-CoV-2 reuses its existing binary.
- Only sugar is enclosed-volume calibrated: its scanned exterior is a closed
  bulk envelope. Four tiny reversed internal pore shells are excluded, with
  per-vertex containment checks. Virus cutaways/spikes and tub capacity use the
  brief's explicit equivalent-span fallback, not a mesh-volume measurement.
- Rebuild: `prepare_volume3d_imports.mjs STAGED_DIR MODULE_ROOT`; register/check:
  `register_volume3d.mjs [--check]`; loader audit: `audit_volume3d.mjs`.
  Three new binaries total 3.20 MB; each is below 1.2 MB. Source records,
  acquisition pins, final entries, CPU previews and limits: `handoff/volume3d/REPORT.md`.
  Browser/mobile review and commit remain for the lead per this round's brief.

