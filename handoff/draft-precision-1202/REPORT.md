# Precision draft pass, 2026-12-02

## Scope and outcome

Promoted **Consumer blood pressure cuff** to Draft with a plaque explaining the clinical comparison and how an oscillometric monitor estimates blood pressure. Precision now has 23 of 23 displayed items at Draft and zero owner reviews. The display name and observation ID were preserved. The scoped rebuild reorders the cuff by its new value and updates selection rationale and nearby examples in the Precision writer data.

## Value change and sources

| Item | Old fraction | New fraction | Basis |
| --- | ---: | ---: | --- |
| Consumer blood pressure cuff | 0.02 | 0.0642 | Peprah, Lee and Persell report a 7.7 mmHg standard deviation across 255 paired systolic differences for the Omron BP7450 in 85 adults. Dividing by a fixed comparison pressure of 120 mmHg gives 0.064166…, rounded to 0.0642. [Clinical validation study, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9957726/#Tab3) |

The study used sequential same-arm comparisons against calibrated mercury readings. The plaque gives the 0.5 mmHg mean difference separately from the 7.7 mmHg spread. The denominator is a catalog choice. The spread was pooled across reference pressures from 83.5 to 207.5 mmHg. Northwestern University investigators carried out the study with funding from Omron. [Study methods, Table 2 and funding](https://pmc.ncbi.nlm.nih.gov/articles/PMC9957726/)

The plaque's link on oscillometry points to Chandrasekhar et al.'s analysis of how automatic cuffs infer blood pressure from the changing amplitude of pulse-driven cuff pressure oscillations. [Oscillometric blood pressure estimation study](https://pubmed.ncbi.nlm.nih.gov/31824333/)

## Rebuild and verification

This job covered data and prose. No model or image assets were required.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension precision
node scripts/build_status.cjs
```

- Node suite passed all 326 tests. The Python suite ran 195 tests with one skip.
- The dataset verifier passed with `--skip-determinism`, in keeping with the scoped rebuild requirement.
- The Precision prose audit found zero issues across 23 observations. Source triage found five existing incomplete traces elsewhere in Precision and a complete trace for the cuff.
- The scope check against HEAD confirmed the same 25 raw subject keys and 23 displayed IDs, with only the cuff's authoring record and displayed item changed. It also confirmed matching site and frontend YAML, consistent JSON and SQLite values and prose, intact SQLite foreign keys, and Draft status from the site's own classifier.
- The status freshness, asset version reference and whitespace checks passed.

## Open questions

The job uses the existing roster. The fixed 120 mmHg denominator lets the chart express the study's spread as a fraction. A benchmark for the spread specifically at 120 mmHg or for other devices would require data that resolve those cases.
