# Duration rigor audit

## Scope and outcomes

- Reviewed all 60 Duration observations. Moved 50 sourced observations into
  [the curated source](../../dataset/raw/curated/duration.json), with definitions, reported values,
  source locators and derivations. Rewrote their plaques in [Duration descriptions](../../content/descriptions/duration/).
- Kept all 60 observation IDs and names. The chart now has 48 items, down from 50. Beryllium-8 decay,
  the 40-week pregnancy dating convention and the Prometheus bristlecone are newly selectable through
  the existing IDs for Nuclear Reaction, Human Pregnancy and Tree Lifetime. Five unsupported aggregates
  dropped out of the chart. Black Hole Lifetime and Primordial Black Hole Lifetime have defined model
  estimates in the archive and are still hidden.
- Replaced vague averages with named cases, including an Intel processor, a hospital lift planning
  example, a BBFC-rated trailer, a Samsung wash program, a Cunard itinerary, and a specific simulation of
  two galaxies. The site-creation entry uses the elapsed time between the first surviving commit and the
  last Duration edit that day. Hours of work before or between those commits are unknown.
- Every selected observation now has a direct source for its benchmark. Evidence is in the source locator
  and trace. The pipeline classifies official records and datasets as `official_dataset` and uses its
  existing `secondary_reference` class for web records such as research papers and manufacturer material.

## Observation value changes

All figures in these columns are in base seconds. The All Human Hours Ever figures are summed
person-seconds. The two hidden black-hole estimates are included.

