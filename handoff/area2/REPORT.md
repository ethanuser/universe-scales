# area2

Eight original flat PNGs prepared (74,078 bytes total), numerically calibrated and
visually reviewed on light/dark backgrounds. **Staged, not registered:** the current
Area loader overwrites all PNG dimensions with the planetary projection rectangle.
Publishing these entries now would distort the diagrams and invalidate their areas.
No runtime, dataset, export, model, CSS or HTML files were changed.

## Integration required from the lead

In `js/experiences/area-maps.js`, `Catalog.load()` currently executes
`else [entry.width, entry.height] = sphereDimensions` for every PNG. Retain supplied
finite positive dimensions, using `sphereDimensions` only for legacy entries without
dimensions. Then run `node scripts/register_area_maps.cjs` and its `--check` mode.
The register script now tests the actual loader in isolation and includes all eight
staged entries automatically once it supports their dimensions. Until then it emits
an explicit warning and preserves the existing 17 maps. Production/mobile browser
review remains for the lead after that fix; no claim of runtime approval is made.

## Prepared diagrams

Areas are m². Δ is `(listed / source footprint - 1) × 100`; the applied linear scale
is its square-root equivalent, recorded precisely in each entry's note. Source
dimensions and all markings scale together. PNG paths are under
`content/visualizations/area-maps/diagrams/`.

