# Density draft

All 30 requested items now have a full density-specific plaque and a web source. The 30 existing display IDs and ten other displayed items carry forward. Five sourced additions bring Density from 40 to 45 displayed items. The completeness meter now counts 35 Drafts and ten Stubs, putting Density at In progress.

The [curated observations](../../dataset/raw/curated/density.json) carry the source figure, locator, conditions, and any conversion or calculation. The [35 plaques](../../content/descriptions/density) put the conditions needed to understand the comparison in the prose and leave calculation details in the data.

## Value changes

All catalog values below are in kg/m³. A reference value identifies the condition or specimen that the plaque describes.

| Item | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Intergalactic medium | 1e-27 | 3.5e-28 | Present-day cosmic mean contribution from intergalactic ordinary matter. Use the reported 0.84 fraction of baryons and the Planck physical baryon density of 0.0224. [Li et al.](https://arxiv.org/abs/2004.08393), [Planck 2018 VI](https://arxiv.org/abs/1807.06209) |
| Interstellar medium | 1e-21 | 1.3e-21 | Solar-circle midplane average for neutral atomic gas. Convert 0.57 hydrogen atoms/cm³ using an approximate 1.4 mass factor for associated helium. [Wolfire et al., §3.1](https://arxiv.org/abs/astro-ph/0207098) |
| Laboratory ultra-high vacuum | 1e-17 | 1.15e-13 | Ideal-gas benchmark for nitrogen at 20 °C and 10⁻¹⁰ mbar, the high end of the reported LHC beam-pipe pressure range. [CERN](https://home.web.cern.ch/science/engineering/vacuum-empty-interstellar-space/) |
| Thermosphere at ISS altitude | 1e-12 | 2.8e-12 | Reference atmospheric model at 400 km geometric altitude. [U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539), [tabulated values](https://www.pdas.com/bigtables.html) |
| Silica aerogel | 1 | 3 | JPL's 2002 ultralight formulation at 3 mg/cm³. [NASA JPL](https://www.jpl.nasa.gov/news/guinness-records-names-jpls-aerogel-worlds-lightest-solid/) |
| Styrofoam | 30 | 27 | DuPont brand extruded polystyrene board. The declared functional unit is 0.744 kg for 1 m² at 0.0276 m thickness. [DuPont environmental product declaration, Table 4](https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/dupont-epd-styrofoam-products.pdf) |
| Cork | 240 | 152 | Mean of a specified group of class 1 natural cork specimens, prepared for radial compression. The measured group mean is 0.152 g/cm³. [Anjos et al., Table A.1](https://bibliotecadigital.infor.cl/bitstream/handle/20.500.12220/17473/25182.pdf?sequence=1) |
| Pine wood | 500 | 450 | Ponderosa pine at 12% moisture. Restore the water mass to the dry-mass specific gravity at 12%-moisture volume. [USDA Forest Products Laboratory, Table 4-3](https://research.fs.usda.gov/download/treesearch/7149.pdf) |
| Oak wood | 750 | 760 | White oak at 12% moisture. Apply the same calculation as for pine. [USDA Forest Products Laboratory, Table 4-3](https://research.fs.usda.gov/download/treesearch/7149.pdf) |
| Olive oil | 910 | 911 | Use the midpoint of the Codex relative-density interval, 0.913, and the density of water at 20 °C. [FAO/WHO Codex Alimentarius, §3.1.2.1](https://www.fao.org/4/Y2774E/y2774e04.htm) |
| Human body | 985 | 1025 | Mean of 1.0246 g/cm³ in one study's adult female cohort, using hydrostatic weighing in the residual-lung-volume trial with a correction for lung air. [Timson and Coffman](https://pubmed.ncbi.nlm.nih.gov/6493022/) |
| Granite | 2700 | 2640 | Bulk density of the Westerly granite specimens in the Bureau of Mines rock suite. [Report of Investigations 7865, Table 9](https://stacks.cdc.gov/view/cdc/201972/cdc_201972_DS1.pdf#page=32) |
| Silver | 10490 | 10500 | Elemental reference density of 10.50 g/cm³. [NIST reference composition table](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html) |

## Values verified at existing precision

- Hydrogen gas and Helium gas use ideal-gas estimates at 0 °C and 101.325 kPa. Air at sea level uses dry air at 15 °C and 101.325 kPa. [NIST hydrogen](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Mask=4), [NIST helium](https://webbook.nist.gov/cgi/cbook.cgi?ID=7440-59-7), [U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539)
- Balsa wood uses the USDA's approximate oven-dry value of 160. [USDA Forest Products Laboratory, Chapter 4](https://research.fs.usda.gov/download/treesearch/37428.pdf)
- Saturn average density uses the one-bar reference surface. Sun average density uses the whole-Sun mean. Earth average density retains 5514 from NASA's Moon table, while the separate Earth sheet lists 5513. [NASA Saturn](https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html), [NASA Sun](https://radiojove.gsfc.nasa.gov/education/educationalcd/Posters%26Fliers/FactSheets/SunFactSheet.pdf), [NASA Moon](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html), [NASA Earth](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html)
- Ice uses 916.721 kg/m³ for ice Ih at the normal-pressure melting point. Liquid water uses 999.975 near 4 °C at one atmosphere. Sea water uses 1024.641 from TEOS-10 at 35 g/kg Absolute Salinity, 20 °C and zero sea pressure. The seawater calculation was run with GSW 3.6.23. [IAPWS ice](https://iapws.org/technical-guidance/release/Ice-2009), [IAPWS water](https://iapws.org/technical-guidance/release/fundam), [TEOS-10 gsw_rho_t_exact](https://teos-10.org/pubs/gsw/html/gsw_rho_t_exact.html)
- Milk uses a representative value within the FAO range of 1028–1033 at 15 °C. Honey uses the FAO table's specific gravity of 1.4237 for honey with 17% water at 20 °C. [FAO milk testing](https://www.fao.org/4/y3548e/y3548e06.htm), [FAO honey, Table 2.4](https://www.fao.org/4/W0076e/w0076e04.htm)
- Concrete and Steel use the FHWA bridge design example's 150 and 490 lb/ft³. Aluminium, Iron and Copper use NIST's elemental reference values of 2.699, 7.874 and 8.960 g/cm³ at catalog precision. [FHWA design example](https://www.fhwa.dot.gov/bridge/lrfd/us_opis_input_sample.cfm), [NIST reference composition table](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html)

## Additions

| Item | kg/m³ | Gap and source |
| --- | ---: | --- |
| Solar wind near Earth | 1e-20 | Between diffuse interstellar gas and lab vacuum. Combine the 5.3 protons/cm³ median and 0.037 alpha particles per proton median from the reported near-Earth sample. [Dmitriev et al., Figure 5](https://arxiv.org/abs/1301.2929) |
| Air at 85 km altitude | 8.22e-6 | Adds a point between sea level and ISS altitude, near the mesosphere's upper edge. [U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539), [tabulated values](https://www.pdas.com/bigtables.html) |
| Mars surface atmosphere | 0.016 | Between the mesosphere and hydrogen gas at one atmosphere. NASA gives about 0.016 ± 0.006 kg/m³ for the Martian surface. [NASA Mars](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html?level=1) |
| Liquid hydrogen | 70.8 | Between Styrofoam and cork. NASA gives 4.42 lb/ft³ at the normal boiling point. [NASA propellant report](https://ntrs.nasa.gov/api/citations/20000033847/downloads/20000033847.pdf) |
| Moon average density | 3344 | Between aluminium and Earth. [NASA Moon](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html) |

## Models and rebuild

This was a data and prose edit. No models or image assets were added. Rebuild from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension density
node scripts/build_status.cjs
```

## Open questions

- The human-body reference is a study cohort with lung air accounted for, which puts its rounded value alongside seawater. A future buoyancy-focused entry could use a study that reports whole-body density at a defined inhaled lung volume.
- The LHC-based example is a room-temperature nitrogen reference at a documented pressure. A measured density specific to a vacuum system would require pressure, gas composition and gas temperature for the same location.
- Ten existing Density entries remain Stub. They include the stellar-core and compact-object entries as well as Planck density.

## Verification

- Node tests passed, 283 of 283.
- Python tests ran 178 cases, with 177 passing and one skipped. The existing neuron builder emitted unclosed SQLite connection warnings during tests.
- Dataset verification passed with `--skip-determinism`. The scoped comparison confirmed all 40 existing display IDs, the 13 documented changes, the five additions and identical copies of the frontend YAML and SQLite exports. Non-Density observations, content, sources and qualifiers were identical to the baseline in SQLite, and non-Density observation, content and writer-packet JSONL records were byte-identical.
- The Density content audit flagged only the ten pre-existing short descriptions outside this job. All 35 new plaques were present verbatim in the frontend export with their intended external source and source locator.
- Completeness, version references and `git diff --check` passed.
- Direct HTTP checks returned 200 for 46 of 52 distinct exported source and glossary URLs. The other six returned an access challenge, a refused connection or a timeout in the scripted client. The cited content for those six was readable through web retrieval or the official report download.
