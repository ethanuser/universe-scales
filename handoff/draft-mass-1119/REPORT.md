# Draft Mass, 2026-11-18

## Scope

- Wrote 30 mass-specific plaques and replaced the corresponding Wikipedia source URLs with research papers, datasets, specifications and institutional references. The raw records carry the source figure, locator and any conversion or derivation.
- Added four drafts to fill gaps between the bacterium and ovum, the Planck benchmark and rice grain, the pyramid and Halley, and Lake Superior and Ceres. Raised the Mass selection target from 50 to 54 to keep the previous display entries alongside the additions.
- Calibrated named examples to a milled Nipponbare grain, a front-wheel-drive 2024 Camry LE, and a passenger 747-400 with Pratt & Whitney engines. The adult human is an ICRP benchmark. The cat and giraffe use an adult female cohort and an adult male benchmark, respectively. The blue whale uses an upper-end adult mass.
- This pass covers structured data and prose. No image or 3D assets were added.

## Mass values changed

All old and new values below are in kilograms.

| Entry | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Influenza virion | 1e-18 | 2.89e-19 | 174 million Da, measured mean for intact particles in electron microscopy specimens from three strains. [Journal of General Virology](https://www.microbiologyresearch.org/content/journal/jgv/10.1099/0022-1317-65-4-799) |
| Escherichia coli cell | 1e-15 | 7.27e-16 | Median wet mass of 727 fg for fixed early-stationary-phase cells. [Feijó Delgado et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0067590) |
| Human ovum | 5e-10 | 7e-10 | Spherical cell body with a measured mean cytoplasmic diameter of 110.84 µm and assumed water-like density. [Fertility and Sterility study](https://www.fertstert.org/article/S001502820001164X/pdf) |
| Planck mass | 2.176434342051127e-8 | 2.176434e-8 | Rounded to the published recommendation. The uncertainty is 2.4e-13 kg. [2022 CODATA, table XXXIII](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) |
| Grain of rice | 2e-5 | 2.27e-5 | 22.70 g per 1,000 milled Nipponbare grains. [Food Science and Technology Research, table 1](https://www.jstage.jst.go.jp/article/fstr/20/1/20_161/_html/-char/en) |
| Boeing 747 | 400000 | 396893 | The 875,000 lb maximum design takeoff rating from the passenger 747-400 Pratt & Whitney table. [Boeing, section 2.1.2](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-400_Rev_F.pdf) |
| Great Pyramid of Giza | 5.75e9 | 5.2e9 | Reconstructed volume of about 2.6 million m³ and a gravity-derived effective bulk density of 2,000 kg/m³. [Smallwood, section 3](https://hgss.copernicus.org/articles/9/1/2018/) |
| Halley's Comet | 2.2e14 | 3.2e14 | Estimated nucleus mass from the orbital recoil of escaping gas. The reported model uncertainty is ±1.2e14 kg. [Sosa and Fernández, table 5](https://academic.oup.com/mnras/article/393/1/192/1083616) |
| Pluto | 1.309e22 | 1.303e22 | Pluto's own mass from the bulk-parameters table. [NASA Pluto Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/plutofact.html) |
| Venus | 4.8675e24 | 4.8673e24 | Bulk-parameters table. [NASA Venus Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html) |
| TRAPPIST-1 | 1.77021e29 | 1.79e29 | 0.0898 ± 0.0023 solar masses, rounded after conversion using the catalog solar mass. [Agol et al., p. 16](https://arxiv.org/abs/2010.01074) |

The other 19 requested values agree with the cited figures at their intended precision or are representative values with an explicit basis. For example, 18.0153 Da gives the existing water molecular mass, 2.4 million Da rounds to the existing ribosome mass, and Toyota's 3,310 lb rounds to the existing 1,500 kg. [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=3820&Units=SI), [eLife ribosome study](https://elifesciences.org/articles/04491), [Toyota specifications](https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/camry_ebrochure.pdf)

## New entries

| Entry | Mass (kg) | Source and basis |
| --- | ---: | --- |
| Human red blood cell dry mass | 3.48e-14 | 34.8 pg of dry material per cell from a healthy adult donor sample. [Charge-detection mass spectrometry study](https://pubmed.ncbi.nlm.nih.gov/17784735/) |
| Fruit fly | 1.03e-6 | Mean live mass of adult female fruit flies in the study. [Drosophila body-mass study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2931542/) |
| Comet 67P | 9.982e12 | Nucleus mass from Rosetta radio tracking before perihelion. [Pätzold et al.](https://pubmed.ncbi.nlm.nih.gov/26842054/) |
| Earth's atmosphere | 5.148e18 | Global mean including water vapor, inferred from surface pressure. [Trenberth and Smith](https://journals.ametsoc.org/doi/abs/10.1175/JCLI-3299.1) |

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension mass
node scripts/build_status.cjs
```

## Checks

- Node suite passed all 283 tests. Python suite ran 178 tests with one skip and passed.
- `build_status.cjs --check`, `bump_versions.py --check`, the Mass dry run and `verify_dataset.py --skip-determinism` passed. SQLite integrity and foreign-key checks passed, and the SQLite export matches the canonical database.
- The actual frontend status function reports Draft for all 34 scoped entries. The 20 short descriptions flagged by the Mass content audit belong to the existing out-of-scope stubs. The edited and new plaques are 55–66 words each.
- The scope check confirmed all 50 prior display IDs, the same 24 untargeted raw Mass records, and matching non-Mass records in the JSON exports and SQLite observation tables. The two Mass YAML copies are byte-identical.

## Open questions

- The ovum is a geometric estimate. A direct mass or density measurement specific to mature human oocytes would improve it. The E. coli figure is a wet mass for preserved cells, and the influenza figure is for prepared electron microscopy specimens. Live-cell and hydrated-particle masses would be distinct measurement bases.
- The pyramid and Halley values are model estimates. Different reconstructed volumes, effective densities or outgassing models can yield different masses. The brown dwarf limit is a convention whose physical threshold depends on the object's composition and the fraction of deuterium burned.
