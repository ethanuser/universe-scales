# Jerk: bounded civilian-motion batch

Drafted three safe civilian motion examples using measurement papers or a public transport safety report. The changed legacy names deliberately state what the number represents: a controlled bus-braking balance-test stimulus, an aggregate powered-wheelchair study statistic, and one named roller-coaster trace. The legacy overrides preserve all three raw subject keys.

## Value and source ledger

| Existing subject key | Old item/value (m/s^3) | New item/value (m/s^3) | Source and definition |
| --- | --- | --- | --- |
| `scenario:jerk:city-bus-braking` | City bus braking, 2.0 | Bus-braking balance test, 1.0 | [TRL/TfL bus-braking data analysis](https://www.trl.co.uk/uploads/trl/documents/PPR1013---Bus-Safety-Standard---Bus-Braking-Data-Analysis_1.pdf), section 2.1: a controlled test pulse at 1.0 m/s^2 acceleration and 1.0 m/s^3 brake jerk. Not an on-road bus measurement or a driving recommendation. |
| `scenario:jerk:wheelchair-start` | Wheelchair start, 0.5 | Power-wheelchair task jerk, 0.181 | [Ng et al., pilot study](https://journals.sagepub.com/doi/10.1177/15691861261469894), Table 3, Gold-standard participant's 50th percentile directional jerk across recorded task data. This is a study statistic, not a control setting or medical advice. |
| `scenario:jerk:roller-coaster-transition` | Roller Coaster Transition, 30 | Valkyria dive-to-valley transition, about 69 | [Pendrill & Eager (2020)](https://opus.lib.uts.edu.au/bitstream/10453/145160/3/Velocity%2C%20acceleration%2C%20jerk%2C%20snap%20and%20vibration%20Forces%20in%20our%20bodies%20during%20a%20roller%20coaster%20ride.pdf), Figure 9 and section 5.2: about 7 g/s from an accelerometer trace during the dive-to-valley transition, converted using standard gravity and rounded to a whole m/s^3 because the source peak is approximate. |

The pulse is a design input, the wheelchair median is a study statistic, and the coaster's SI number is a conversion from the approximate trace peak. None is an individual control setting or a generic motion limit.

## Left unchanged

The Shinkansen field-test paper documents vertical-curve jerk and perception but does not provide a numeric jerk value in the reported results; its existing 0.4 m/s^3 departure stub remains untouched. Wheelchair Stop and the duplicate coaster crest/drop records also remain unchanged where a distinct numeric operating point was not established. Boxing, whip, drone, weapon, and evasion records were not researched or edited.
