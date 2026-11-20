# Temperature draft

All 30 requested items now have a museum-plaque description, at least one linked concept, and a web source with a locator. Temperature has 52 display items and 32 Drafts. The rebuild preserved the 50 existing display IDs and the complete frontend records of the 20 items outside the drafting list. The raw observations and generated records in other dimensions passed the scope comparison.

The edited records identify what the thermometer or calculation represents. Pluto refers to exposed nitrogen ice during the 2015 flyby, Titan to the Huygens landing site, and Neptune to the upper cloud region at 100 mbar. The neutrino background is a prediction for a relic momentum distribution. The dilution refrigerator point is the ceiling of a named instrument’s base-temperature specification. Refrigerator and freezer values are recommended setpoints. The pizza entry represents a conventional home oven.

## Changed values

Values are in kelvin. The sources below support the revised values directly or through the calculation shown.

| Item | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Bose-Einstein condensate | 1.0 × 10⁻¹⁰ | 4.5 × 10⁻¹⁰ | A partially condensed sodium cloud had a kinetic temperature of 450 ± 80 pK. [Leanhardt et al., abstract](https://pubmed.ncbi.nlm.nih.gov/12970559/) |
| Optical lattice clock atoms | 1.0 × 10⁻⁷ | 3.0 × 10⁻⁷ | In the first excited axial state, the strontium-87 sample’s radial temperature was 40% below the 500 nK ground-state trace. [Kim et al., Figure 1(d)](https://arxiv.org/html/2210.16374) |
| Laser-cooled atom cloud | 1.0 × 10⁻⁶ | 1.1 × 10⁻⁶ | Cesium cooled in three-dimensional gray optical molasses reached 1.1 µK. [Boiron et al., abstract](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.53.R3734) |
| Adiabatic demagnetization stage | 0.001 | 0.00088 | The thermometer attached to the cooling stage’s copper block stabilized at 880 µK. [Raba et al., Figure 2](https://arxiv.org/html/2404.19352) |
| Liquid hydrogen boiling point | 20.28 | 20.271 | Saturation temperature for parahydrogen, the form favored at this temperature, at 101.325 kPa. [Leachman et al., Table 13](https://srd.nist.gov/jpcrdreprint/1.3160306.pdf) |
| Pluto surface | 44 | 36.93 | Nitrogen-frost temperature inferred from New Horizons pressure data under vapor-pressure equilibrium, with a reported uncertainty of ±0.10 K. [Lewis et al., abstract](https://arxiv.org/abs/1912.02333) |
| Titan surface | 94 | 93.65 | Huygens measured 93.65 ± 0.25 K at its landing site. [ESA, Huygens Atmospheric Structure Instrument](https://www.esa.int/articles/about-us/directorates/science/titan-s-turbulence-surprises-scientists) |
| Hot coffee | 333.15 | 336.15 | Mean preferred drinking temperature of 63 °C in an 87-person pilot study. [Winkler et al., abstract](https://www.mdpi.com/2304-8158/7/6/83) |
| Water boiling point | 373.15 | 373.124 | Approximate boiling point of pure water at one atmosphere on ITS-90. [IAPWS, Water and Steam FAQ](https://iapws.org/faqs/faq1) |

The other 21 requested values were retained with sources and conditions recorded in `dataset/raw/curated/temperature.json`. Examples include Voyager’s 55 K at 100 mbar, the approximate 0 °C ice-point reference, Health Canada’s −18 °C and 4 °C storage settings, and the measured 180 °C oil temperature at the start of a frying trial. [Voyager Science Summary](https://pds-rings.seti.org/voyager/neptune/index.html), [NIST ice-point guidance](https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/mercury-thermometer-alternatives/mercury-thermometer-7), [Health Canada](https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-food-storage.html), [Frying study](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2022.889901/full)

## Added scale anchors

| Item | Value | Placement and basis |
| --- | ---: | --- |
| Boomerang Nebula outflow | ≈1 K | Fills the gap below the predicted 1.95 K neutrino background with a cold natural gas outflow. Carbon monoxide absorption against the microwave background probes the cold outer wind. [NASA JPL](https://www.jpl.nasa.gov/news/boomerang-nebula-boasts-the-coolest-spot-in-the-universe/), [Sahai et al.](https://arxiv.org/abs/1308.4360) |
| Electroweak crossover | 1.85 × 10¹⁵ K | Adds an early-universe milestone above the LHC plasma and below the Planck reference. The Standard Model calculation gives a characteristic energy of 159.5 ± 1.5 GeV, converted with the Boltzmann constant. [D’Onofrio and Rummukainen](https://arxiv.org/abs/1508.07161), [NIST kelvin definition](https://www.nist.gov/pml/owm/si-units-temperature) |

The Temperature selection target increased from 50 to 52 in `dataset/raw/config/flagship_dimensions.json`. No models or images were created or changed.

## Rebuild and checks

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension temperature
node scripts/build_status.cjs
```

- Node suite passed all 283 tests.
- Python suite ran 178 tests with one existing skip and no failures. It emitted existing `ResourceWarning` messages from the neuron model builder.
- Dataset verifier passed with `--skip-determinism`. The full rebuild was skipped as directed.
- Scoped comparison passed across SQLite, JSON, YAML and completeness counts. It checked unchanged unrelated rows, all original display IDs, the 32 Drafts, the nine numeric revisions, and the Celsius and selected derived conversions. Both SQLite copies matched and passed integrity and foreign-key checks.
- `node scripts/build_status.cjs --check`, `scripts/bump_versions.py --check`, and `git diff --check` passed.
- The Temperature content audit flagged only the 20 untouched display entries. All 20 have short descriptions and one also has generic language. The 32 edited or added entries had no audit flags.

## Open editorial questions

- Should Pluto eventually get a separate whole-surface thermal estimate? The present value is specific to nitrogen frost.
- Should the dilution refrigerator ceiling become a measured base temperature for a named cooldown when a public temperature trace is available?
- The Boomerang outflow and electroweak crossover have no dedicated images. An observing-team image and an explanatory diagram are possible future choices.
