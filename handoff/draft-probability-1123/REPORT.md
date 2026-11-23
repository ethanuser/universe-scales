# Probability draft and source audit

Promoted all 30 requested observations from Stub to Draft with concise descriptions, web sources, and source metadata. Added two benchmarks in sparse parts of the scale. Probability now has 33 display entries, 32 at Draft. All 31 prior display IDs were preserved. The other display entry, At least one head in two fair flips, and the three raw reference anchors were outside this job.

## Value changes

Values are unitless probabilities. The table rounds long reciprocals for readability. The raw records carry the source figures, conditions and arithmetic.

| Item before the audit | Old | New | Basis and source |
| --- | ---: | ---: | --- |
| A random mutation hitting one specific DNA base in one generation | 1e-8 | 1.2e-8 | Human germline substitution rate per nucleotide copy per generation, averaged across sites in 78 Icelandic trios. [Kong et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3548427/) |
| Fatal shark attack in one year | 5e-8 | 1.093346e-9 | Nine confirmed fatal unprovoked bites in 2025 divided by 8,231,613,070 people, the UN medium projection for mid-2025. [Florida Museum's year-specific release](https://www.floridamuseum.ufl.edu/science/global-shark-bites-return-to-average-in-2025-with-smaller-proportion-in-the-united-states/), [ISAF annual table](https://www.floridamuseum.ufl.edu/shark-attacks/yearly-worldwide-summary/), [UN WPP demographic-indicators CSV](https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz) |
| Dying in a commercial airline crash on one flight | 1e-7 | 7.299270e-8 | One passenger death from an accident per 13.7 million scheduled commercial passenger boardings worldwide in 2018–2022. [Barnett and Reig Torra](https://doi.org/10.1016/j.jairtraman.2024.102641) |
| Being struck by lightning in one year in the US | 1.2e-6 | 8.183306e-7 | NWS annual estimate of 1 in 1,222,000, including fatal and nonfatal cases, based on 2009–2018 averages. [National Weather Service](https://www.weather.gov/safety/lightning-odds) |
| Leap-day birthday | 0.0006844627 | 0.0006639424 | 97 leap days out of 146,097 days in the full Gregorian cycle, with equal probability assigned to each day. [U.S. Naval Observatory](https://aa.usno.navy.mil/faq/leap_years) |
| Blue eyes worldwide | 0.08 | 0.237 | Blue was self-reported in 23.7% of active driver's license records examined from 31 U.S. states. [Hashem et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0312913) |
| Left-handedness | 0.1 | 0.106 | Best overall prevalence estimate across five meta-analyses. [Papadatou-Pastou et al.](https://pubmed.ncbi.nlm.nih.gov/32237881/) |
| Passing a weakly selective interview loop | 0.1 | 0.104 | Share of interviewed business-role candidates reaching an offer in Ashby's Q1 2026 benchmark. [Ashby Recruiter Productivity](https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report) |
| Male birth | 0.512 | 0.5134 | 105.5 male live births per 100 female live births in the 2023 world estimate, divided by 205.5. The WPP 2024 CSV fields used here and for sharks are `SRB` and `TPopulation1July` in the respective World rows. [UN WPP demographic-indicators CSV](https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz) |
| Straight flush in five-card poker, excluding royals | New | 1.385169e-5 | 36 hands out of 2,598,960, with the four royal flushes in their own entry. [University of Hawaiʻi hand counts](https://math.hawaii.edu/~ramsey/Probability/PokerHands.html) |
| 25 heads in 25 fair flips | New | 2.980232e-8 | One all-heads sequence out of 33,554,432 in one fixed block of independent fair flips. [Penn State multiplication rule](https://online.stat.psu.edu/stat414/Lesson05) |

## Source and definition decisions

- Seven display labels changed to match their evidence. The eye and blood examples now name their U.S. populations, the interview names the business-role offer outcome, and the rain wording identifies a 30% daytime forecast example. The mutation names a newly arising human substitution, the shark example identifies unprovoked bites, and the airline example describes death from a flight accident. The old names are subject aliases, and the subject keys and display IDs are stable.
- The blood and rain values remain 0.38 and 0.30. The blood figure uses the American Red Cross U.S. estimate. The rain figure comes from a National Weather Service example for measurable precipitation of at least 0.01 inch at one point over the forecast period. [American Red Cross](https://www.redcrossblood.org/donate-blood/blood-types/o-blood-type.html), [NWS Louisville](https://www.weather.gov/lmk/pops)
- The existing calculated game and birthday-match probabilities agree with their sources to the stored precision. Poker uses the mutually exclusive classes in a single five-card deal. Blackjack uses a fresh single deck. The two lotteries use the main Powerball and the Canadian Classic Draw, respectively. The birthday-match example uses 365 equally likely dates and counts any pair in the room. [University of Hawaiʻi](https://math.hawaii.edu/~ramsey/Probability/PokerHands.html), [New Jersey blackjack rules, § 13:47-20.22](https://www.njconsumeraffairs.gov/regulations/Chapter-47-Rules-of-Legalized-Games-of-Chance.pdf), [Powerball](https://www.powerball.com/powerball-prize-chart), [WCLC](https://www.wclc.com/games/lotto-6-49.htm), [Grinstead and Snell, Table 3.1](https://www.stat.berkeley.edu/~aldous/134/grinstead.pdf)

## Rebuild and checks

Rebuilt only Probability from its raw JSON and Markdown. This job contains data and prose, with no model or image work.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension probability
node scripts/build_status.cjs
```

- Node suite passed all 285 tests. Python suite passed 184 tests with one existing skip.
- The dataset verifier passed with `--skip-determinism`. Status, cache-busting versions and whitespace checks passed.
- The content audit found no issues in the 32 added or revised plaques. The full Probability audit flagged the one existing short description outside the requested set.
- An independent comparison to the starting revision confirmed all 31 display IDs, verified all 32 in-scope values and source traces, and matched both YAML and SQLite copies. The 2,489 unrelated rows in each of the observations, observation-content and writer-packet JSONL exports matched the starting revision, as did 2,406 unrelated subject records.

## Open questions

- The boardings estimate, lightning figure, shark count and interview benchmark refer to different source periods. The shark figure uses a single year's known fatalities and the entire world population, which gives a population-wide benchmark. Exposure-specific estimates require a denominator such as swimmer-hours.
- A worldwide eye-color or O-positive estimate would need a documented sampling and weighting method that covers the target population. The displayed eye-color study uses self-reports in driver records.
- The leap-day model assigns equal weight to calendar days. Estimating the frequency among actual births would require a birth series that covers February 29 and other dates over a defined span.
