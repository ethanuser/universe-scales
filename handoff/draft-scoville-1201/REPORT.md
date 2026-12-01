# Scoville source pass

Scoville moved from 37 Drafts across 40 displayed entries to 39 Drafts across 39 entries, with zero owner reviews. All three requested records gained full Markdown plaques and web sources. The chart retains the finished-spray example, archives the two unsupported measurement points and adds a pure-compound reference between Pepper X and pure capsaicin. All existing observation IDs are preserved, including the two hidden records. The dimension introduction now names the tested material as part of a rating.

## Value ledger

| Item | Old SHU | New SHU | Evidence and display decision |
| --- | ---: | ---: | --- |
| Pepper spray | 2,000,000 | 180,000 | Study-sample median of the seven calculated SHU values for dispensed pepper-extract sprays PS1–PS7. Their published estimates span 15,000–240,000 SHU. The old 2 million matches some canister labels in the study. The two nonivamide-only samples used a different calculation and are outside the median. This is an estimate on the paper's concentration basis and describes those historical samples. [Reilly, Crouch and Yost, 2001, Tables 3 and 4](https://www.sabrered.com/content/Documents/hplc%20utah%20study.pdf#page=6) |
| Dragon's Breath pepper claim | 2,400,000 | 2,400,000, hidden | The original publicity release used this figure for the 2017 Chelsea Flower Show. It supplied no laboratory, sample size, method or statistic. The record preserves the claim with `needs_source`. The plaque links to a named lab and a reported average as an example of how Guinness documented Pepper X. [2017 press release](https://www.prweb.com/releases/_world_s_hottest_chilli_grown_by_newark_chilli_farmer/prweb14356191.htm), [Guinness's 2023 record announcement](https://www.guinnessworldrecords.com/news/2023/10/pepper-x-dethrones-carolina-reaper-as-worlds-hottest-chilli-pepper-759706) |
| Police-grade OC spray | 5,000,000 | 5,000,000, hidden | Archived as `deprecated`. The legacy number has no named jurisdiction, formulation or measurement basis. The laboratory study and police oversight report document why canister ratings require context. The old number is explicitly flagged as unsupported in the source trace and retained for history. [Forensic study abstract](https://pubmed.ncbi.nlm.nih.gov/11372985/), [Queensland Crime and Misconduct Commission report](https://www.ccc.qld.gov.au/sites/default/files/Docs/Publications/CMC/OC-Spray-Oleoresin-capsicum-spray-use-by-qld-police-Report-2005.pdf#page=21) |
| Pure nordihydrocapsaicin | New | 9,300,000 | Conventional rating for a mass fraction of one under the April 2026 ASTA convention, which assigns this naturally occurring chile compound its own heat factor. [ASTA Method 21.3, E.2](https://astaspice.org/safe-view/2424690#page=3), [Capsaicinoid structures, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291355/) |

Both archived observations still use the schema's legacy `measured` enum. Their review and display flags and explicit source notes carry the distinction between a historical claim, an unsupported placeholder, and evidence suitable for the chart.

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension scoville
node scripts/build_status.cjs
```

The existing pepper-spray photo illustrates the category. The study anonymized its samples, and the new chemistry entry uses the site's image fallback.

## Checks

- Node suite passed all 326 tests. Python suite ran 195 tests with one skip and no failures. The suite emitted resource warnings from the neuron builder's SQLite connections.
- The dataset verifier with `--skip-determinism`, status check, version check and `git diff --check` passed.
- The content audit found zero issues among 39 displayed Scoville items. Source triage found complete traces and web sources for all 39.
- The scope check verified all existing IDs and all three requested Markdown descriptions in SQLite, the two hidden statuses, the two new plotted numbers, identical YAML copies, and SQLite integrity and foreign keys. Other dimensions' JSONL records and the remaining Scoville display names, numeric values, descriptions and sources matched the baseline.

## Open questions

- A Dragon’s Breath lab report naming the sampled plants, mass basis, method and summary statistic could establish a chartable value for that pepper.
- A separate police example would require a named historical sample and a defensible finished-liquid measurement basis.
