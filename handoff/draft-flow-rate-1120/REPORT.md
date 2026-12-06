# Flow Rate draft and source audit

Wrote museum-plaque descriptions and attached quantitative sources for all 30 requested entries.
The catalog now has 41 display entries, 33 at Draft. Three new benchmarks fill sparse regions
at the low end, between engineered flows and rivers, and at the scale of ocean currents. All 38
prior display IDs were retained. The raw records for the eight remaining display stubs and five
alternate observations were preserved.

The raw source trace records the instrument, model, experiment, station, averaging window or
specified condition that makes each rate interpretable. The three shower entries represent the
WaterSense rating limit, the U.S. federal showerhead limit and measured showers in the 2016
household study. The faucet entries are a rated kitchen model and a bathroom sink limit. The
two drip emitters represent a low-flow agricultural line and a consumer garden outlet.

## Value audit

All old and new values below are in m³/s. Table values are rounded for readability. The raw
records preserve the computation and the source's units.

| Item | Old | New | Basis and source |
| --- | ---: | ---: | --- |
| Patch-clamp perfusion | 1e-13 | 3e-11 | 30 nL/s through the capillary. [Vorobjev, Sharonova and Haas](https://pubmed.ncbi.nlm.nih.gov/8912205/) |
| Microfluidic channel | 1e-12 | 1e-12 | About 60 nL/min estimated from tracer transit. The seed's picoliter wording was corrected. [Sun et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2605317/) |
| Inkjet nozzle | 1e-11 | 1e-11 | Nominal 10 pL drops at 1 kHz from one Dimatix nozzle. [Printing experiment](https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/print4fab/27/1/art00103_2) |
| Insulin pump basal delivery | 5e-11 | 1.388889e-13 | Omnipod DASH low basal bench-test setpoint, 0.5 µL/h. [Insulet technical guide](https://www.omnipod.com/sites/default/files/omnipod-dash_technical-user-guide_is-english.pdf) |
| Drip irrigation emitter | 1e-9 | 9.722222e-8 | One Netafim Streamline X outlet rated 0.35 L/h at 1 bar. [Netafim specification](https://www.netafim.com/siteassets/documentos/lineas-de-goteo/nov2023_kc_023-streamline-x-technical-ps-231026.pdf?v=4af75c) |
| IV drip | 1.7e-8 | 2.083333e-8 | 75 mL/h gravity flow example. [Johor health department, §1.8](https://jknjohor.moh.gov.my/jknj/wp-content/uploads/2025/01/Essential-Guidelines-for-Emergency-Drugs-Preparation-and-Administration-in-Johor-EMTS.pdf) |
| Garden drip emitter | 5.555556e-7 | 5.555556e-7 | Pressure-regulating garden outlet rated at 2 L/h. [GARDENA specification](https://www.gardena.com/uk/products/watering/micro-drip-system/endline-drip-head-2-lh-pressure-regulating/970619001.html) |
| Espresso shot extraction | 1e-6 | 1e-6 | 25 mL including crema, using the 25 s optimal pull. [Consorzio specification](https://www.espressoitalianotradizionale.it/il-disciplinare/), [Istituto Espresso Italiano cup description](https://iei.coffee/en/espresso-italiano-certificato/) |
| Pour-over coffee dripper | 1.666667e-6 | 1.428571e-6 | 300 mL input water over a 210 s brew cycle. [Kasuya’s V60 recipe](https://www.hario.co.uk/blogs/hario-ambassadors/hario-v60-recipe-interview-with-hario-ambassador-tetsu-kasuya) |
| Blood through the aorta | 5e-5 | 3.96e-4 | 396 mL/s mean peak ascending-aorta flow, measured by 4D flow MRI. [MRI comparison, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5096729/) |
| Water-efficient shower head | 5e-5 | 1.261804e-4 | WaterSense rated maximum, 2.0 US gal/min. [EPA specification](https://www.epa.gov/sites/default/files/2018-07/documents/ws-products-specification-showerheads-v1-1.pdf) |
| Cardiac output | 8.3e-5 | 8.8e-5 | 5.28 L/min resting mean in seven healthy adult volunteers. [Thermodilution study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2689346/) |
| Kitchen faucet | 1e-4 | 1.135624e-4 | Delta 19842-DST rating, 1.8 US gal/min at 60 psi. [Delta specification](https://www.deltafaucet.com/kitchen/product/19842-DST.html) |
| Faucet | 1e-4 | 9.463529e-5 | WaterSense private bathroom faucet maximum of 1.5 US gal/min at 60 psi. [EPA technical sheet](https://www.epa.gov/system/files/documents/2023-08/ws-homes-TRM-3-BathroomSinkFaucetsTechSheet.pdf) |
| Garden sprinkler | 1e-4 | 9.526620e-5 | R-VAN18 at 270° and 45 psi, 1.51 US gal/min. [Rain Bird performance table](https://www.rainbird.com/sites/default/files/media/documents/2018-02/bro_R-VAN-Reference_standard.pdf) |
| Human resting breathing air intake | 1.25e-4 | 1.25e-4 | 7.5 L/min adult male at rest in the Reference Man compilation. [California OEHHA, Table 3.6](https://oehha.ca.gov/sites/default/files/media/downloads/crnr/chapter32012.pdf) |
| Shower head | 1.6e-4 | 1.577255e-4 | U.S. limit of 2.5 US gal/min at 80 psi flowing pressure. [10 CFR 430.32(p)](https://www.ecfr.gov/current/title-10/chapter-II/subchapter-D/part-430/subpart-C/section-430.32) |
| CPAP machine airflow | 1.666667e-4 | 3e-3 | AirSense 10 maximum of 180 L/min with standard air tubing at 4 cm H₂O. [ResMed test table](https://document.resmed.com/en-us/documents/products/machine/airsense-series/user-guide/airsense10_userguide_eur0_row.pdf) |
| Shower | 2e-4 | 1.324894e-4 | Measured 2.1 US gal/min average in the 2016 household study. [Peter Mayer’s EPA submission, Table 2](https://www.epa.gov/sites/default/files/2021-02/documents/watersense_frn_comment_compilation_08-28-20.pdf) |
| Garden hose | 3e-4 | 6.939922e-4 | 11 US gal/min for a 100 ft, 5/8 in hose at about 40 psi. [Iowa State Extension](https://yardandgarden.extension.iastate.edu/article/1996/6-28-1996/hosecare.html) |
| Toilet flush peak flow | 2e-3 | 1.19e-3 | Measured 1.19 L/s for one flush in a 1 m horizontal fixture branch. [CIB W062 proceedings, Fig. 9](https://www.irbnet.de/daten/iconda/CIB_DC30478.pdf) |
| Fire hose | 1e-2 | 1.009443e-2 | 160 US gal/min at 50 psi for the named nozzle. [Task Force Tips catalog](https://webdataapi.tft.com/documents/lot-022_rev29.pdf) |
| Fire hydrant | 1e-1 | 9.24e-2 | Observed total of 92.4 L/s through two outlets on one hydrant in the November 2020 test. [Mississauga test, Nozzle 1 + 2](https://www.mississauga.ca/wp-content/uploads/2022/02/04162750/W7_900_Functional_Servicing_and_Stormwater_Management_Report_Nov2021.pdf) |
| Oil pipeline segment | 1 | 0.8516511 | 462,821 barrels per day, Trans Alaska Pipeline System, 2025 mean. [Alyeska](https://www.alyeska-pipeline.com/taps-operations-flow-assurance/) |
| Municipal water main | 1 | 0.3953778 | Flow through an assumed 16 in bore at Cotati's 10 ft/s design ceiling. [Cotati Water Design Standards, §VII](https://www.cotaticity.gov/DocumentCenter/View/472/Volume-1---Design-Standards-PDF) |
| Old Faithful eruption | 14 | 0.11625 | Measured 27.9 m³ mean volume divided by a representative 240 s eruption. The authors report 3–5 minutes for longer eruptions. [Yellowstone Volcano Observatory](https://www.usgs.gov/observatories/yvo/news/how-much-water-erupts-old-faithful-geyser) |
| Thames River | 65 | 65.3 | Mean of 51,134 daily gauged values at Kingston from 1883 through 2022. [Station 39001](https://nrfa.ceh.ac.uk/data/station/info/39001), [daily CSV](https://nrfaapps.ceh.ac.uk/nrfa/ws/time-series?format=nrfa-csv&station=39001&data-type=gdf) |
| Colorado River | 620 | 505.5 | 17,850 ft³/s at Lees Ferry over water years 1912–1962, before Glen Canyon Dam regulated flow. [USGS station 09380000, average discharge](https://pubs.usgs.gov/wdr/WDRUT02/PDF/ADRUT02.pdf) |
| Hoover Dam penstock | 700 | 86.7 | 49,000 ft³/s estimated combined turbine capacity divided across 16 branches. [Reclamation Hydrology Technical Appendix](https://www.usbr.gov/ColoradoRiverBasin/post2026/draft-eis/docs/vol-3/P26-DEIS-TA-15.pdf), [Reclamation construction history](https://www.usbr.gov/history/hoover.html) |
| Niagara Falls | 2,400 | 2,832 | Treaty minimum of 100,000 ft³/s during specified daytime tourist-season hours. [International Joint Commission](https://www.ijc.org/en/nbc/watershed/faq/2) |
| NIST nanoflow meter | New | 1.666667e-14 | Demonstrated 1 nL/min optical measurement. [NIST research paper](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956719) |
| Kīlauea lava discharge | New | 7 | Approximate early May 2018 whole-field dense-rock-equivalent rate. [Dietterich et al.](https://link.springer.com/article/10.1007/s00445-021-01443-6) |
| Antarctic Circumpolar Current transport | New | 1.733e8 | Mean transport of 173.3 Sv across Drake Passage from 2007–2011 moorings. [Donohue et al.](https://ri.conicet.gov.ar/server/api/core/bitstreams/8447593f-5ef7-4863-9858-69c45bcbae92/content) |

## Rebuild and checks

Rebuilt only Flow Rate from its raw JSON and Markdown. No model or asset work was needed.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension flow-rate
node scripts/build_status.cjs
```

- Node suite passed all 283 tests. Python suite ran 178 tests with one existing skip.
- The status, asset-version and whitespace checks passed.
- The dataset verifier passed with `--skip-determinism`. A separate staged verification
  reproduced both YAML copies, dimension JSON and selected SQLite relations exactly. The canonical
  and exported SQLite copies were byte-identical, and the 2,430 unrelated records in each of the
  observation, content and writer-packet JSONL files matched the starting revision.
- The content audit found only the eight existing short descriptions outside the requested set.
  All 33 plaques added here passed the audit. The exported data preserved all 38 original display
  IDs and every field for the eight unchanged display items.

## Open questions

- The Old Faithful example combines the study-wide volume mean with a chosen four-minute
  duration. An eruption-by-eruption discharge statistic would require paired volumes and
  durations. The Hoover figure is an arithmetic share of plant capacity. An individual
  turbine-branch curve would need an operating head and a named unit.
- The municipal main example uses nominal diameter as bore. A measured service-flow example
  would need a named main, actual internal diameter and operating conditions.
