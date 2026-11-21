# Viscosity draft

Promoted all 30 requested observations to Draft, preserving their display IDs and names. Four new benchmarks bring the dimension to 37 items, 34 of them Draft. The [plaques](../../content/descriptions/viscosity) explain what sets the resistance to flow. The [curated observations](../../dataset/raw/curated/viscosity.json) record the specimen or formulation, temperature, shear conditions where the source specifies them, and any conversion or model calculation.

The overlapping air entries now cover 15 °C standard sea-level air and 25 °C room air. The two water entries compare 20 °C and 95 °C, the two motor oil entries compare the same oil at 20 °C and 100 °C, and the blood entries use the same study, instrument, and samples at 300 and 1 s⁻¹. The old unselected 2.5 Pa s maple syrup duplicate is explicitly ineligible for display so the revised value does not cause both observations to appear.

## Catalog value changes

All values are in Pa s. Each reading for a mixture, paste, melt or biological sample describes the conditions in the cited study.

| Item | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Air at room temperature | 1.8e-5 | 1.84e-5 | Sutherland equation at 298.15 K for dry air. [U.S. Standard Atmosphere 1976, Eq. 51](https://ntrs.nasa.gov/api/citations/19770009539/downloads/19770009539.pdf) |
| Acetone | 0.00032 | 0.000303 | Pure liquid at 298.15 K and atmospheric pressure, measured at 0.0003027 Pa s. [NIST ThermoML data record](https://trc.nist.gov/ThermoML/10.1021/je900523k.html) |
| Gasoline | 0.0006 | 0.000377 | A 95-RON sample at 20 °C before ethanol blending. Multiply 0.490 mm²/s by 769 kg/m³. [Awad et al., Table 2](https://umpir.ump.edu.my/id/eprint/42870/1/Influence%20of%20PODE1%20additive%20into%20ethanol-gasoline%20blends%20%28E10%29.pdf) |
| Water | 0.001 | 0.000297 | Liquid at 95 °C and one atmosphere, 297.09 µPa s before rounding. [NIST WebBook, water isobar](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7732185&Type=IsoBar&Digits=5&P=1.01325&TLow=95&THigh=95&TInc=1&TUnit=C&PUnit=bar&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm&RefState=DEF) |
| Milk | 0.002 | 0.00175 | Commercial whole milk at 20 °C, 1.75 cP. [Bakshi and Smith, Fig. 1 and results](https://www.sciencedirect.com/science/article/pii/S0022030284814174) |
| Human blood | 0.0035 | 0.00435 | Mean of 300 clinical samples on the Rheovis 2000A at 300 s⁻¹. [Paired capillary viscometer study, Table 1](https://www.mdpi.com/2075-4418/16/8/1232) |
| Blood | 0.0035 | 0.02852 | Mean of the same samples on the same instrument at 1 s⁻¹. [Paired capillary viscometer study, Table 1](https://www.mdpi.com/2075-4418/16/8/1232) |
| Cream | 0.02 | 0.0295 | Published regression at 30% fat and 20 °C gives 29.478 cP. [Bakshi and Smith, Eq. 1](https://www.sciencedirect.com/science/article/pii/S0022030284814174) |
| Motor oil at room temperature | 0.25 | 0.287 | SAE 15W-40 sample at 20 °C, 287.23 mPa s before rounding. [Anton Paar measurement table](https://wiki.anton-paar.com/ca-en/engine-oil/#sae-15w-40) |
| Motor oil | 0.25 | 0.0113 | The same sample at 100 °C, 11.316 mPa s before rounding. [Anton Paar measurement table](https://wiki.anton-paar.com/ca-en/engine-oil/#sae-15w-40) |
| Glycerol | 1.5 | 1.412 | Pure glycerol at 20 °C, 1,412 cP. [Segur and Oberstar, Table V](https://www.cse.sc.edu/~gatzke/460/EEEE-glycerol.pdf) |
| Maple syrup | 3 | 0.32 | Reported sample at 25 °C and 1 bar, 0.32 ± 0.03 Pa s. [Baker, Dalpé and Poirier](https://www.tandfonline.com/doi/abs/10.5408/1089-9995-52.4.363) |
| Shampoo | 5 | 5.18 | Cellulose-thickened formulation after two weeks, Brookfield LVT at 25 °C and 30 rpm. [US6025311, Example 12, Table 12](https://patentimages.storage.googleapis.com/8d/08/11/7d9d00adad623f/US6025311.pdf) |
| Honey | 10 | 13.8 | White clover honey at 25 °C and 15.5% water by mass, 138 poise. [Munro’s measurements reproduced by FAO, Table 2.2](https://www.fao.org/4/W0076e/w0076e04.htm) |
| Ketchup | 50 | 9.79 | Model ketchup with 0.5% modified starch at 25 °C and 10 s⁻¹. [Shin et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12408873/) |
| Basaltic lava | 100 | 380 | Apparent viscosity from a vane in active Kīlauea lobes at 1,144 °C and 1.6–5 s⁻¹. [Chevrel et al., abstract and §6](https://eprints.lancs.ac.uk/id/eprint/124855/1/Chevrel_et_al._2018b_accepeted_EPSL.pdf) |
| Peanut butter | 250 | 120000 | Smooth peanut butter at 25 °C and 1 bar under the authors’ test. Reported spread is ±90,000 Pa s. [Baker, Dalpé and Poirier](https://www.tandfonline.com/doi/abs/10.5408/1089-9995-52.4.363) |
| Toothpaste | 5000 | 45.1 | Lab formulation with 2.5% abrasive hydrated silica, measured by rotational rheometry after conditioning at 23 °C. [Toothpaste abrasivity study, §2.1 and Table 2](https://www.mdpi.com/2304-6767/11/3/79/pdf?version=1678610217) |
| Andesitic lava | 10000 | 11200 | Crystallizing Tungurahua andesite at 1,162 °C and 0.042 s⁻¹, run 3. Convert the reported base-10 logarithm of 4.05. [Chevrel et al., Table 5](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2014GC005661) |
| Bitumen | 1000000 | 191 | Mean for 16 Australian Class 170 paving binder samples tested at 60 °C. [Paving-grade bitumen study, Table 3](https://www.mdpi.com/2076-3417/16/5/2208) |
| Rhyolitic lava | 100000000 | 74000000 | Single-phase Lipari melt M981023 at 1,000 °C. Convert log viscosity 7.87 for log shear rate −2.383. [Stein and Spera, Table 3a](https://magma.geol.ucsb.edu/papers/BVGR-FINAL.pdf) |
| Tar | 100000000 | 0.018 | Shankodi coal tar sample, measured at 45 °C with a Brookfield T95 spindle. [Makan et al., §2.3.3 and Table 1](https://content.scirp.org/pdf/jmmce_2017090815371976.pdf) |

## Values verified at existing precision

- Liquid helium at 4.2 K, liquid normal hydrogen at 20.4 K, carbon dioxide at 25 °C and one atmosphere, and liquid water at 20 °C and one atmosphere round from 3.1682, 13.456, 14.915, and 1001.6 µPa s respectively. The source links in the catalog open the specific NIST tabulations. [NIST WebBook fluid database guide](https://webbook.nist.gov/chemistry/guide/#Thermo-Fluid)
- Air uses 1.7894 × 10⁻⁵ Pa s at standard sea level, rounded to 1.8 × 10⁻⁵ Pa s. [U.S. Standard Atmosphere 1976, Table 2B](https://ntrs.nasa.gov/api/citations/19770009539/downloads/19770009539.pdf)
- Seawater at 20 °C and 35 g/kg returns 0.00107663 Pa s in the published fit. [Sharqawy, Lienhard and Zubair, Eqs. 22–23](https://web.mit.edu/lienhard/www/papers/journal/Thermophysical_properties_of_seawater-DWT-16-354-2010.pdf)
- Ethanol at 25 °C and 0.1 MPa returns 1084.4 µPa s in the published fit. [Sotiriadou et al., Eq. 13](https://link.springer.com/article/10.1007/s10765-022-03149-z)
- Olive oil uses a measured 80.5 cP at 20 °C, rounded to 0.08 Pa s. [Nierat, Chapter 4](https://scholar.najah.edu/sites/default/files/all-thesis/tajweed_hashim_nierat.pdf)

## Added benchmarks

| Item | Pa s | Gap and source |
| --- | ---: | --- |
| Liquid nitrogen | 0.00016 | Between ordinary gases and room-temperature liquids. Saturated liquid at 77.4 K, 160.38 µPa s before rounding. [NIST WebBook, nitrogen saturation data](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7727379&Type=SatP&Digits=5&TLow=77.4&THigh=77.4&TInc=1&TUnit=K&PUnit=bar&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm&RefState=DEF) |
| Fused silica at its softening point | 3.98e6 | Between the thick pastes and the Lipari rhyolite. Grade 7980 at 1,585 °C, using the 10^7.6 poise reference. [Corning HPFS data sheet](https://www.corning.com/media/worldwide/csm/documents/HPFS_Product_Brochure_All_Grades_2022_6.pdf) |
| Fused silica at its annealing point | 1e12 | Between pitch and the glacier ice benchmark. The same glass at 1,042 °C has a reference viscosity of 10^13 poise. [Corning HPFS data sheet](https://www.corning.com/media/worldwide/csm/documents/HPFS_Product_Brochure_All_Grades_2022_6.pdf) |
| Rock beneath the Vatnajökull ice cap | 8e18 | Between the glacier ice and Earth mantle benchmarks. The best fit among the tested 10 km elastic plate models with a 35 km ice radius. [Pagli et al., §5 and Table 1](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2006JB004421) |

## Models and rebuild

This job edited the data and plaques. It added no images or models. Rebuild from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension viscosity
node scripts/build_status.cjs
```

## Open questions

- The two blood values are same-instrument clinical sample means. The paper describes controlled temperature handling without stating a numeric test temperature. The toothpaste methods identify the instrument and sample conditioning, and the peanut butter abstract reports a sample and uncertainty. A later audit could favor published flow curves with explicit shear rates for both pastes.
- The coal tar example is a warm, relatively mobile sample. A separately identified aged or heavy tar with a measured flow curve would show the other end of the range.
- Pitch in the pitch-drop experiment, Glacier ice, and Earth mantle remain Stub outside this batch.

## Verification

- Node tests passed, 285 of 285. Python ran 185 tests with 184 passing and one existing skip. Existing NumPy deprecation and neuron-builder SQLite resource warnings appeared during the Python run.
- Dataset verification passed with `--skip-determinism`. Compared the rebuilt exports against HEAD and confirmed all 33 original display IDs, 30 promoted observations, 22 existing value changes, four additions, and one selected Maple syrup. The frontend YAML and SQLite copies match, and all 34 new plaques, source URLs and locators appear in the export.
- Non-Viscosity observation, content and writer-packet JSONL lines are byte-identical. Non-Viscosity observation, content, source-link and qualifier rows and their linked source records match in SQLite.
- The content audit flags only the three existing short plaques outside the batch. The status, asset-version references, and whitespace checks passed.
- Automated GET checks returned HTTP 200 for 29 glossary links and 18 of 28 distinct value-source links. Nine source URLs returned 403 to that client, and its request for the university-hosted gasoline PDF failed. The cited values were readable in browser-indexed copies, publisher extracts or a mirror of the paper. The linked NIST WebBook queries returned viscosity tables.
