# Length rigor audit

Reviewed the 258 displayed Length observations and their thumbnails against the catalog and prior source traces. This pass corrected five item values, three unit conversions and 23 descriptions, and changed 22 measurement links. All 258 displayed IDs and names are preserved. All 258 source traces now have a locator. The metadata audit counts 76 traces with an explicit source basis as well as a locator, up from five. [Measurement ledger](MEASUREMENT_LEDGER.md)

The audit replaced several indirect sources with the original design report, survey, structural deposit or observing team's account. The Lolong marker now links to the measurers' 6.17 m dorsal tape measurement. The Carina marker uses the projected long axis of the CTIO image at the adopted 7,500-light-year distance, about 289 light-years, shown as about 300 light-years. The iron-56 plaque explains that the one-significant-figure 10 fm marker comes from the 9.65 fm diameter of a uniform sphere with the observed charge radius. [Lolong measurement](https://www.researchgate.net/publication/265511442_Here_be_a_dragon_exceptional_size_in_a_saltwater_crocodile_Crocodylus_porosus_from_the_Philippines) [Carina field and calibration](../../content/visualizations/models/sources/carina-model.md) [Nuclear charge radii](https://doi.org/10.1016/j.adt.2011.12.006)

## Item value changes

| Item | Previous | Revised | Measurement basis |
| --- | ---: | ---: | --- |
| Mariana Trench | 11,000 m | 10,935 m | Deepest observed seafloor in the eastern Challenger Deep below mean sea level, with ±6 m uncertainty at 95% confidence. [Greenaway et al. 2021, §4.3](https://repository.library.noaa.gov/view/noaa/33477) |
| Deimos | 12,540 m | 12,400 m | Double the JPL mean radius of 6.2 ± 0.24 km. [JPL satellite physical parameters](https://ssd.jpl.nasa.gov/sats/phys_par/sep.html) |
| Large Hadron Collider Ring | 27,000 m | 26,659 m | Design circumference of 26,658.883 m, rounded to a meter to match the existing model's unrolled path. [CERN LHC Design Report, Vol. I, Table 2.1](https://cds.cern.ch/record/787922/files/CERN-2004-007.pdf#page=12) |
| Saturn's Rings | 280,360 km | 280,448 km | Double the F ring's nominal dense-core semimajor axis of 140,224 km. The F ring is eccentric and its width varies. [NASA PDS Ring-Moon Systems Node](https://pds-rings.seti.org/saturn/saturn_rings_table.html) |
| Sagittarius A* Event Horizon | 25.4 million km | 24.52 million km | Schwarzschild coordinate diameter using the 4.152-million-solar-mass noise-model fit already used by the explorer. [GRAVITY Collaboration 2019, Table 1](https://arxiv.org/html/1904.05721v1#S3.T1) [IAU nominal solar mass parameter](https://arxiv.org/abs/1510.07674) |

## Unit conversion changes

Length unit conversion factors multiply the value in meters.

| Unit | Previous factor | Revised factor | Basis |
| --- | ---: | ---: | --- |
| Astronomical unit | 6.6845871226706e-12 | 6.684587122268445e-12 | Reciprocal of exactly 149,597,870,700 m. [IAU 2012 Resolution B2](https://www.iau.org/Iau/Iau/Publications/List-of-Resolutions.aspx) |
| Parsec | 3.2407792896664e-17 | 3.240779289444365e-17 | Reciprocal of 648,000 au divided by π. [IAU 2015 Resolution B3, supporting paper](https://arxiv.org/abs/1510.07674) |
| Planck length | 6.187927353732898e+34 | 6.18714249917247e+34 | Reciprocal of the catalog's 2022 CODATA value, 1.616255e-35 m. [NIST CODATA](https://physics.nist.gov/cgi-bin/cuu/Value?plkl) |

## Images and models

- Replaced 13 originals and matching thumbnails. The ant and paramecium now show the benchmark species. The tardigrade uses the three X-ray nano-CT views of the measured specimen. Carina uses the uncropped CTIO field, and the nuclear pore shows the human PDB 7R5K scaffold from the existing explorer model. Eight original CC0 diagrams illustrate A4, optical fiber, mycoplasma width, the foveal cone outer segment, the LHC circumference, the two event horizons and the Planck sound horizon. [Image inputs and SHA-256 pins](image_inputs.json) [Length credits](../../images/credits/length.json)
- The Sagittarius A* diagram distinguishes its coordinate horizon from the observed radio ring. The two circles use the ratio between the 24.52-million-km horizon and the apparent linear span of the 51.8 μas EHT ring at 8,178 pc. [EHT Collaboration 2022](https://doi.org/10.3847/2041-8213/ac6674)
- The LHC, Saturn's rings and Sagittarius A* model references now agree with the calibrated values in the dataset. The Deimos mesh scales from the catalog's mean diameter at runtime. The existing Mariana cutaway uses western-basin terrain and a local depth adjustment to the separately measured eastern-basin sounding. The iron-56 model caption now spells out its uniform-charge comparison. All GLB bytes are preserved. [LHC](../../content/visualizations/models/sources/measured-lhc-ring.md) [Saturn](../../content/visualizations/models/sources/nasa-saturn-main-rings.md) [Sagittarius A*](../../content/visualizations/models/sources/space3d3-sgr-a-horizon.md) [Deimos](../../content/visualizations/models/sources/nasa-deimos.md) [Mariana Trench](../../content/visualizations/models/sources/mapzen-mariana-trench-dem.md)

## Rebuild and checks

Run from the repository root. Use the project Python at `/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python` for the `python` commands.

```sh
python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python handoff/audit-length-1201/rebuild_images.py
python handoff/audit-length-1201/rebuild_images.py --check
python3 scripts/bump_versions.py --check
```

- Node passed 326 tests. Python ran 195 tests with one skip. The scoped rebuild dry run, dataset verifier with `--skip-determinism`, status and version checks, both SQLite integrity and foreign-key checks, and `git diff --check` passed. All 2,371 non-Length rows in each of the shared observation, content and writer exports match the baseline byte for byte. Both frontend Length YAML copies match.
- All 13 unit conversions were checked independently against their definitions. All 258 displayed images and thumbnails decoded and matched credit records. The 13 new pairs reproduced byte for byte. The prose audit flagged 16 plaques of 51–54 words, down from 19. It found no other issues.
- Offline asset verification passed for 292 GLBs and 302 exact-name matches. The LHC, Saturn, Sagittarius A* and Mariana builders reproduced their existing GLBs byte for byte. The five revised-value models passed offline bounds inspection and produced CPU previews.
- Chromium model lab stopped at launch because macOS denied Mach-port registration. Production WebGL framing and the browser ruler remain unverified.

## Open questions

- The 1965 Wandering Albatross measurement and 1949 Angel Falls survey still rely on the published record summaries for their historical figures. More direct records would improve these citations. Hyperion's height is a dated record: it varies as the living tree grows.
- The Amazon caption is indexed by web search, while the Strait of Gibraltar caption returned an HTTP error. Both MODIS links refused direct requests from the local probe. Published Gibraltar studies report about 14–15 km depending on the cross-section. Precise endpoints for both catalog benchmarks remain to be established. [Gibraltar flow survey](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2010JC006302)
- Some representative biological or astronomical lengths are rounded, method-dependent or model-dependent. The JADES ruler uses the discovery redshift alongside a link to the later ALMA measurement. IC 1101's 520 kpc main-body diameter is based on a specific boundary in a preprint. The Hercules–Corona Borealis marker records a disputed clustering estimate.
- The Mycoplasma image now uses the measured species and shows the transverse span. Its older 3D illustration still has a shorter body than the cells in the measurement paper. The Mariana cutaway's western terrain should be swapped for compatible eastern survey data if a matched mesh is available. [Mycoplasma model note](../../content/visualizations/models/sources/mycoplasma-cell-schematic.md)
