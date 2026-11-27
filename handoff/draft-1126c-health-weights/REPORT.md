# Utility and QALYs educational conventions

Drafted 18 conventional examples: 10 Utility entries (eight perfect-health durations and stipulated one-year weights of 0.90 and 0.95) and 8 QALYs entries (six perfect-health durations and the same two stipulated weights). All descriptions exceed 200 characters. Values did not change; their old and new values are listed below. Replaced Wikipedia source URLs on these selected raw records with the UK government methodology page, tagged using the existing `official_dataset` source class. No exports were rebuilt and no dimension schema was changed.

The methodology source explains that QALYs multiply time in a health state by a utility weight, with 0 representing death and 1 full health; those weights are preference-based valuations of defined health states. It does not support treating the chosen 0.90 or 0.95 as measured scores for a condition or a person. Both are plainly labeled as stipulated arithmetic examples. A utility weight is not a person's worth, and there are no universal utility weights for disability.

## Drafted records

In every row, old value equals new value. The old source was `https://en.wikipedia.org/wiki/Quality-adjusted_life_year`; the replacement source for each row is [GOV.UK: Economic evaluation in health and wellbeing](https://www.gov.uk/guidance/evaluation-in-health-and-wellbeing-economics).

| Subject key | Old value | New value |
| --- | ---: | ---: |
| `scenario:utility:one-second-of-perfect-health` | `3.1709791983764586e-8` | `3.1709791983764586e-8` |
| `scenario:utility:one-minute-of-perfect-health` | `1.902587519025875e-6` | `1.902587519025875e-6` |
| `scenario:utility:one-hour-of-perfect-health` | `1.1415525114155251e-4` | `1.1415525114155251e-4` |
| `scenario:utility:one-day-of-perfect-health` | `0.0027397260273972603` | `0.0027397260273972603` |
| `scenario:utility:one-week-of-perfect-health` | `0.019178082191780823` | `0.019178082191780823` |
| `scenario:utility:one-month-of-perfect-health` | `0.0821917808219178` | `0.0821917808219178` |
| `scenario:utility:one-year-of-perfect-health` | `1` | `1` |
| `scenario:utility:one-decade-of-perfect-health` | `10` | `10` |
| `scenario:utility:one-year-at-95-percent-quality` | `0.95` | `0.95` |
| `scenario:utility:one-year-at-90-percent-quality` | `0.9` | `0.9` |
| `scenario:qalys:one-day-of-perfect-health` | `0.0027397260273972603` | `0.0027397260273972603` |
| `scenario:qalys:one-week-of-perfect-health` | `0.019178082191780823` | `0.019178082191780823` |
| `scenario:qalys:one-month-of-perfect-health` | `0.0821917808219178` | `0.0821917808219178` |
| `scenario:qalys:one-year-of-perfect-health` | `1` | `1` |
| `scenario:qalys:one-year-at-95-percent-quality` | `0.95` | `0.95` |
| `scenario:qalys:one-year-at-90-percent-quality` | `0.9` | `0.9` |
| `scenario:qalys:five-years-of-perfect-health` | `5` | `5` |
| `scenario:qalys:ten-years-of-perfect-health` | `10` | `10` |

Duration conventions use a 365-day year, seven days per week, and a 30-day month where those units are used. The source supports the method, not these stipulated durations as empirical outcomes.

## Deferred and duplicate records

Left every condition-specific or intervention-related medical figure as a visible stub; no records were hidden or deleted. This includes the condition weights and the flu, migraine/back-pain, cataract, hip-replacement, transplant, smoking-cessation, and antiretroviral outcome examples. Those values require condition-specific valuation sources, defined instruments/populations, and a clear distinction between state utility and incremental treatment effect. No individual clinical guidance is offered.

There are at least 13 exact cross-dimension concept duplicates with matching values: perfect-health duration of one day, one week, one month, one year, and ten years/one decade; stipulated one-year weights 0.90 and 0.95; and the same six condition-year examples (mild chronic pain 0.80, blindness 0.70, moderate depression 0.60, hemodialysis 0.56, paraplegia 0.50, and severe cancer treatment 0.30). Options for a future owner decision: retain both dimensions but clearly label Utility as health-state weights and QALYs as duration multiplied by weight; or move/reclassify the duplicate duration totals into QALYs while keeping only standalone weights in Utility. This batch changes neither dimension assignment nor schema and does not hide or delete any duplicate.
