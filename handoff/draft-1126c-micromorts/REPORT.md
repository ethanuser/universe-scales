# Micromorts: defined exposure and historical rates

Drafted ten displayed records. All existing subject keys were retained. The points
are published population rates rescaled to a common denominator, not predictions
for a person's particular trip, medical situation, or activity.

| Observation | Old (micromorts) | New | Exposure and source |
| --- | ---: | ---: | --- |
| Commercial airline boarding | 0.1 | 0.073 | [Barnett and Reig Torra](https://doi.org/10.1016/j.jairtraman.2024.102641), global 2018-22, one accident death per 13.7 million boardings, not a U.S. coast-to-coast route. |
| 100 miles by car | 1 | 0.164 | DfT RAS0203, 2024, 1.017450818 deaths per billion passenger-km. |
| 100 miles by bicycle | 0.5 | 2.33 | Same table, 14.45698166 deaths per billion passenger-km. Replaces unsupported generic commute. |
| 100 miles by motorcycle | 5 | 10.7 | Same table, 66.29075907 deaths per billion passenger-km. Replaces unsupported generic commute. |
| Scuba dive | 5 | 4.8 | [Lippmann et al.](https://pubmed.ncbi.nlm.nih.gov/27966203/), 0.48 per 100,000 resident dives estimated from Australian survey data. |
| Skydiving jump | 8 | 4.6 | [USPA 2025](https://www.uspa.org/discover/faqs/safety), 16 fatalities and an estimated 3.47 million jumps. |
| U.S. maternal mortality per live birth | 170 | 179 | [NCHS 2024](https://www.cdc.gov/nchs/data/hestat/hestat113.htm), 17.9 per 100,000 live births. This is a ratio with a different denominator from individual pregnancy risk. |
| BASE jump | 430 | 430 | [Soreide et al.](https://pubmed.ncbi.nlm.nih.gov/17495709/), 9 fatal events in 20,850 recorded Kjerag jumps, 1995-2005. |
| Everest above base camp | 37,000 | 7,000 | [Dodge et al.](https://doi.org/10.1113/JP290840), 0.7% among the 2007-24 above-base-camp cohort. |
| Cardiac death during a marathon or half marathon | 7 | 2.0 | [Kim et al.](https://doi.org/10.1001/jama.2025.3026), 0.20 cardiac deaths per 100,000 U.S. participants in 2010-23, both distances combined. |

The British road values use the official [RAS0203 workbook](https://assets.publishing.service.gov.uk/media/6937f3b0e447374889cd8f3d/ras0203.ods),
`Casualty_rates` sheet, 2024 column and Killed rows. The stored rates come from
the workbook cells, which are per **billion passenger-kilometers**, not the
different per-mile chart. Multiply by 160.9344 km and divide by 1000 to express
each per million 100-mile exposures.

Left the other displayed stubs unchanged: no generic personal risk for a commute,
brand of trip, procedure or chronic exposure was inferred from these papers.
