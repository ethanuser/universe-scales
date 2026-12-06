# Energy rigor audit

Audited 56 Energy observations and 14 units. Updated 41 of the 51 values in the prior canonical source, including ATP Hydrolysis. Every observation now has a primary source, a source locator, and a definition that specifies what the joule value counts. The [curated inputs](../../dataset/raw/curated/energy.json) contain source-side figures, derivations, and supporting links. The [Energy plaques](../../content/descriptions/energy/) contain the reader-facing prose.

All 50 previously selected canonical IDs and names carried forward. The chart also gains ATP Hydrolysis and five distinct examples recovered from the older fallback YAML. Those are One Kilogram Lifted One Meter, One Step Up a Stair, One Ton of TNT, Earthquake (Magnitude 7), and One Kilogram of Uranium Fissioned. The canonical `Gasoline (1 liter)` entry covers the fallback's `Liter of Gasoline`. The scoped rebuild synchronizes both YAML paths.

## Value ledger

All item values below are in joules. The old canonical column is the pre-audit raw value. The old fallback column records the separate pre-audit `data/energy.yaml` value when present. A dash indicates no old entry in that file. Equal pairs record a value that the audit substantiated.

| Item | Old canonical J | Old fallback J | Audited J | Source figure and basis |
| --- | ---: | ---: | ---: | --- |
| Photon (Radio) | 1e-24 | 1e-24 | 6.62607015e-29 | h = 6.62607015e−34 J s. Chosen frequency 100 kHz. [Source](https://www.bipm.org/en/measurement-units/si-defining-constants) |
| ATP Hydrolysis | 5e-20 | 5e-20 | 7.5e-20 | Approximate transformed reaction Gibbs energy −45 kJ/mol at millimolar reference concentrations. [Source](https://equilibrator.weizmann.ac.il/static/classic_rxns/classic_reactions/atp.html) |
| Photon (Visible) | 3e-19 | 3e-19 | 3.61e-19 | h = 6.62607015e−34 J s. c = 299,792,458 m/s. Chosen vacuum wavelength 550 nm. [Source](https://www.bipm.org/en/measurement-units/si-defining-constants) |
| Chemical Bond | 1e-18 | 1e-18 | 7.294e-19 | 439.27 ± 0.14 kJ/mol. [Source](https://atct.anl.gov/~ruscic/reprints/Ruscic%202005.pdf) |
| Hydrogen Ionization | 2.18e-18 | 2.18e-18 | 2.18e-18 | 13.598434599702 eV (ground state). [Source](https://physics.nist.gov/cgi-bin/Elements/elInfo.pl?context=noframes&element=1) |
| Glucose Oxidation | 2.9e-18 | 2.9e-18 | 4.658e-18 | Ponomarev and Migarskaya row, reanalyzed by Cox and Pilcher: −670.40 ± 0.31 kcal/mol. [Source](https://webbook.nist.gov/cgi/cbook.cgi?Mask=20EF&Source=1951DOU%2FBAL1360-1361&Units=CAL) |
| X-ray Photon | 1e-15 | 1e-15 | 1.602176634e-15 | 1 eV = 1.602176634e−19 J. Chosen photon energy 10 keV. [Source](https://www.bipm.org/en/measurement-units/si-defining-constants) |
| Apple Drop | 1 | 1 | 1 | g = 9.80665 m/s². Chosen apple mass 0.10 kg and vertical drop 1.0 m. [Source](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2) |
| Heartbeat | 1 | 1 | 1.3 | 1.3 ± 0.3 J mean resting left-ventricular stroke work in 16 healthy participants. [Source](https://doi.org/10.1111/cpf.12718) |
| One Kilogram Lifted One Meter | — | 9.8 | 9.8 | g = 9.80665 m/s². Chosen mass 1 kg, rise 1 m. [Source](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2) |
| Lift Bag of Rice | 100 | 100 | 100 | g = 9.80665 m/s². Chosen mass 10 kg, rise 1.0 m. [Source](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2) |
| One Step Up a Stair | — | 50 | 124 | g = 9.80665 m/s². Chosen mass 70 kg and stair rise 18 cm. [Source](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2) |
| Fastball Pitch | 150 | 150 | 131 | 5 to 5.25 oz. Use the midpoint 5.125 oz. Chosen release speed 95 mph. [Source](https://content.mlb.com/documents/2/2/4/305750224/2019_Official_Baseball_Rules_FINAL_.pdf) |
| Football Kick | 400 | 400 | 222 | 32.1 m/s. Representative 0.430 kg soccer ball, center of the IFAB legal mass range. [Source](https://pubmed.ncbi.nlm.nih.gov/16608767/) |
| One ChatGPT-Style Response | 30 | — | 864 | 0.24 Wh in the study’s May 2025 sample. [Source](https://arxiv.org/abs/2508.15734) |
| Rifle Cartridge | 3,000 | — | 3,000 | 2,286 foot-pounds of energy. [Source](https://primedfor22.winchester.com/wp-content/uploads/2021/01/Winchester_2021_New-Products.pdf.pdf) |
| Warm Room Air (1 m3, plus 10 C) | 7,000 | 7,000 | 12,100 | cp ≈ 1005 J/(kg K). 1 m³ dry air initially at 20 °C and 101.325 kPa has mass ≈ 1.204 kg. [Source](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929976) |
| AA Battery | 15,000 | 11,000 | 18,000 | About 20 hours at 250 mW to a 1.0 V cutoff at 21 °C, read from the lithium trace. [Source](https://energizer.com/apac/phillippines/wp-content/uploads/sites/11/2024/09/lithiuml91l92_appman.pdf) |
| Elevator Ride (10 floors) | 21,000 | 21,000 | 21,000 | g = 9.80665 m/s². Chosen passenger 70 kg and rise 30 m. [Source](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2) |
| Smartphone Battery | 43,000 | 43,000 | 58,500 | 4.2 Ah nominal capacity at 3.87 V nominal. [Source](https://www.fairphone.com/resources/pdf/Fairphone-5_-Information-on-how-to-repair-and-recycle.pdf) |
| Boil a Mug of Water | 80,000 | — | 80,000 | Liquid enthalpy rise about 335 kJ/kg from 20 to 100 °C. Chosen initial water volume 250 mL. [Source](https://www.nist.gov/srd/nistir-5078) |
| Laptop Charge | 200,000 | 200,000 | 205,200 | 57 Wh. [Source](https://support.lenovo.com/au/en/solutions/pd024285-thinkpad-battery-70-6-cell-and-thinkpad-battery-70-9-cell-overview) |
| Boiling Kettle (1 liter) | 300,000 | 300,000 | 334,000 | At 20 °C: density about 998.2 kg/m³ and enthalpy about 84.0 kJ/kg. Saturated liquid at 100 °C: about 419.2 kJ/kg. [Source](https://www.nist.gov/srd/nistir-5078) |
| Light Bulb (1 hour) | 360,000 | 360,000 | 360,000 | 1 W = 1 J/s and 1 h = 3600 s. Chosen lamp input power 100 W. [Source](https://www.bipm.org/en/publications/si-brochure) |
| Car at 60 mph | 550,000 | 550,000 | 540,000 | 1 mph = 0.44704 m/s. Chosen mass 1500 kg, speed 60 mph. [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |
| Workday Computing | 1,000,000 | 1,000,000 | 778,000 | Desktop 12.3 W in short idle. Monitor 14.71 W in on mode. Assumed constant for 8 h. [Source](https://www.energystar.gov/productfinder/product/certified-computers/details/4020851/export/pdf) |
| Bread Baking (1 loaf) | 800,000 | 800,000 | 800,000 | 1.58 MJ per kg of dough. Chosen dough mass 0.50 kg per loaf. [Source](https://www.sciencedirect.com/science/article/abs/pii/S0260877409004397) |
| Car Battery | 1,800,000 | 1,800,000 | 1,728,000 | 12 V nominal, 40 Ah. [Source](https://www.yuasa.com/en-fr/ybx1063) |
| Bus Stop Recovery | 2,000,000 | 2,000,000 | 1,930,000 | Chosen total bus mass 20,000 kg and starting speed 50 km/h. [Source](https://afdc.energy.gov/fueleconomy/animations/hybrids/hybrid/hybridbraking.html) |
| One H100 GPU-Hour | 2,500,000 | — | 2,520,000 | Up to 700 W, configurable. Chosen duration 1 h. [Source](https://www.nvidia.com/en-eu/data-center/h100/) |
| TNT (1 kg) | 4,200,000 | 4,200,000 | 4,184,000 | 1 metric ton of TNT equivalent = 4.184 GJ. [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |
| Human Daily | 8,400,000 | 8,400,000 | 8,368,000 | 2,000 dietary kcal/day, a labeling reference. [Source](https://www.fda.gov/food/nutrition-facts-label/calories-nutrition-facts-label) |
| Marathon Effort | 10000000.0 | 10000000.0 | 10000000.0 | About 1 kcal/(kg km). Chosen runner mass 60 kg. World Athletics marathon distance 42.195 km. [Source](https://journals.physiology.org/doi/10.1152/jappl.1963.18.2.367) |
| Data Center Rack-Hour | 10000000.0 | — | 24480000.0 | 6.8 kW per rack (2024 figure restated by the survey authors). Chosen duration 1 h. [Source](https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0) |
| Gasoline (1 liter) | 34000000.0 | 34000000.0 | 32000000.0 | 112,114 to 116,090 Btu per U.S. gallon, about 31.2 to 32.4 MJ/L. [Source](https://afdc.energy.gov/fuels/properties) |
| Household (Daily) | 36000000.0 | 36000000.0 | 106400000.0 | 10,791 kWh per U.S. residential electric-utility customer during 2022. [Source](https://www.eia.gov/tools/faqs/faq.php?id=97&t=3) |
| EV Battery Pack | 270000000.0 | 270000000.0 | 270000000.0 | 75 kWh advertised pack capacity. [Source](https://www.nio.com/news/nio-launches-standard-range-hybrid-cell-battery) |
| Lightning Bolt | 1000000000.0 | 1000000000.0 | 950000000.0 | About 9.5 × 10^8 J. [Source](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/96JD01917) |
| Refrigerator (Annual) | 1500000000.0 | 1500000000.0 | 1321200000.0 | 367 kWh/year certified annual energy use. [Source](https://www.energystar.gov/productfinder/product/certified-residential-refrigerators/details/3543891/export/pdf/download) |
| Planck Energy | 1956081636.0 | — | 1956081328.678887 | Planck mass 2.176434(24) × 10^−8 kg. [Source](https://physics.nist.gov/cuu/pdf/all.pdf) |
| One Ton of TNT | — | 4200000000.0 | 4184000000.0 | 1 ton of TNT equivalent = 4.184 × 10^9 J. [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |
| Jet Flight (per passenger) | 1000000000.0 | 1000000000.0 | 5200000000.0 | 96 g CO₂ per revenue passenger-km, 3.16 kg CO₂/kg fuel. Jet fuel net heating value 43 MJ/kg. Chosen distance 4,000 km. [Source](https://theicct.org/wp-content/uploads/2021/06/CO2-commercial-aviation-oct2020.pdf) |
| Human Lifetime Food | 25000000000.0 | — | 244512960000.0 | 2,000 kcal per day. Assumed 80 years of 365.25 days each. [Source](https://www.fda.gov/food/nutrition-facts-label/calories-nutrition-facts-label) |
| Nuclear Bomb (1 kt) | 4200000000000.0 | 4200000000000.0 | 4184000000000.0 | 1 metric ton of TNT equivalent = 4.184 GJ. [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |
| Hiroshima Bomb | 63000000000000.0 | — | 66944000000000.0 | 16 kilotons of TNT equivalent. The bomb-parameters chapter gives ±2 kt. [Source](https://www.rerf.or.jp/en/library/archives-en/scientific_pub/rrtoc/rr2006-en/rr0607-en/) |
| One Kilogram of Uranium Fissioned | — | 80000000000000.0 | 80000000000000.0 | About 200 MeV recoverable per fission of uranium-235. [Source](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf) |
| Earthquake (Magnitude 7) | — | 2000000000000000.0 | 2000000000000000.0 | USGS notes radiated energy is frequency dependent and offers an approximate magnitude-to-energy conversion. [Source](https://www.usgs.gov/programs/earthquake-hazards/earthquake-magnitude-energy-release-and-shaking-intensity) |
| Tsar Bomba | 2.1e+17 | 2.1e+17 | 2.092e+17 | 50 megatons TNT equivalent. [Source](https://www.ctbto.org/news-and-events/news/international-day-against-nuclear-tests-2012) |
| Global Datacenter Electricity (1 year) | 1e+18 | — | 1.494e+18 | Estimated 415 TWh. [Source](https://www.iea.org/reports/energy-and-ai/executive-summary) |
| World Electricity Use (1 year) | 1e+20 | 1e+20 | 8.8e+19 | 88 EJ of global electricity consumption in 2023. [Source](https://www.iea.org/files/5e20ffbb-fdb0-4bc4-98ea-41add3575f2f/TrackingSDG7TheEnergyProgressReport%2C2026.pdf) |
| Transportation Energy Use (1 year) | 1.5e+20 | — | 1.22e+20 | About 122 EJ in 2023, including international bunkers. [Source](https://www.iea.org/files/f304f2ba-e9a2-4e6d-b529-fb67cd13f646/EnergyEfficiency2024.pdf) |
| Chicxulub Impact | 4e+23 | 4e+23 | 4.9e+23 | Diameter 17 km, density 2,630 kg/m³, impact speed 12 km/s. [Source](https://www.nature.com/articles/s41467-020-15269-x) |
| Solar Flare | 1e+25 | 1e+25 | 6.26e+25 | 626 × 10^30 erg. [Source](https://ntrs.nasa.gov/citations/20150007700) |
| Sun (1 second) | 3.8e+26 | 3.8e+26 | 3.828e+26 | 3.828 × 10^26 W nominal luminosity. [Source](https://www.iau.org/static/resolutions/IAU2015_English.pdf) |
| Supernova | 1e+44 | 1e+44 | 2e+46 | (2.0 ± 0.50) × 10^53 erg. [Source](https://www.sciencedirect.com/science/article/pii/0370269387907271) |
| Gamma Ray Burst | 1e+47 | 1e+47 | 1.2e+48 | Approximately 1.2 × 10^55 erg isotropic-equivalent prompt energy. [Source](https://arxiv.org/abs/2302.13383) |

## Units

Each factor converts from joules to the named unit. SI prefixes retain their exact factors. The calorie uses the thermochemical definition, the TNT unit uses the metric-ton energy equivalent, and the Planck-energy item and unit share the same CODATA reference mass.

| Unit | Old factor | Audited factor | Standard |
| --- | ---: | ---: | --- |
| kilowatt-hours | `2.77778e-07` | `2.7777777777777776e-07` | [Source](https://www.bipm.org/en/publications/si-brochure) |
| calories | `0.239006` | `0.2390057361376673` | [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |
| electronvolts | `6.242e+18` | `6.241509074460763e+18` | [Source](https://www.bipm.org/en/measurement-units/si-defining-constants) |
| Planck energies | `5.112262516908872e-10` | `5.112261874486515e-10` | [Source](https://physics.nist.gov/cuu/pdf/all.pdf) |
| watt-hours | `0.0002777777777778` | `0.0002777777777777778` | [Source](https://www.bipm.org/en/publications/si-brochure) |
| megawatt-hours | `2.7777777777778e-10` | `2.7777777777777777e-10` | [Source](https://www.bipm.org/en/publications/si-brochure) |
| tons of TNT | `2.3900573613767e-10` | `2.390057361376673e-10` | [Source](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) |

## Artwork and rebuild

The [image credits](../../images/credits/energy.json) cover all 56 item images and seven existing unit images. Six use attributed archival photography or scientific imagery. The remaining images are conceptual diagrams with source-specific captions. The archive and license notices credit Lucide and Feather artwork used in the diagrams. The old uncredited fallback-only gasoline image was retired when the canonical image replaced it. The asset work uses 2D JPEGs and thumbnails.

From the worktree root, with Pillow and ImageMagick available:

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension energy
node scripts/build_status.cjs
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_energy_images.py --cache-dir /private/tmp/universe-scales-energy-assets
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_energy_images.py --cache-dir /private/tmp/universe-scales-energy-assets --check
```

The image builder validates downloaded bytes against SHA-256 hashes. A populated cache supports offline rebuilds. The image credit manifest records every archival download URL and use terms.

## Checks

- Scoped Energy rebuild, status generation, `node scripts/build_status.cjs --check`, and `scripts/bump_versions.py --check` passed.
- Node suite passed all 283 tests. Python suite ran 178 tests with one existing skip and no failures.
- `scripts/dataset/verify_dataset.py --skip-determinism` passed. The scoped audit checked all 56 Energy records, retained display IDs, both SQLite integrity checks, exact unit factors, and unrelated JSON rows.
- `scripts/dataset/audit_content.py --dimension energy` checked 56 plaques with zero issues. The deterministic image check and contact sheet review passed.
- The local static server returned both Energy YAML routes and all 126 credited full-size and thumbnail JPEG routes. Browser rendering remained unverified because Chromium hit a macOS sandbox Mach-port denial and the in-app browser host was unavailable.

## Open questions

- The `One ChatGPT-Style Response` label preserves its existing deep link. The new benchmark is explicitly a 2025 Gemini Apps measurement. A future rename to `One AI Text Response` could use a deep-link alias.
- `Bus Stop Recovery` represents the kinetic energy available to recover. The estimate could be paired with measured recovery for a named route, vehicle, and stop if those data become available.
- The radio photon is the lowest Energy entry, and several scales still have large gaps. Filling those gaps would require choosing additional examples outside this audit.
