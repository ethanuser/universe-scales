# Roughness Draft pass

Promoted all 30 requested Roughness entries to Draft and preserved their display IDs and names. The chart now has 31 Draft entries. Coarse sandpaper fills part of the gap between micrometer-scale finishes and millimeter-scale paving textures. The P60 and P400 cases come from the same experiment, which makes their measured roughness directly comparable.

Replaced generic estimates with a named sample and metric for each displayed value. The dimension introduction distinguishes profile roughness, areal roughness, RMS height, peak-to-valley measures and pavement texture depth. The raw records give each source figure, unit, metric, specimen, method details and table or figure locator. Pairs cover two finishes of a silicon wafer, dense- and open-graded asphalt, and two sidewalks measured in Braga. The old duplicate Human skin observation remains in the dataset as a deprecated, hidden record at its historical 20 µm. The displayed Human skin observation retains its original ID and uses an inner-forearm measurement.

## Value audit

All stored values below are in meters. The new values use the source unit conversion. The optical flat retains the same plotted value as a manufacturer's RMS limit. Mirror polish retains the same plotted value for a measured Rz. The sidewalk entries use the authors' published estimated texture depths calculated from laser profiles.

| Entry | Previous (m) | Draft (m) | Source figure | Metric | Source and locator |
| --- | ---: | ---: | ---: | --- | --- |
| Optical flat | `1e-10` | `1e-10` | ≤1 Å RMS | RMS microroughness limit | [Edmund Optics, superpolished substrates, surface roughness and surface flatness specifications](https://www.edmundoptics.com/f/PdfExport/39670) |
| Silicon wafer | `5e-10` | `1.07e-08` | 10.7 nm | RMS height, Rq | [Di Silvestro et al., section 3.1 and Figure 1a](https://www.mdpi.com/1996-1944/17/3/592) |
| Polished silicon wafer | `1e-09` | `1e-10` | 0.10 nm | RMS height, Rq | [Di Silvestro et al., section 3.1 and Figure 1b](https://www.mdpi.com/1996-1944/17/3/592) |
| Mirror polish | `2e-09` | `2e-09` | 20 Å | profile roughness, Rz | [Surface Properties of Polished Stainless Steel, abstract](https://www.sciencedirect.com/science/article/pii/S0007850607613614) |
| Optical mirror | `5e-09` | `1.732e-10` | 0.1732 nm | RMS surface height | [LIGO T1600463-v1, section 2.2.1, map 1](https://dcc.ligo.org/public/0139/T1600463/001/T1600463-v1.pdf) |
| Compact disc surface | `1e-08` | `4.95e-08` | 49.5 nm | AFM roughness of exposed recording layer | [Comparison of Gold CD-R Types, Table 1, Inkjet CD-R, inner region, 10 × 10 µm scan](https://doi.org/10.5935/0103-5053.20150308) |
| Polished glass | `1e-08` | `5.7e-09` | 5.7 nm | mean profile roughness, Ra | [Optical polishing process, verification experiment and abstract](https://www.sciencedirect.com/science/article/pii/S1526612517303134) |
| Smartphone glass | `5e-08` | `3e-10` | 0.3 nm | mean roughness, Ra | [EP2233447A1, Example 2, paragraphs 0055–0056](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20100929/patents/EP2233447NWA1/document.pdf) |
| Ground steel | `1e-06` | `2e-07` | 0.2 µm | mean profile roughness, Ra | [Digital light processing-based additive manufacturing of resin bonded SiC grinding wheels, Figure 18 and accompanying text](https://opus.hs-furtwangen.de/frontdoor/deliver/index/docId/7585/file/s00170-021-08016-z.pdf) |
| Machined metal finish | `1e-06` | `1.03e-06` | 1.03 µm | mean profile roughness, Ra | [Experimental Investigation of Turning AISI 1045 Steel for Surface Roughness and Chip Formation, Table 4.9, experiment 1](https://etd.astu.edu.et/server/api/core/bitstreams/a7755278-d7db-4989-af99-5a4572295c3c/content) |
| Machined aluminum | `1.6e-06` | `1.581e-06` | 1.581 µm | mean profile roughness, Ra | [Dry Milling Machining, Table 5, experiment 5](https://ijtech.eng.ui.ac.id/download/article/4208) |
| Frosted glass | `2e-06` | `1.34e-06` | 1.34 µm | mean areal roughness, Sa | [Frayret et al., Table 1, sample AF(H)Cl(L)W(L)](https://opg.optica.org/ao/abstract.cfm?uri=ao-47-21-3932) |
| Paper | `5e-06` | `3.503e-06` | 3.503 µm | mean areal roughness, Sa | [Nanovea, A Better Look at Paper, Figure 5, 50 × 50 mm linen paper scan](https://nanovea.com/App-Notes/paper-roughness.pdf) |
| Printer paper | `1e-05` | `2.288e-06` | 2.288 µm | mean areal roughness, Sa | [Nanovea, A Better Look at Paper, Figure 3, 50 × 50 mm copy paper scan](https://nanovea.com/App-Notes/paper-roughness.pdf) |
| Fine sandpaper | `2e-05` | `1.061e-05` | 10.61 µm | mean profile roughness, Ra | [Barreau, Table 3.1, substrate SP2](https://opus.bsz-bw.de/inmdok/files/259/SciDok_2017_Barreau.pdf) |
| Human skin | `5e-05` | `6.7e-06` | 6.7 µm | mean areal roughness, Sa | [Dąbrowska et al., Figure 9e, before water exposure](https://www.research-collection.ethz.ch/server/api/core/bitstreams/1d68ac1c-a630-4727-8b37-c1c0faa19737/content) |
| Planed wood | `5e-05` | `5.7e-06` | 5.7 µm | mean profile roughness, Ra | [Gurau et al., Table 3, untreated control across the grain](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2017/05/BioRes_12_2_4283_Gurau_Surface_Quality_Planed_Thermally_Treat_Beech_Wood_11613.pdf) |
| Unpainted drywall | `5e-05` | `4.68e-05` | 46.8 µm | profile roughness depth, Rz | [Braun, section 3.2.2, text accompanying Figure 22](https://www.faps.fau.de/wp-content/uploads/2023/12/Braun_Diss_MB_424.pdf) |
| 3D-printed plastic | `0.0001` | `1.351e-05` | 13.51 µm | mean profile roughness, Ra | [Impact of Printing Parameters, Tables 3, 4 and 6, specimen L1 side face](https://www.mdpi.com/2076-3417/16/6/2904) |
| Felt fabric | `0.0001` | `3e-05` | 30 µm | mean areal roughness, Sa | [Investigation of Surface Properties and Heterogeneity in Gas Diffusion Layers, section 2.3.1 and Figure 2.2](https://www.collectionscanada.ca/obj/thesescanada/vol2/OTU/TC-OTU-25581.pdf) |
| Orange peel texture | `0.0001` | `1.094e-05` | 10.94 µm | mean areal roughness, reported as Ra | [Wang et al., Table 2, orange, and roughness calculation method](https://ift.onlinelibrary.wiley.com/doi/10.1111/j.1750-3841.2008.00998.x) |
| Sanded wood | `0.0001` | `5.311e-06` | 5.311 µm | processing roughness, Ra | [Gurau, Testing the Processing-Induced Roughness of Sanded Wood Surfaces, Table 1, Oak P120](https://www.mdpi.com/1999-4907/13/2/331) |
| Cast iron skillet surface | `0.0002` | `1.4428e-05` | 14.428 µm | RMS areal roughness, Sq | [Digital Metrology, Lodge cast iron pan, form-removed height map with statistics](https://digitalmetrology.com/dataset/cast-iron-pan/) |
| Pumice stone | `0.0005` | `2.39e-06` | 2.39 µm | RMS areal grain roughness, Sq | [Predicting residual friction angle of lunar regolith, section 3.1, p. 732, citing He and Senetakis (2019)](https://files.sciengine.com/pdfs/2095-9273/E1797BBAFCED4D2B90842C90FAF15AC4.pdf) |
| Concrete sidewalk | `0.001` | `0.00084` | 0.84 mm | estimated texture depth, ETD | [Pedestrian Perceptions of Sidewalk Paving Attributes, Table 8, site P6](https://www.mdpi.com/2412-3811/10/4/79) |
| Road asphalt | `0.001` | `0.00065` | 0.65 mm | mean profile depth, MPD | [Laser Scanning on Road Pavements, Table 3, DGAC](https://www.mdpi.com/1424-8220/12/7/9110) |
| Tree bark | `0.002` | `0.002064` | 2.064 mm | mean ridge-to-furrow amplitude | [Van Stan et al., Table 3, Quercus robur, metric R](https://www.tandfonline.com/doi/pdf/10.1080/02626667.2015.1083104) |
| Asphalt road | `0.005` | `0.00154` | 1.54 mm | mean profile depth, MPD | [Laser Scanning on Road Pavements, Table 3, OGAC](https://www.mdpi.com/1424-8220/12/7/9110) |
| Cobblestone | `0.01` | `0.00243` | 2.43 mm | estimated texture depth, ETD | [Pedestrian Perceptions of Sidewalk Paving Attributes, Table 8, site P1](https://www.mdpi.com/2412-3811/10/4/79) |
| Gravel surface | `0.01` | `0.0045` | 4.5 mm | mean of local laser roughness estimates | [DTU thesis, section 3.6.4, Figure 3.12 and Table 3.2, gravel row](https://backend.orbit.dtu.dk/ws/files/4724729/oersted-dtu2868.pdf) |
| Coarse sandpaper | New | `8.394e-05` | 83.94 µm | mean profile roughness, Ra | [Barreau, Table 3.1, substrate SP4](https://opus.bsz-bw.de/inmdok/files/259/SciDok_2017_Barreau.pdf) |

## Rebuild and checks

Only Roughness was rebuilt with the scoped pipeline. This job updated the dimension's dataset metadata and prose.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension roughness
node scripts/build_status.cjs
```

- Node suite passed all 285 tests. Python ran 185 tests with one existing skip.
- `scripts/dataset/verify_dataset.py --skip-determinism` passed. The full rebuild and its determinism check were outside this job's scope.
- The Roughness content audit checked 31 plaques and found zero issues. Status and asset-version checks passed.
- Compared the exported display IDs and values with the baseline and raw source units. All 30 old IDs are present, 28 values changed and all 31 source figures reproduce the stored values. Verified matching site and frontend YAML, bundle contents, SQLite integrity and matching SQLite copies. Compared unrelated rows in the shared JSON exports and dimension-linked SQLite tables with their baseline.
- No images or models were added or changed.

## Open questions

- Generic display names and existing photos still stand for specific measured examples. The prose identifies the examples, including the industrial carbon-fiber felt, the prototype cover glass and the exposed CD-R recording layer. A future image pass can match the photos more closely to those specimens.
- The numerical pumice value is available in a published comparison that attributes it to the original experiment. The original article's public abstract confirms the interferometry and vesicular surface. The compact-disc paper's table leaves its AFM roughness statistic unspecified. Both limitations are recorded alongside the observations. [Original pumice experiment](https://link.springer.com/article/10.1007/s11440-019-00867-x)
