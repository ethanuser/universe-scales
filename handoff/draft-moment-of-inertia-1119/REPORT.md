# Moment of inertia draft pass

Promoted all 30 requested entries from Stub to Draft and added five sourced entries in gaps in the scale. The dimension now has 35 Draft items out of 44. All 39 original display IDs are preserved. The plaques explain how the mass and axis affect the spin. The raw observations record the axis, numerical inputs, source locator, and relevant assumptions or conversions.

## Value changes

All values are in kg m². A named representative's value applies to that particular object and axis.

| Entry | Previous | Revised | Evidence and basis |
| --- | ---: | ---: | --- |
| Dust mote sphere | 1e-24 | 1.4e-23 | Uniform 10 µm mineral sphere at 2.6 g/cm³. [Particle sizes](https://www.powdertechnologyinc.com/product/iso-12103-1-a2-fine-test-dust/), [solid density](https://www.powdertechnologyinc.com/wp-content/uploads/2023/12/SDS.Arizona-Test-Dust.20-May-2020-US-version.pdf) |
| Hard-drive platter | 7e-6 | 2.1e-5 | A single 95 mm glass annulus at the midpoint of the reported density interval. [Substrate dimensions](https://patents.google.com/patent/WO2003024664A2/en), [glass density](https://patents.google.com/patent/WO2015033800A1/en) |
| Golf ball | 8.37437097e-6 | 8.36e-6 | Uniform sphere at the mass and diameter limits. [USGA and R&A test protocol](https://www.usga.org/content/dam/usga/pdf/Equipment/TPX3008-GolfBallWeightSizeTestProtocol.pdf) |
| CD about its center | 1e-5 | 2.925e-5 | Standard audio CD outline, with a 16 g example mass inside the allowed range. [IEC 60908:1999, section 5](https://audio-union.com/wp-content/uploads/2023/02/Red-Book-Audio-Recording-Compact-Disc-Digital-Audio-System-IEC-60908-Second-Edition-1999-02-ISBN-2-8318-4638-2.pdf) |
| Yo-yo | 2e-5 | 2.45e-5 | Uniform disk approximation at the Da Vinci's mass and diameter. [Yoyofriends specifications](https://yoyofriends.store/blogs/story/the-story-of-da-vinci) |
| Smartphone about center | 0.0005204166666666667 | 0.000530 | Uniform rectangular plate at the iPhone 16 Plus body mass and dimensions. [Apple specifications](https://support.apple.com/en-us/121030) |
| Bowling ball | 0.033 | 0.0270 | Undrilled 15 lb Phaze II about its low-radius-of-gyration axis. [Storm technical sheet](https://www.stormbowling.com/medias/Storm_Phaze%20II_tech%20sheet.pdf) |
| Broomstick | 0.0833 | 0.1014 | Slender-rod estimate for a 1.56 m, 0.5 kg handle about its midpoint. [Vikan datasheet](https://www.vikan.com/api/download/ProductSheet/2925155-G_Product_Data_Sheet_EN.pdf?static=true) |
| Bicycle wheel | 0.14 | 0.12 | Rear wheel spin-axis value from a bicycle dynamics benchmark. [Meijaard et al., Table 1](https://bicycle.tudelft.nl/schwab/Publications/meijaard2007linearized.pdf) |
| Baseball bat about handle | 0.22 | 0.210 | Representative 34-inch wooden bat at the six-inch laboratory pivot, converted from 11,500 oz in². [Daniel A. Russell, Penn State](https://www.acs.psu.edu/drussell/bats/besr.html) |
| Engine flywheel | 0.30 | 0.092 | Sum of the primary and secondary assembly inertias of a fitted dual-mass flywheel. [Power transmission study, section 5](https://www.mdpi.com/2073-8994/11/2/187) |
| Figure skater with arms in | 0.50 | 0.363 | Compact posture in a paired textbook example for a 60 kg skater. [OpenStax, Example 10.14](https://openstax.org/books/college-physics-ap-courses-2e/pages/10-5-angular-momentum-and-its-conservation) |
| Motorcycle wheel | 0.7168 | 0.6209 | Published front-wheel spin-axis parameter. [Motorcycle roll study, Table 2](https://www.mdpi.com/1424-8220/21/19/6626) |
| Car wheel | 1.2 | 0.581 | Sum of tire and wheel contributions for a 175/70 R13 MXT assembly. [Michelin, p. 21](https://docenti.ing.unipi.it/guiggiani-m/Michelin_Tire_Rolling_Resistance.pdf) |
| Door about its hinge | 1.5 | 2.2 | Uniform-plate estimate for a 30 in, roughly 25 lb door slab about its vertical edge. [Door Axis product specifications](https://ironcinder.com/products/door-axis-30-in-x-80-in-flush-smooth-hollow-core-composite-interior-door-slab) |
| Figure skater | 2.0 | 2.9 | Axel study mean as reproduced in the biomechanics literature. [Sharp, Table 2.2](https://scholarworks.montana.edu/bitstreams/8e195c1b-2bee-43fa-8e36-76b34d68f5e1/download), [Albert and Miller](https://doi.org/10.1123/jab.12.1.72) |
| Person on swivel chair | 2.5 | 3.0 | Illustrative person-plus-stool value. The exercise accounts for the hand weights separately. [University of Saskatchewan tutorial](https://artsandscience.usask.ca/physics/students/undergraduates/115-and-117/pdfs/2013_p117_tutorial_questions.pdf) |
| Ice skater with arms out | 4.0 | 2.34 | Extended posture in the same textbook example as the arms-in skater. [OpenStax, Example 10.14](https://openstax.org/books/college-physics-ap-courses-2e/pages/10-5-angular-momentum-and-its-conservation) |
| Truck wheel | 20.0 | 16.72 | Dynamometer software estimate for one assembly with a 315/70 R22.5 tire. [Dynamometer study, Table 5](https://www.mdpi.com/1996-1073/15/13/4869) |
| Merry-go-round | 400 | 285 | Platform inertia from video of the outward run, with reported uncertainty of ±40 kg m². [Van Hook et al., Table I](https://doi.org/10.1119/1.2432083), [full text](https://www.researchgate.net/publication/243716024_Playground_Physics_Determining_the_Moment_of_Inertia_of_a_Merry-Go-Round) |
| Car | 3500 | 2618 | Measured yaw inertia of a 1991 Honda Accord LX with one occupant and zero ballast. [NHTSA, test V341A](https://static.nhtsa.gov/nhtsa/downloads/NRD/Research/pre-2026/sae1999-01-1336.pdf) |

Nine values were verified and retained. Ping-pong ball uses the ITTF's 40 mm diameter and 2.7 g mass. Soccer ball and basketball use shell estimates within the respective rules. The four 1 kg, 10 cm-radius shapes and the two 1 kg, 1 m rods reproduce from the rigid-body formulas and now carry the derived value type. [ITTF, section 2.3](https://documents.ittf.sport/sites/default/files/public/2026-02/2026_Statutes_v1_consolidated_clean.pdf), [IFAB, Law 2](https://www.theifab.com/laws/latest/the-ball/), [FIBA, Basketball Equipment 2.4](https://assets.fiba.basketball/image/upload/documents-corporate-fiba-official-rules-2024-official-basketball-rules-and-basketball-equipment.pdf), [OpenStax, Figure 10.20](https://openstax.org/books/university-physics-volume-1/pages/10-4-moment-of-inertia-and-rotational-kinetic-energy)

## Added entries

| Entry | Value (kg m²) | Evidence and basis |
| --- | ---: | --- |
| Grain of beach sand | 1.4e-16 | Uniform quartz sphere at the low end of the reported range of median diameters for Gulf Coast surf-zone sand. [USGS methods](https://pubs.usgs.gov/of/2012/1234/methods.html) |
| Small raindrop | 1.7e-14 | Uniform 0.8 mm water sphere, within the size range where drops stay nearly round. [NASA precipitation mission](https://gpm.nasa.gov/science/anatomy-of-a-raindrop), [USGS water density](https://www.usgs.gov/water-science-school/science/water-density) |
| Apollo 11 spacecraft docked | 7.253e5 | Transverse inertia of the docked modules, converted from 534,981 slug ft². [NASA mission report, Table A-I](https://sma.nasa.gov/SignificantIncidents/assets/apollo-11-mission-report.pdf), [NIST unit factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9) |
| Comet 67P about its spin axis | 1.899e19 | Largest principal moment from the Rosetta shape model at uniform density. [Attree et al.](https://doi.org/10.1051/0004-6361/201834415), [author preprint](https://arxiv.org/abs/1901.02806) |
| Vesta about its spin axis | 7.65e30 | Dawn-derived polar coefficient converted using the 265 km reference radius and JPL mass. [Park et al.](https://www.nature.com/articles/s41550-025-02533-7.pdf), [JPL mass](https://trek.nasa.gov/vesta/jpl/assets/quickfacts/vesta/quick-facts.html) |

## Rebuild and assets

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension moment-of-inertia
node scripts/build_status.cjs
```

The five additional entries ship without dedicated images or models.

## Checks

- Node suite passed all 283 tests.
- Python suite ran 178 tests with one skip and emitted resource warnings from the neuron model tests.
- Dimension status and version checks passed. The corpus verifier passed with `--skip-determinism`.
- The scoped content audit flagged only nine pre-existing short descriptions outside the requested list. All 35 drafted entries passed its content checks.
- Scoped verification reproduced the 35 reviewed values, preserved all original IDs, and confirmed that the nine untargeted items and other dimensions' JSONL rows were intact. The staged build reproduced the dimension JSON, frontend and site YAML, and canonical observation, content, qualifier, and source-link rows.
- `git diff --check` passed.

## Open questions

The arms-in and arms-out values use the same illustrative 60 kg skater. The separate Axel estimate and stool exercise describe different scenarios. Direct posture-matched measurements could replace the classroom values if available. Direct measurements of a representative CD and the cited yo-yo, door, and truck wheel would refine those estimates.
