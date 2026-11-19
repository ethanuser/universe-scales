# Friction-coefficient Draft pass

Promoted the 30 requested items from Stub to Draft. Added two sourced examples at the low end. A skate on natural ice fills part of the gap between a rolling bearing and the steel ring on ice. Interlayer graphite sliding in a friction microscope extends the scale below the bearing and offers a comparison with the bulk graphite entry.

The dimension now displays 42 items, 32 at Draft. All 40 existing display IDs were preserved. The ten entries outside the requested list retain their original values and descriptions. No images or models were added.

## Value and source audit

The values are dimensionless. The raw source records identify the measurement type, test conditions, locator and source-side figure. Static breakaway, kinetic sliding, rolling bearing friction and locked-wheel skid measurements describe different conditions. For example, the two steel-on-ice entries use different steel finishes, ice samples and test rigs. The paired rubber-on-ice entries came from the same experiment at the same load and temperature. The paired polished-floor entries use the same leather heel surrogate and tile with and without a dilute surfactant solution.

| Entry | Previous | Draft | Source |
| --- | ---: | ---: | --- |
| Rolling ball bearing | `0.001` | `0.001` | [JTEKT/Koyo Table 8-1, deep-groove ball bearing](https://www.jtekt.co.jp/products/bearing/en/support/bearing-knowledge/8-4000.html) |
| Steel on ice (kinetic) | `0.02` | `0.02` | [Fransson et al. (2011), Steel on ice and Figure 6](https://www.diva-portal.org/smash/get/diva2:1007947/FULLTEXT01.pdf) |
| Ice on ice | `0.03` | `0.05` | [Kennedy et al. (1991), abstract and Figure 4](https://doi.org/10.3189/1991AoG15-1-242-246) |
| Steel on ice (static) | `0.03` | `0.29` | [Frederking and Barker, HYD-TR-067, section 3.3.2, Figures 28–29, run 36 pass 1](https://publications-cnrc.canada.ca/eng/view/ft/?id=2e69df5e-4cdb-4492-9003-aa73fa17ccbb) |
| PTFE on PTFE | `0.04` | `0.16` | [Briscoe and Tabor (1978), Table II, bulk-on-bulk column](https://doi.org/10.1080/00218467808075110) |
| PTFE on steel | `0.04` | `0.05` | [Static friction of normal and reversed metal–polymer sliding pairs, Table 3](https://doi.org/10.2478/msp-2022-0040) |
| Waxed snowboard on snow | `0.04` | `0.049` | [Wolfsperger et al. (2021), Table 5, wet spring snow, 2018-04-08](https://doi.org/10.3389/fmech.2021.728722) |
| Lubricated steel on steel | `0.05` | `0.04` | [Gao and Dwyer-Joyce (2000), section 3.1 and Figure 1](https://eprints.soton.ac.uk/22172/1/Part_J_Journal_Eng_triob_214-2000-611.pdf) |
| Ski on snow (kinetic) | `0.05` | `0.048` | [Wolfsperger et al. (2021), Table 5, warm winter snow, 2018-02-07](https://doi.org/10.3389/fmech.2021.728722) |
| Lubricated steel bearings | `0.08` | `0.08` | [SKF Spherical Plain Bearings and Rod Ends, Friction, Table 1](https://www.tecnicaindustriale.it/skf_fag_catalogues/SKF-spherical-plain-bearings-and-rod-ends.pdf) |
| Graphite on graphite | `0.1` | `0.15` | [Lattice Parameters of Graphite in relation to Friction and Wear (1968), opening paragraph](https://doi.org/10.1038/2181155a0) |
| Rubber on ice (kinetic) | `0.1` | `0.12` | [Kandeva and Dishovsky (2019), Table 5, melting ice](https://www.tribology.rs/journals/2019/2019-1/10.pdf) |
| Rubber on ice (static) | `0.15` | `0.17` | [Kandeva and Dishovsky (2019), Table 5, melting ice](https://www.tribology.rs/journals/2019/2019-1/10.pdf) |
| Wet shoe on polished floor | `0.2` | `0.31` | [Sudoł et al. (2021), Table 2, S3, wet leather slider](https://doi.org/10.3390/ma14227064) |
| Nylon on steel | `0.25` | `0.1` | [Industrial plastics friction study, Figure 5, steel counterface](https://doi.org/10.1016/j.triboint.2006.02.031) |
| Plastic slider on desk | `0.3` | `0.3` | [Ruisi, Emmeciquadro 76 (2020), Valutazione dei risultati](https://emmeciquadro.euresis.org/mc2/76/mc2_76_ruisi_coefficiente-attrito-statico-in-DaD.pdf) |
| Brake pad on rotor | `0.4` | `0.4` | [Liew and El-Tayeb (2008), abstract and results](https://doi.org/10.1142/S0218625X08011925) |
| Leather on wood | `0.4` | `0.41` | [NIOSH, Friction and the Condition of Work-Surfaces, Table 2](https://stacks.cdc.gov/view/cdc/209577/cdc_209577_DS1.pdf) |
| Wood on wood (static) | `0.4` | `0.24` | [Aira et al. (2014), Table 3, transverse surfaces](https://doi.org/10.3989/mc.2014.03913) |
| Brass on steel | `0.5` | `0.227` | [Prasanna et al. (2018), Table 18, row 1](https://www.researchgate.net/publication/329390594_Study_of_Tribological_Behavior_of_Ferrous_and_Non_Ferrous_Metals_by_Using_Pin_on_Disc_Apparatus) |
| Ceramic on ceramic | `0.5` | `0.55` | [Environmental effects on friction and wear of dry sliding zirconia and alumina ceramics doped with copper oxide, Figure 2](https://doi.org/10.1016/j.ijrmhm.2005.05.001) |
| Chalk on blackboard | `0.5` | `0.634` | [Greenman (RPI course report), section 5.1, from Ting et al., Talking Chalk (2002)](https://cs.rpi.edu/~cutler/classes/advancedgraphics/S10/final_projects/greenman.pdf) |
| Paper on paper | `0.5` | `0.49` | [TAPPI/ANSI T 549 om-20 five-year review, Table 2](https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t549-b-2-d-1-sarg.pdf) |
| Tire on wet asphalt | `0.5` | `0.5` | [NHTSA tire fuel efficiency study, candidate 080115, test 0830017, raw asphalt average slide](https://downloads.regulations.gov/NHTSA-2008-0121-0035/attachment_1.pdf) |
| Bare foot on tile | `0.6` | `0.36` | [Sudoł et al. (2021), Table 2, barefoot acceptable angle for tile S5](https://doi.org/10.3390/ma14227064) |
| Dry shoe on polished floor | `0.6` | `0.63` | [Sudoł et al. (2021), Table 2, S3, dry leather slider](https://doi.org/10.3390/ma14227064) |
| Human skin on glass | `0.6` | `0.66` | [Friction mechanisms and abrasion of the human finger pad in contact with rough surfaces, Table 2](https://www.sciencedirect.com/science/article/pii/S0301679X14004642) |
| Rubber on wet concrete | `0.6` | `0.896` | [Xu et al. (2025), Rubber wear on concrete, Figure 9, SBRc on smooth concrete](https://doi.org/10.1016/j.wear.2025.206200) |
| Shoe sole on dry floor | `0.6` | `0.85` | [NIOSH, Friction and the Condition of Work-Surfaces, Table 2](https://stacks.cdc.gov/view/cdc/209577/cdc_209577_DS1.pdf) |
| Steel on steel dry | `0.6` | `0.384` | [Prasanna et al. (2018), Table 8, row 1](https://www.researchgate.net/publication/329390594_Study_of_Tribological_Behavior_of_Ferrous_and_Non_Ferrous_Metals_by_Using_Pin_on_Disc_Apparatus) |
| Speed skate on natural ice | New | `0.0031` | [The Kinetic Friction on Snow and Ice (1977), Table I, natural rink](https://doi.org/10.3189/S0022143000029233) |
| Graphite layers in a friction microscope | New | `4e-05` | [Superlubricity between Graphite Layers in Ultrahigh Vacuum (2020), abstract](https://doi.org/10.1021/acsami.0c05422) |

Twenty-four existing values changed. Six were confirmed as documented measurements, endpoints of published ranges, or a reported rounded result. The two new values come from published experiments.

## Rebuild

Run from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension friction-coefficient
node scripts/build_status.cjs
```

## Checks

- Node suite passed all 283 tests.
- Python suite ran 178 tests with one existing skip because the staged NASA WMAP FITS file was unavailable.
- The read-only corpus verifier passed with `--skip-determinism` on this worktree.
- The scoped audit matched all 32 Draft values, descriptions and source traces to the human sources and verified the display IDs, equivalent JSON and YAML items, and SQLite integrity and foreign keys. It also verified that unrelated JSONL rows and the ten out-of-scope friction display records were unchanged.
- The description audit had zero findings for the 32 Draft entries. Its ten short-description findings belong to the original out-of-scope Stubs.
- The dimension-status, asset-version and whitespace checks passed.

## Open questions

- The chalk value comes from five classroom trials quoted in Greenman's RPI report. The original trial report and the chalk and board grades remain unverified. A direct measurement with documented surfaces would make this placement easier to reproduce.
- The desk entry uses a wood-board analogue with kitchen film on a phone, and the barefoot entry uses the tangent of the acceptable walking angle on a wet tile. A named desktop finish with a measured slider and a direct plantar-skin friction measurement on a named tile would give narrower definitions for these entries.
- The bulk graphite value is the ordinary-air benchmark stated in a paper that investigated the effect of vacuum and vapors. A bulk self-mated test with named graphite grades and controlled humidity would make the benchmark more specific.
