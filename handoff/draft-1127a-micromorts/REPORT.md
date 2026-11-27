# Micromorts bounded source pass

Scope: `dataset/raw/curated/micromorts.json`, its descriptions, and this report only. All six existing subject keys remain; no raw entries were deleted or hidden, and no dataset exports/configuration were rebuilt.

## Value ledger

| Item | Old -> new | Source / decision |
|---|---:|---|
| Long car commute | 0.3 -> 0.3 micromorts (unchanged; unsupported) | Legacy Wikipedia-backed placeholder. No distance or time defines “long,” so no exposure denominator can be applied. The record remains visible and explicitly says the value is not a published acute rate. |
| One pack of cigarettes | 0.5 -> 0.5 micromorts (unchanged; unsupported) | Legacy Wikipedia-backed chronic-risk conversion. No acute per-pack death-rate denominator is supplied; lifetime/chronic exposure was not translated. The record remains visible as an unverified placeholder. |
| Scenic helicopter ride | 9 -> 9 micromorts (unchanged; unsupported) | [CASA sector performance data](https://www.casa.gov.au/operations-safety-and-travel/safety-management-systems/sector-safety-risk-profiles/small-helicopter-sector-safety-risk-profile/sector-safety-performance-small-helicopter) report fatal-accident rates by flight-hour for sightseeing sectors, not passenger deaths per ride. No conversion was made; original value remains unverified and visible. |
| General anesthesia for elective surgery -> Anesthesia-attributed death per anesthetic (Southeastern U.S. cohort) | 10 -> 5.09 micromorts per procedure | Pollard et al., [prospective QA cohort](https://doi.org/10.1213/ANE.0000000000003483): 4 deaths judged solely attributable to anesthesia / 785,467 procedures, 2011-2016; 0.509 per 100,000 (95% CI 0.198-1.31), or 5.09 per million procedures. The study covers a broad practice cohort, not only elective procedures. |
| A major surgery -> Major general surgery, 30-day cohort | 500 -> 30,189 micromorts per operation | [VISION international prospective cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC6663503/): 240/7,950 major-general-surgery patients died within 30 days (calculated 3.019%; study reports 3.0%, 95% CI 2.7-3.4%). Catalog value is the exact count ratio scaled per million. This is all-cause 30-day mortality, not deaths attributed to surgery. |
| Deep cave dive | 100 -> 100 micromorts (unchanged; unsupported) | Legacy Wikipedia-backed placeholder. Historical cave fatality series do not supply a complete measured dive denominator for this scenario; estimated counts are not substituted. The record remains visible and is explicitly marked unverified. |

## Integration

The four unsupported examples in the table were later taken off the default chart. Their raw rows, prior values and provenance notes remain. Both sourced cohorts are eligible, and generated exports were rebuilt separately.

## Notes from the initial draft

- The anesthesia rate is population-level and descriptive only. No personal medical advice or recommendations are given.
- The 30-day surgery value is a defined cohort outcome window; it is not represented as a universal or causal risk of “major surgery.” The exact count ratio (240/7,950) is used, while the paper's reported percentage and confidence interval are rounded.
- The four unsupported values and subject keys remain unchanged and display-eligible, with summaries, source-basis metadata, qualifiers, and plaques identifying their unsupported status.
- No chronic life-expectancy or exposure estimate, accident rate, or incomplete cave-diving denominator was converted into an acute micromort.
- No operating, diving, flight, or other actionable safety information is included.
