# Description Content

This directory stores long-form item descriptions separately from the structured dataset.

The structured dataset under `dataset/raw/` should focus on values, units, sources, identities,
derivations, and selection metadata. Prose belongs here because it is interpretive editorial
content rather than the measured or derived value itself.

## File Format

Use one Markdown file per described item:

```text
content/descriptions/<dimension>/<item-slug>.md
```

Each file starts with YAML frontmatter:

```markdown
---
dimension: duration
item_name: All Human Hours Ever
summary_short: The total conscious time spent by every human who has ever lived.
content_status: curated
---

The main museum-plaque description goes here.
```

The Markdown body becomes `description_medium` in the generated SQLite, JSON, and frontend
exports. Keep formulas, source figures, assumptions, and conversion notes in structured dataset
fields rather than in the body text.

## Citations and Derivations

A description can cite its sources inline and carry its own derivation. Both go in the front
matter under `facts:` (which merges into the item's `facts`), and the body marks each cited claim
with `[^n]` right after the sentence's closing punctuation:

```markdown
---
dimension: energy
item_name: Jet Flight (per passenger)
content_status: curated
facts:
  citations:
    - id: 1
      tier: report        # standard | review | primary | report | reference | encyclopedia | news
      publisher: ICCT
      year: 2020
      title: "CO2 emissions from commercial aviation: 2013, 2018, and 2019"
      url: https://example.org/report.pdf#page=12   # the exact place: #page=N or #:~:text=
      locator: Table 6
      quote: "Exact words from the source"          # verbatim only; otherwise use figure
      figure: 96 g CO2 per revenue passenger-km     # the figure taken, in our words
  derivation:
    - 'E = 121.5\,\text{kg} \times 44.1^{[2]}\,\text{MJ/kg} \approx 5.4\,\text{GJ}'
---

The share comes to about 5.4 gigajoules.[^1]
```

In the item panel each `[^n]` becomes a numbered link that opens that source under its sentence.
A bar under the prose opens the derivation (Σ: `derivation` lines as display LaTeX, marking each
input with its citation number like `0.096^{[1]}`), the sources, and the assumptions. Items without
`citations` or `derivation` fall back to `item.source` and the stored source trace, so the bar
works for every item. The chart's hover tooltip drops the markers. See `js/item-evidence.js`.

More `facts:` fields used by the rewritten items:

- `assumptions: ['Sentence.', ...]` fills the Assumptions fold (otherwise the source trace's basis).
- `interactive: <key>` mounts a small figure. A paragraph of just `[^figure]` in the body places it
  inside the prose, at the point the text leads into it; without one it follows the prose. Keys are registered
  in `js/item-interactives.js` or `js/interactives/*.js` (the length pilot is in
  `js/interactives/length-pilot.js`). A figure shows meaning, mechanism or variation, never the
  size the explorer already shows.
- `interactive_sources:` the sources behind the figure and its caption, same fields as
  `citations`. They are numbered after the citations, listed in Sources, and shown in the
  figure as superscripts that open in place. `for:` names the part of the figure a source
  supports (an element the figure marks `data-cite-for`, e.g. `wave`, `hole`, `lhc`); without it
  the superscript goes after the figure's last label.
- `derivation:` may also be worked steps, each `{say, tex, cite}`: a plain sentence (inline `$math$`
  allowed), a display equation (use `aligned` with one step per row so it fits a narrow card), and
  the citation numbers it uses. Planck length is the example.
- `uncertainty: {standard: <value in the base unit>, cite: n}` adds, when the units list is open,
  every digit of the value with the uncertainty in brackets (CODATA's concise form,
  0.000 … 016 162 55(18) m), the standard uncertainty and the relative standard uncertainty.
- In the derivation, assumptions and 3D model note, `[^n]` (or a step's `cite`) is a superscript
  that opens the Sources box at source n. In the prose, cite with superscripts and keep inline
  links for jargon that a reader may need defined (they go to a definition page).
- Numbers with units in the prose go in a quantity token, `[[1.6e-35 m]]`, so they follow the
  number format chosen in Options (Powers, Scientific, Words, Prefixes) with as many significant
  figures as written. A concise uncertainty is kept, `[[1.616255(18)e-35 m]]`; compound units
  use `^`, `[[6.67430(15)e-11 m^3 kg^-1 s^-2]]`. Citation `figure:` lines use the same tokens.
  Years and counts that are words stay plain text. Derivation LaTeX stays as
  written.
- `measurements:` data a figure plots, for example the proton radius determinations (`label`,
  `year`, `value_fm`, `sigma_fm`, ...).

The pilot that rewrote the five smallest length items (prompts, Codex fact sheets, Gemini drafts
and the `assemble.py` that writes these files) is kept in `handoff/pilot-length-5/`.

## Current Role

These files are loaded by `scripts/dataset/raw_loader.py` after any legacy JSON content files,
so Markdown descriptions take precedence.