| Observation | Old | New | Evidence |
| --- | ---: | ---: | --- |
| Planck Time | `5.39e-44` | `5.391247e-44` | [2022 recommended values, Table III](<https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf>) |
| Particle Resonance | `1e-24` | `4.47e-24` | [Light unflavored mesons, ρ(770), neutral Breit–Wigner full width](<https://pdg.lbl.gov/2024/tables/rpp2024-sum-mesons.pdf>) |
| Nuclear Reaction | `1e-22` | `1.18e-16` | [TUNL Nuclear Data Evaluation, ⁸Be, adopted ground-state width](<https://nucldata.tunl.duke.edu/nucldata/GroundStatedecays/08Be.shtml>) |
| Electron Orbit | `1.5e-16` | `1.52e-16` | [Bohr (1913), Part I, §1, stationary states and revolution frequencies](<https://doi.org/10.1080/14786441308634955>) |
| Molecular Vibration | `1e-13` | `1.16e-14` | [Hydrogen chloride (HCl), Experimental Vibrational Frequencies, fundamental mode](<https://cccbdb.nist.gov/exp2x.asp?casno=7647010&charge=0>) |
| Light Travel Time (1 meter) | `3.33e-09` | `3.3356409519815204e-09` | [SI defining constants, speed of light in vacuum](<https://www.bipm.org/en/publications/si-brochure>) |
| Weak Nuclear Decay | `1e-08` | `2.6033e-08` | [Light unflavored mesons, charged pion mean life](<https://pdg.lbl.gov/2024/tables/rpp2024-sum-mesons.pdf>) |
| Muon Lifetime | `2.2e-06` | `2.1969803e-06` | [MuLan Collaboration (2011), abstract](<https://doi.org/10.1103/PhysRevLett.106.041803>) |
| Neuron Firing | `0.001` | `0.00076` | [Electrophysiology and Morphology of Human Cortical Supragranular Pyramidal Cells in a Wide Age Range, Table 2, young adulthood](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11195274/>) |
| Cinema Frame | `0.042` | `0.041666666666666664` | [SMPTE ST 428-1, frame rates](<https://pub.smpte.org/latest/st428-1/st428-1-2019.pdf>) |
| Human Reaction Time | `0.2` | `0.213` | [Woods et al. (2015), abstract and Results, simple reaction time](<https://doi.org/10.3389/fnhum.2015.00131>) |
| Blink | `0.3` | `0.572` | [Kwon et al. (2013), Results and Discussion, all phases of a voluntary blink](<https://api.repository.cam.ac.uk/server/api/core/bitstreams/8e38c682-823c-45a7-a226-8f3fc2a11591/content>) |
| Heartbeat | `0.8` | `0.8333333333333334` | [NHANES 1999–2008, National Health Statistics Reports 41, abstract and adult results](<https://stacks.cdc.gov/view/cdc/12363>) |
| Elevator Floor Travel | `3` | `6.5` | [Health Technical Memorandum 08-02, Table 2 and §5.26](<https://www.england.nhs.uk/wp-content/uploads/2021/05/Lifts.pdf>) |
| Breathing Cycle | `4` | `3.7974683544303796` | [KORA FF4, respiratory-rate distribution and Results](<https://doi.org/10.1371/journal.pone.0318502>) |
| Washing Machine Cycle | `1800` | `900` | [Samsung WW90FG3M05AWEU product page, Quick Wash](<https://www.samsung.com/uk/business/washers-and-dryers/washing-machines/ww3000fm-front-loading-grade-a-energy-efficiency-hygiene-steam-drum-clean-9kg-white-ww90fg3m05aweu/>) |
| Feature Film Duration | `7200` | `7440` | [AFI Catalog of Feature Films, Jaws (1975), running time](<https://catalog.afi.com/Catalog/moviedetails/55193>) |
| Universe Scales Website Creation | `36000` | `31923` | [First commit through the last revision of the Duration draft on the same calendar day](<https://github.com/ethanuser/universe-scales/compare/b7f71bebabbdba8011e53d19081491c5fb47344b...0d0dbbd9c3d5e0561a8dc3e63df1f72596d56cc9>) |
| Transatlantic Crossing | `172800` | `604800` | [Cunard voyage M621B, Queen Mary 2, westbound Southampton to New York, September 2026](<https://www.cunard.com/en-us/find-a-cruise/M621B/M621B>) |
| Gamma-Ray Burst Afterglow | `1000000` | `83000000` | [De Pasquale et al. (2016), Introduction and Conclusions, last significant X-ray detection](<https://arxiv.org/abs/1602.04158>) |
| Human Pregnancy | `24000000` | `24192000` | [ACOG Committee Opinion 700, Methods for Estimating the Due Date, customary dating convention](<https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date>) |
| Dog Lifetime | `470000000` | `394470000` | [McMillan et al. (2024), Results, overall median survival of UK companion dogs](<https://doi.org/10.1038/s41598-023-50458-w>) |
| Human Lifetime | `2500000000` | `2493050400` | [NCHS United States Life Tables, 2024, Table 1](<https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-05.pdf>) |
| Cat Lifetime | `470000000` | `370486224` | [Teng et al. (2024), Results and life table, all UK companion cats at age 0](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11156239/>) |
| Tree Lifetime | `3150000000` | `154632240000` | [National Park Service, The Prometheus Story, ring count and age estimate](<https://www.nps.gov/grba/learn/historyculture/the-prometheus-story.htm>) |
| Human Civilization | `126000000000` | `164099520000` | [Metropolitan Museum of Art, Uruk: The First City, description of the city by about 3200 BCE](<https://www.metmuseum.org/essays/uruk-the-first-city>) |
| Ice Age Cycle | `12600000000000.0` | `3155760000000` | [Lisiecki and Raymo (2005), late Pleistocene, benthic oxygen isotope stack and 100-kyr band](<https://doi.org/10.1029/2004PA001071>) |
| Geological Epoch | `31500000000000.0` | `81049384080000.0` | [International Chronostratigraphic Chart, base of Pleistocene and base of Holocene](<https://stratigraphy.org/chart/>) |
| Dinosaurs Extinction | `2080000000000000.0` | `2084158576800000.0` | [Renne et al. (2013), argon–argon dating of the Cretaceous–Paleogene boundary](<https://pubmed.ncbi.nlm.nih.gov/23393261/>) |
| Continental Drift Timescale | `315000000000000.0` | `725824800000000.0` | [USGS Pinnacles offset reconstruction; see also Bulletin 2195](<https://www.usgs.gov/media/images/pinnacles-california-offset-san-andreas-fault>) |
| Galactic Rotation Period | `2000000000000000.0` | `6880000000000000.0` | [Eilers et al. (2019), §2 solar radius and solar-circle circular velocity from Results](<https://arxiv.org/abs/1810.09466>) |
| All Human Hours Ever | `1.45e+20` | `6.6e+19` | [Population Reference Bureau, Table 1, population column through 2022](<https://www.prb.org/news/how-many-people-have-ever-lived-on-earth/>) |
| Main Sequence Lifetime | `1e+17` | `3.15576e+17` | [NASA Goddard, The Life Cycles of Stars, main sequence](<https://imagine.gsfc.nasa.gov/science/objects/stars1.html>) |
| Galaxy Merger Timescale | `1e+17` | `3.471336e+16` | [Lotz et al. (2008), §4.3 and Table 6, fiducial prograde–prograde SbcPP equal-mass merger](<https://arxiv.org/html/0805.1246>) |
| Planetary System Lifetime | `1e+17` | `3.15576e+18` | [Zink, Batygin & Adams (2020), abstract and Conclusions](<https://arxiv.org/abs/2009.07296>) |
| Earth Age | `1.45e+17` | `1.43271504e+17` | [USGS Geologic Time, Age of the Earth, lead isotope chronometry](<https://pubs.usgs.gov/gip/geotime/age.html>) |
| Universe Age | `4.35e+17` | `4.354002072e+17` | [Planck Collaboration (2018 results VI), Table 2, TT,TE,EE+lowE+lensing, base ΛCDM](<https://arxiv.org/abs/1807.06209>) |
| Sun Age | `1.45e+17` | `1.4413302648e+17` | [Connelly et al. (2012), lead–lead ages of calcium–aluminum-rich inclusions (CAIs)](<https://pubmed.ncbi.nlm.nih.gov/23118187/>) |
| Primordial Black Hole Lifetime | `1e+60` | `4e+17` | [Page (1976), discussion following the mass-loss equations, survival to the present](<https://doi.org/10.1103/PhysRevD.13.198>) |
| Black Hole Lifetime | `3.15e+67` | `3.65752584e+74` | [Page (2013), Eq. 4, one solar mass](<https://arxiv.org/abs/1301.4995>) |

## Unit factor changes

The factor multiplies the stored seconds to produce the selected display unit. The names and symbols
follow the existing site conventions. Julian years use 365.25 days exactly. The Gregorian mean month
uses 146,097 days divided by 4,800 months. SI submultiples and the base second kept their numeric factors.

| Unit | Old factor | New factor | Evidence |
| --- | ---: | ---: | --- |
| minutes | `0.0166667` | `0.016666666666666666` | [BIPM SI Brochure, Table 8](https://www.bipm.org/en/publications/si-brochure) |
| hours | `0.000277778` | `0.0002777777777777778` | [BIPM SI Brochure, Table 8](https://www.bipm.org/en/publications/si-brochure) |
| days | `1.15741e-05` | `1.1574074074074073e-05` | [BIPM SI Brochure, Table 8](https://www.bipm.org/en/publications/si-brochure) |
| weeks | `1.65344e-06` | `1.6534391534391535e-06` | [USNO Astronomical Almanac glossary](https://aa.usno.navy.mil/faq/asa_glossary) |
| years | `3.17098e-08` | `3.168808781402895e-08` | [JPL Astrodynamic Parameters](https://ssd.jpl.nasa.gov/astro_par.html) |
| centuries | `3.17098e-10` | `3.168808781402895e-10` | [100 JPL Julian years](https://ssd.jpl.nasa.gov/astro_par.html) |
| months | `3.8026486208174e-07` | `3.802648620817372e-07` | [USNO Gregorian leap-year rule](https://aa.usno.navy.mil/faq/leap_years) |
| decades | `3.1688087814029e-09` | `3.168808781402895e-09` | [10 JPL Julian years](https://ssd.jpl.nasa.gov/astro_par.html) |
| millennia | `3.1688087814029e-11` | `3.168808781402895e-11` | [1,000 JPL Julian years](https://ssd.jpl.nasa.gov/astro_par.html) |
| Planck times | `1.854858473678115e+43` | `1.854858439986148e+43` | [2022 CODATA Planck time, Table III](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) |

## Aggregate and archived drafts

All Human Hours Ever integrates the thirteen Population Reference Bureau benchmark populations from
190,000 BCE through 2022. Each segment uses constant proportional growth between published endpoints.
The integral is 2.089 trillion person-years, or about 18 quadrillion person-hours. The raw observation
records the benchmarks and formula. The displayed number uses two significant digits to reflect sparse
prehistoric data. [PRB Table 1](https://www.prb.org/news/how-many-people-have-ever-lived-on-earth/)

| Archived estimate | Old value (s) | Audit finding |
| --- | ---: | --- |
| All Mammal Hours Ever | `3e24` | Modern wild-mammal biomass cannot reconstruct past worldwide counts. [Greenspoon et al.](https://doi.org/10.1073/pnas.2204892120) |
| All Vertebrate Hours Ever | `1e29` | No usable time series of individual counts across land and water. [Bar-On et al.](https://doi.org/10.1073/pnas.1711842115) |
| All Insect Hours Ever | `3e33` | A modern ant estimate covers a subset of living insects. [Schultheiss et al.](https://doi.org/10.1073/pnas.2201550119) |
| All Animal Hours Ever | `1e34` | Available biomass data do not give individual counts over geological time. [Bar-On et al.](https://doi.org/10.1073/pnas.1711842115) |
| All Plant Hours Ever | `3e41` | Biomass cannot yield historical individual counts, and clonal growth requires a counting convention. [Bar-On et al.](https://doi.org/10.1073/pnas.1711842115) |
| All Fungi Hours Ever | `3e43` | Historical counts require a fungal individuality rule and evidence beyond total mass. [Bar-On et al.](https://doi.org/10.1073/pnas.1711842115) |
| All Microbial Hours Ever | `1e46` | A modern prokaryote census provides no time series across Earth's history. [Whitman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC33863/) |
| All Life Hours Ever | `1.08e47` | Cumulative cells produced is a different quantity from the integral of standing abundance. [Crockford et al.](https://pubmed.ncbi.nlm.nih.gov/37827153/) |
| Micro Black Hole Lifetime | `1e-20` | Evaporation requires an initial mass and model. The draft specified neither. [Hawking](https://inspirehep.net/literature/101338) |
| Neutron Star Lifetime | `1e32` | The draft stated a quantum-tunneling endpoint without a source or definition. [NASA NICER](https://www.nasa.gov/mission/nicer/) |

These ten values survive as excluded historical rows. Their archive notes distinguish the original
draft citation from current scientific context.

## Images and rebuild

- Replaced the full image and thumbnail for all 48 selectable observations. The old images
  lacked per-item provenance. Some depicted unrelated subjects, including a traffic sign for Blink
  and an AI/Human switch for Human Civilization.
- The new set contains 41 original CC0 diagrams and seven credited images from NASA, NPS, USGS,
  ESA/Hubble and The Met, including the existing NASA WMAP-based sky map. The Antennae image
  illustrates an observed merger and carries its credit in the image. The modeled timing comes from
  a separate simulation. The Pleistocene ice curve and physiological traces are illustrations.
- Removed ten uncredited image pairs for the hidden draft entries that had assets. Images outside
  this 60-observation corpus were outside the audit. No 3D assets were involved.
- The [credit catalog](../../images/credits/duration.json) records licenses, source URLs,
  input hashes and both output hashes per image. The [image builder](../../scripts/build_duration_images.py)
  uses Pillow 12.3.0. `--check` regenerates and compares diagrams locally and verifies the recorded
  hashes of imported images. With the staged originals, it also regenerates and compares the imports.

From the worktree root:

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension duration
node scripts/build_status.cjs
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_duration_images.py --photo-dir /private/tmp/duration-media --download
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_duration_images.py --check
```

## Verification

- Node tests passed (283). Python ran 178 tests with one existing skip.
- The Duration description audit passed for all 48 selected observations with zero issues.
  The dataset verifier passed with `--skip-determinism` to avoid an unscoped rebuild.
- The scope check found 60 stable Duration IDs, byte-identical non-Duration observation, content
  and writer-packet rows, matching frontend YAML copies, and clean integrity and foreign-key
  checks in both SQLite copies.
- The status and version checks passed. All 96 image files decoded and matched their credit
  hashes. A fresh download of the six external image inputs reproduced the worktree image
  and thumbnail hashes. The WMAP-based image uses the pinned local Area asset.
- The 48 thumbnails were visually reviewed as a contact sheet. Chromium displayed the Blink
  plaque, image and source link in the desktop chart. At 390 px, tapping Planck Time
  loaded its thumbnail, plaque and source link. The app toolbar clipped the top of the
  mobile tooltip and a tap logged a pre-existing `isTouchPointer is not defined` error
  in the shared chart zoom filter. The browser check served the site's
  downloaded CDN scripts locally because the sandboxed Chromium process could not reach the
  CDN directly.
- Diff whitespace check passed.

## Open questions

- A historical biosphere aggregate would need a definition of individual, a time-dependent abundance
  model and an uncertainty range. A current abundance snapshot would answer a different question.
- The 48 sourced display items meet the 24-item requirement and are two below the preferred target.
  A future expansion can add separately sourced examples instead of filling gaps with generic estimates.
- Several publishers rate-limit automated clients. The report links the original papers, standards,
  agency sources and archived versions that were used to verify the values.
