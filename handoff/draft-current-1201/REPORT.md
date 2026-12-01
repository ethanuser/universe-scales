# Current display and source pass

## Result

Current now has 44 drafts across 44 displayed items, up from 43 drafts across 44 items. The railgun stub used a representative value without a named measurement or a defined pulse statistic. It remains in the corpus under `obs:current:entity-railgun-current` with `needs_source` and hidden display status. The requested railgun plaque remains undrafted.

The new `obs:current:entity-nstx-plasma-current` plaque explains the current flowing in the plasma itself and its role in magnetic confinement. It occupies the same position on the scale as the former stub. The other 43 displayed entries match the previous exports field for field.

## Values and sources

| Record | Previous value | New value | Source and status |
| --- | --- | --- | --- |
| Railgun pulse current | Legacy chart value of 1,000,000 A | Hidden. The stored value is still 1,000,000 A. | Existing secondary citation retained as provenance. The row is marked `needs_source`. |
| NSTX plasma current | New observation | 1,000,000 A | Ono and the NSTX Team report that the original National Spherical Torus Experiment reached its 1 MA plasma-current design target on December 14, 1999. See the abstract and Fig. 2. [PPPL report 3445](https://bp-pub.pppl.gov/pub_report/2000/PPPL-3445.pdf#page=3) |

The contemporary lab account describes the compact plasma shape and the current's contribution to the confining field. It gives the prior spherical-tokamak record, 310,000 A, supporting the plaque's comparison. The plaque links the first use of *tokamak* to the DOE explainer. [PPPL milestone account](https://w3.pppl.gov/communications/archive/Hotline/hotline_21%2806%29.pdf#page=1), [DOE tokamak explainer](https://www.energy.gov/science/doe-explainstokamaks)

## Rebuild and checks

From the repository root, run `/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension current`, then `node scripts/build_status.cjs`. The scoped rebuild and its `--dry-run` validation passed. This pass touched only Current authoring data, its Markdown plaque, generated exports and status, and the handoff. There are no model or image changes.

- `node --test tests/*.test.cjs tests/*.test.mjs` passed all 326 tests.
- Python unittest discovery ran 195 tests with one skip and no failures.
- `scripts/dataset/verify_dataset.py --skip-determinism` passed. The determinism mode invokes a full rebuild, so scoped staging and export comparisons were used here.
- `scripts/dataset/audit_content.py --dimension current` found zero issues across 44 displayed observations.
- Scope assertions verified the display swap in both frontend YAML copies and the dimension JSON, the preserved railgun ID and both values in the two SQLite files, and preservation of unrelated JSONL rows.
- `node scripts/build_status.cjs --check`, `scripts/bump_versions.py --check`, and `git diff --check` passed.

## Open questions

The draft awaits owner review. The legacy railgun record remains unresolved as a measurement.
