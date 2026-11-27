# QALYs and Utility: sourced population-economic examples

Drafted 11 display-eligible plaques from four named economic evaluations, one unit-definition anchor, and an English population EQ-5D-5L valuation study. Raw values and source details are in `dataset/raw/curated/qalys.json` and `dataset/raw/curated/utility.json`; corresponding plaques are in `content/descriptions/qalys/` and `content/descriptions/utility/`. No generated exports, shared configuration, schema, or Git metadata were changed. No data were deleted.

## Displayed QALY observations

| Observation | Value | Interpretation and source |
| --- | ---: | --- |
| One year of perfect health | 1 QALY | Definition-level anchor: one year at reference value 1; not an observed effect. GOV.UK economic evaluation guidance. |
| Hip replacement five-year gain | about 0.8 QALY/person | Fordham et al. (2012), Exeter Primary Outcomes Study; five-year modeled comparison with a hypothetical no-operation group. The paper does not report discounting for this five-year outcome. |
| Three-yearly breast screening versus no screening, per woman | 0.033 QALY/woman | Wright et al. (2026), MANC-RISK-SCREEN, perfect-risk-prediction base case; lifetime horizon, UK health-service perspective, 3.5% annual discounting, modeled women eligible ages 50-70. The risk-misclassification scenario differs. |
| UK breast screening cohort, aggregate incremental QALYs | 2,040 QALYs | Pharoah et al. (2013), life-table model; 364,500 women aged 50 in England and Wales, screened ages 50-70 versus none, 15 years after screening, 3.5% discounting. Probabilistic IQR 847-2,974. This is an aggregate, not a per-person gain. |
| Total hip replacement versus hemiarthroplasty, lifetime model | 0.34 QALY/person | Final NICE CG124 economic model, lifetime horizon and 3.5% discounting, England NHS/PSS perspective. Depends on lifetime persistence of the relative utility benefit; shorter assumptions change the estimate. |

## Displayed Utility observations

Utility now displays six one-year equivalents from Devlin et al.'s English EQ-5D-5L public value set: state 11111 = 1.000; mild state 11121 = 0.937; 11141 = 0.724; 33333 = 0.593; worked state 23245 = 0.247; and 44443 = 0.087. The profiles are expressed with published additive coefficients, not generic assigned weights:

| EQ-5D-5L profile | Value | Published coefficient calculation |
| --- | ---: | --- |
| 11111 | 1.000 | Full-health reference profile. |
| 11121 | 0.937 | Mild pain/discomfort profile, value-set result. |
| 11141 | 0.724 | `1 - 0.276` (severe pain/discomfort only). |
| 33333 | 0.593 | `1 - (0.076 + 0.080 + 0.063 + 0.084 + 0.104)` (moderate problems across all five dimensions). |
| 23245 | 0.247 | `1 - (0.058 + 0.080 + 0.050 + 0.276 + 0.289)` (the paper's Table 2 worked example). |
| 44443 | 0.087 | `1 - (0.207 + 0.164 + 0.162 + 0.276 + 0.104)` (severe in four dimensions; moderate anxiety/depression). |

The five digits encode mobility, self-care, usual activities, pain/discomfort, and anxiety/depression. Profiles are valued using population preferences; multiplying by a fixed one-year duration gives QALY-equivalents because Utility's current base unit is `qaly_equivalent`. These are not free-standing utility weights, direct patient reports, disability weights, or measures of human worth. The 11111 full-health concept intentionally appears in both dimensions: Utility records the population value-set profile; QALYs records the unit-definition anchor.

The four previously displayed mild sibling profiles (11112, 11211, 12111, 21111) remain unchanged in raw data and are now off-display; 11121 is retained as the mild profile with the most readily interpretable single limitation. All other prior raw Utility records are preserved as before.

The English value set also includes valid states valued below zero (for example, the 55555 worst profile). They are not included in this Utility display: the current dimension uses a positive logarithmic scale, and `log(value)` is undefined for zero or negative values. Showing those scores faithfully requires a chart design that supports values on both sides of zero; they are not omitted because they represent invalid states or people of lesser worth.

## Retained but not displayed

All prior raw records remain present. Records not listed above have `display_eligible: false` because their hypothetical weights, arithmetic-only durations, broad disease labels, or intervention gains lacked a named population valuation or economic evaluation with a defensible definition. They remain queued for future sourcing or redesign; no row was deleted. This includes all pathogen-related examples (influenza and antiretroviral/HIV records), which are not displayed. Other clinical/intervention examples are also hidden rather than recast as observed evidence.

The old cross-dimension duplicate durations (day, week, month, and year of perfect health; stipulated 0.90 and 0.95 one-year examples) remain in the raw files but are excluded from display pending dimension redesign. The displayed full-health year is grounded separately in each dimension as explained above. Existing condition labels with generic weights were not converted into EQ-5D profiles or disability weights.

## Source and validation notes

The four evaluation sources are the published BMJ model by Pharoah et al. (2013), the Exeter Primary Outcomes Study by Fordham et al. (2012), the final NICE CG124 economic model report (2023), and Wright et al.'s 2026 UK breast-screening model. Utility profiles use Devlin et al.'s population valuation study for England. Each original published study/value-set source uses the existing `official_dataset` class; no new source class was introduced. Plaques exceed 200 characters and describe population-level economics only. No medical advice, dosing, clinical recommendations, surgical instructions, or intervention selection is given.

Generated files were intentionally not rebuilt. Before integration, rebuild the QALYs and Utility dimensions from these authoring sources and run the repository's dataset, display, and completeness checks. No tests requiring generated data were run in this scoped draft.