| Item / PNG | Opened primary source and dimensions | Listed / source area | Δ area; Δ length | Bytes |
| --- | --- | --- | --- | ---: |
| Credit card / `card.png` | [ISO/IEC 7810:2019](https://www.iso.org/standard/70483.html), definition 3.5 / Fig. 1: 85.60 × 53.98 mm; radius 3.18 mm (midpoint of permitted 2.88–3.48 mm). [ISO/IEC 7816-2 Fig. 2](https://cdn.standards.iteh.ai/samples/26536/9c62faa19a9e4d128488d698a55905b5/ISO-IEC-7816-2-1999.pdf) fixes contact locations. | 0.004998 / 0.00461200744 rounded (rectangle 0.004620688) | +8.3693%; +4.1006% | 6,017 |
| Smartphone / `phone.png` | [Apple iPhone 16 Plus drawing](https://developer.apple.com/download/files/accessories/dimensional-drawings/iphone-16-plus.pdf), sheet 1: 71.21 × 154.34 mm active envelope; source corner contour and sensor hole. [Maker specification](https://support.apple.com/en-us/121030). Catalog names no device; this is an explicit example. | 0.011 / 0.01079620116 | +1.8877%; +0.9394% | 8,954 |
| A4 / `a4-sheet.png` | [ISO 216:2007 Table 1](https://cdn.standards.iteh.ai/samples/36631/c0883203ea25445c9992bb09343620c5/ISO-216-2007.pdf): 210 × 297 mm. Plain sheet. | 0.0624 / 0.06237 | +0.0481%; +0.0240% | 4,481 |
| Parking / `parking.png` | [Thurrock Council](https://www.thurrock.gov.uk/householder-planning-applications/plans-and-drawings-%E2%80%93-parking): 2.5 × 5 m standard bay. Illustrative paint; no aisle. | 12.5 / 12.5 | 0%; 0% | 3,674 |
| Tennis / `tennis.png` | [ITF Rules 2026](https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf), Rule 1 / Appendix IX: doubles 23.77 × 10.97 m, singles width 8.23 m; service lines 6.40 m from net. | 260.9 / 260.7569 | +0.0549%; +0.0274% | 3,456 |
| Basketball / `basketball.png` | [FIBA Rules 2024 v1.0a](https://assets.fiba.basketball/image/upload/documents-corporate-fiba-official-rules-2024-v10a.pdf), Art. 2 / diagrams 1, 3: 28 × 15 m inside boundary paint; regulation arcs, lanes, free-throw/rebound marks, board/ring plan symbols. External markings omitted. | 420 / 420 | 0%; 0% | 27,523 |
| American football / `football.png` | [NFL Rulebook 2026](https://operations.nfl.com/rules-officiating/2026-nfl-rulebook), Rule 1 and field-marking instructions: 360 × 160 ft, including two 10 yd end zones; NFL hash spacing and yard/goal line widths. External border omitted. | 5351 / 5351.215104 | −0.0040%; −0.0020% | 7,960 |
| Soccer / `soccer.png` | [IFAB Law 1, 2026/27](https://www.theifab.com/laws/latest/the-field-of-play/): representative 105 × 68 m within permitted international dimensions; regulation penalty/goal areas, spots, circles, arcs and 12 cm paint. | 7140 / 7140 | 0%; 0% | 12,013 |

Bezel, run-off and other external context are omitted so they cannot inflate alpha
coverage. A visible bezel as a separate unmeasured layer would require runtime
support. Original styling is CC0; referenced standards/drawings retain their rights.
No source page artwork is bundled. Phone coordinates are pinned to the source PDF
hash and reproducible with `prepare_area_diagram_phone.py`; its polyline height is
154.3451 mm, 0.0051 mm above the rounded printed dimension. No axis stretching.

## Excluded

- **A5 sheet:** ISO 216 Table 1 gives 148 × 210 mm = 0.03108 m². Listed 0.0155 m²
  is 50.13% smaller (approximately A6), exceeding the 10% limit. No diagram shipped.
- **Laptop screen:** no device is named. The opened [Apple 11.6-inch MacBook Air
  specification](https://support.apple.com/en-mo/112439) gives 16:9, about 0.0370951 m²;
  listed 0.025 m² is 32.60% smaller. It does not support a representative modern
  laptop diagram at this value. No arbitrarily chosen screen or bezel shipped.
- **Postage stamp:** no issue is named. The opened [USPS Bobcat technical
  specification](https://about.usps.com/postal-bulletin/2015/pb22406/html/info_009.htm)
  gives full stamp size 0.87 × 0.98 in = 0.000550063416 m²; listed 0.0004 m² is
  27.28% smaller, before perforation detail. Its *printed image* is only
  0.73 × 0.84 in: using that as the perforated face would conflate two measurements.
  No invented 20 × 20 mm stamp/perforation standard shipped. Other issues may qualify;
  this was a bounded source review, not proof none exist.
- Optional Central Park not pursued. Manhattan and Rhode Island remain absent.

## Verification

- `node --test tests/*.test.cjs tests/*.test.mjs`: **272 passed**.
- `./venv/bin/python -m unittest discover -s tests -p "test_*.py"`:
  **172 run, OK, one existing skip**.
- `./venv/bin/python scripts/build_area_diagrams.py --check`: **pass**, byte-exact rebuild.
- `./venv/bin/python scripts/prepare_area_diagram_phone.py /tmp/area2-sources/phone.pdf --check`:
  **pass**, pinned source/contours.
- `node scripts/register_area_maps.cjs --check`: **pass**, 17 active maps; explicit
  eight-diagram runtime-compatibility warning.
- New tests inspect delivered PNG alpha directly, hashes, source footprint area,
  aspect ratios, transparent perimeter, card corners, phone cutout and safe registration.
  Weighted alpha × normalized rectangle = **1.000000000** for every PNG; rasterized
  source areas differ from analytic/source contours by at most **0.075%**.
- All eight PNGs reviewed in light/dark contact sheets; full-size football and basketball
  markings inspected. `git diff --check`: **pass**. No push/merge/rebase performed.

## Commit blocked by sandbox

The authorized `git add` failed before staging: the sandbox denied creation of
`/Users/ethan/Documents/GitHub/universe-scales/.git/worktrees/area2/index.lock`
(`Operation not permitted`). No commit was created and the restricted write was
not retried. All changes remain in this worktree for the lead to commit. The
pre-existing untracked `venv` symlink is not part of the change. Suggested commits:
assets/builders/source records, then registration guard/tests/docs, each ending with
`Co-Authored-By: Codex <noreply@openai.com>`.
