# Cell Count draft pass

2026-11-30

Cell Count went from 16 of 19 displayed entries at Draft to 20 of 20. The three requested stubs now have sourced plaques and retain their observation IDs. The oak and whale labels changed to identify their scope, so links using the old exact item names need the new labels. Human immune cells fill the gap between total brain cells and circulating red blood cells.

## Value changes

| Original item | Previous value | Displayed value | Basis |
| --- | ---: | ---: | --- |
| An E. coli culture in one milliliter | 1 billion cells | 1.1 billion cells | The second MG1655 row of Table 1 gives 11.0 ± 1.1 × 10⁸ cells per milliliter per optical-density unit. The plotted count is for a 1 mL reference at OD₆₀₀ = 1 on the study's instrument. [Volkmer and Heinemann (2011)](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0023126#pone-0023126-t001) |
| A mature oak tree | 1 trillion cells | 3.4 million guard cells in a mature oak leaf | Tree No. 3 was an approximately 80-year-old common oak. Its mean blade area was 3,188 mm² (Table 2) and its mean underside stomatal density was 531/mm² (Table 3). Two guard cells per stoma give a representative-leaf estimate of 3,385,656 guard cells, rounded to 3.4 million. [Nedukha (2024), Tables 1–3](https://scholars.direct/Articles/botany/jbr-7-023.pdf#page=5), [Washington State University Extension](https://extension.wsu.edu/pnw-gardeners-handbook/basic-botany/) |
| A blue whale body | 100 trillion cells | 80 quadrillion cells in a mass-scaled model | Nunney uses a 150-tonne model whale and assumes tissue cell counts scale in proportion to body mass. Applying that rule to the whole body with Hatton's 36 trillion cells per 70 kg reference human gives 7.71 × 10¹⁶ cells, rounded to one significant figure. The site derives this model output from the two papers. [Nunney (2020), §2.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7428811/), [Hatton et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10523466/) |
| Human immune cells | New item | 1.8 trillion cells | A whole-body estimate of the major immune cell types for a healthy 73 kg reference adult male, with a 95% confidence interval of 1.5–2.3 trillion. The estimate covers immune cells across tissues. [Sender et al. (2023), abstract and Figure 2](https://pubmed.ncbi.nlm.nih.gov/37871201/) |

## Assets and rebuild

Reused the original and thumbnail pairs for the renamed oak and whale entries. The oak photograph shows representative common oak leaves and acorns, and the whale photograph illustrates the species used in the model. Attribution is in [the Cell Count image credits](../../images/credits/cell-count.json). This pass was limited to plaques, source records, exports, and the two existing photo pairs.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension cell-count
node scripts/build_status.cjs
```

## Verification

- Node tests passed, 316 of 316. Python ran 193 tests with one skip and no failures.
- `verify_dataset.py --skip-determinism`, `build_status.cjs --check`, `bump_versions.py --check` and `git diff --check` passed.
- A scoped check verified the four values, all existing display IDs, all 16 untouched display items, YAML/JSON/SQLite parity, SQLite integrity, unrelated JSONL rows and byte-for-byte image reuse.
- Source triage found complete web source, basis and locator metadata for 20 of 20 entries. The prose audit flagged two existing entries as before, a short description for “A human red blood cell” and generic wording for “A human body.” All four changed plaques cleared the audit.

## Open measurements

- A whole-tree oak count would need a named tree, measured tissue inventories and an explicit definition of whether dead structural cells are included. The leaf estimate extrapolates a density measured in sampled areas of the second upper lobe across the representative blade.
- A direct blue whale census or a tissue-by-tissue estimate remains open. The displayed result depends on assuming human cells per kilogram, which could differ materially from the whale's ratio. The plaque and label identify the calculation as a model.
