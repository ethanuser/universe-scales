# Disease Rarity draft pass

All four requested entries now have sourced descriptions and display as Draft. Added idiopathic pulmonary arterial hypertension between the sporadic CJD and ALS values, and sickle cell disease at birth between the cystic fibrosis and psoriatic arthritis values. Disease Rarity went from 27 of 31 to 33 of 33 displayed entries drafted, with zero owner reviews. The dimension introduction explains how to read annual case rates, point or period prevalence, and birth prevalence on the same axis.

## Value ledger

| Entry | Previous value | Revised value and basis |
| --- | ---: | --- |
| Rabies in the United States | `3e-9` | `4.49e-9` reported cases per person-year. The CDC documented 17 cases in 2015–2024, of which 2 were acquired abroad. The other 15 divided by 3,339,156,899 approximate person-years give 4.49 cases per billion person-years. The denominator sums July 1 estimates for the 50 states, D.C. and Puerto Rico. The population tables use the 2010–2020 intercensal series through 2019 and the Vintage 2025 series for 2020–2024. [CDC surveillance](https://www.cdc.gov/rabies/php/protecting-public-health/#cdc_generic_section_3-human-rabies-surveillance-in-the-u-s), [2010–2020 Census Bureau workbook](https://www2.census.gov/programs-surveys/popest/tables/2010-2020/intercensal/national/nst-est2020int-pop.xlsx), [Vintage 2025 Census Bureau workbook](https://www2.census.gov/programs-surveys/popest/tables/2020-2025/state/totals/NST-EST2025-POP.xlsx). |
| Fatal familial insomnia | `1e-8` | `6.54e-8` registered cases per person-year. Spain registered 74 cases in 1993–2018. The sum of the 26 July 1 population estimates is 1,131,649,038.65 approximate person-years. The resulting crude rate is about one case per 15 million person-years. [Spanish surveillance results and Figure 1](https://repisalud.isciii.es/rest/api/core/bitstreams/2dbc3a0f-6441-4f99-951a-e29e5da8700c/content), [Spain's INE population series ECP320](https://www.ine.es/consul/serie.do?L=1&d=true&nult=0&s=ECP320), [INE series API for 1993–2018](https://servicios.ine.es/wstempus/js/EN/DATOS_SERIE/ECP320?date=19930101:20181231). |
| Creutzfeldt-Jakob disease | `1e-6` | `1.25e-6` cases per person-year. The value is the published age-adjusted incidence for probable and definite **sporadic** CJD in Spain in 1998–2018, standardized to the 1975 European population. [Spanish surveillance results and Table 2](https://repisalud.isciii.es/rest/api/core/bitstreams/2dbc3a0f-6441-4f99-951a-e29e5da8700c/content). |
| Common cold in a year | `0.5` | `0.64`, the published rounded percentage divided by 100. In a 2015 survey of staff at 50 Philadelphia schools, 871 of the 1,357 respondents in the analysis who answered the cold question reported a cold in the preceding 12 months. [Park et al., Methods and Table 3](https://stacks.cdc.gov/view/cdc/261593/cdc_261593_DS1.pdf). |
| Idiopathic pulmonary arterial hypertension, Scotland (2005) | New | `9e-6`, the peer-reviewed point prevalence of nine living cases per million residents recorded by the Scottish Pulmonary Vascular Unit on December 31, 2005. [Peacock et al., SPVU results and Table 2](https://publications.ersnet.org/content/erj/30/1/104), [full-text PDF copy](https://s3.amazonaws.com/alatoldsite/images/stories/demo/pdf/circulacion_pulmonar/registrosHAP/registro_escoces_2007.pdf). |
| Sickle cell disease at birth, 11 U.S. states (2016–2020) | New | `0.000483`, the published rounded rate of 4.83 per 10,000 live births. The total was 3,305 affected newborns among 6,846,827 live births. The Alabama comparison uses the same table's 13.22 per 10,000 live births. [CDC Sickle Cell Data Collection program, Table 2](https://www.cdc.gov/mmwr/volumes/73/wr/mm7312a1.htm). |

The descriptions also draw on the CDC's rabies-control analysis and public primers on prion diseases and the common cold, a fatal familial insomnia case study, a CJD follow-up from the Spanish registry, and NIH explanations of pulmonary arterial hypertension and sickle cell disease. [Rabies control](https://www.cdc.gov/mmwr/volumes/68/wr/mm6823e1.htm), [prion diseases](https://www.cdc.gov/prions/about/index.html), [common cold](https://www.cdc.gov/common-cold/about/), [familial insomnia study](https://pubmed.ncbi.nlm.nih.gov/41107634/), [Spanish registry follow-up, Table 1](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2021.773727/full#T1), [pulmonary arterial hypertension](https://www.nhlbi.nih.gov/news/2022/novel-blood-test-helps-evaluate-severity-pulmonary-arterial-hypertension-rare-lung), [sickle cell disease](https://www.nhlbi.nih.gov/health/sickle-cell-disease/causes).

## Rebuild and verification

This pass covers data and prose. There are no model or image changes.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension disease-rarity
node scripts/build_status.cjs
```

- Node tests passed, 316 of 316. Python unit tests ran 193 with one skip. The Python suite emitted existing neuron-builder resource warnings.
- The dataset verifier passed with `--skip-determinism`. The scoped rebuild dry run validated staged outputs. Completeness, version and whitespace checks passed.
- Verified all six new or revised values and descriptions against the generated site YAML, JSON and both SQLite databases. Both databases passed integrity and foreign-key checks. The 31 existing display IDs and names were preserved, and the 27 other displayed entries matched the baseline.
- The production completeness rule classified all 33 entries as Draft. The content audit reported zero issues. Source triage found complete source traces on all 33 entries.

## Open questions

- The cold estimate describes self-reports from one occupational sample. A representative survey of people who had at least one cold over a year could support a broader benchmark.
- Surveillance counts depend on which cases are found and reported. The fatal familial insomnia rate uses registered cases and includes two retrospectively reconstructed years. The older Scottish benchmark counts patients known to the specialist center on one date. The U.S. rabies rate measures documented cases. Any update should retain its exact time window and case definition.
- The scale still displays several epidemiological measures together. The revised introduction, descriptions and observation qualifiers carry the distinctions and denominators.
