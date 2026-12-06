# Volume description and value audit

2026-11-19

Drafted all 30 requested observations and added three sourced examples in gaps. Volume has 57 selectable items, up from 54, and 42 at Draft or above, up from nine. Each requested item keeps its display ID. Every other previously selected Volume item retains its exported record.

The 33 plaques are in [content/descriptions/volume](../../content/descriptions/volume). The [raw Volume catalog](../../dataset/raw/curated/volume.json) records the numerical inputs, boundary conventions, source locators and conversions. Five legacy alternatives became display-ineligible when the new metadata caused them to appear as separate rows during the first staged build. Hydrogen atom, sand grain, soda can, shipping container and backyard pool each keep their existing canonical display row. The alternative IDs and numerical values are still in SQLite. The two apartments are distinct scenarios.

## Existing value change

| Observation | Old | New | Basis |
| --- | ---: | ---: | --- |
| City bus envelope volume | 75 m³ | 63 m³ | The rectangular envelope of the Isuzu Erga Mio 2KG-LR290J5 uses 8.990 × 2.300 × 3.045 m, yielding 62.961465 m³. This is the bus family depicted by the existing model. [Isuzu dimensions table](https://www.isuzu.co.jp/product/bus/ergamio_rt/common/pdf/ergamio_rt_syogen.pdf) |

## Other audited values

| Observation | Retained basis |
| --- | --- |
| Proton volume | The 0.84075 fm root-mean-square charge radius gives a 2.48937 × 10⁻⁴⁵ m³ comparison sphere, rounded to 2.5 × 10⁻⁴⁵ m³. [2022 CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) |
| Hydrogen atom volume | The 5.29177210544 × 10⁻¹¹ m Bohr radius gives 6.20715 × 10⁻³¹ m³, rounded to 6.2 × 10⁻³¹ m³. This radius describes a characteristic distance in the simplest ground-state model. [2022 CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) |
| Water molecule volume | Molar mass divided by density and the Avogadro constant gives 2.996885 × 10⁻²⁹ m³ per molecule in air-free bulk liquid water at 20 °C. [NISTIR 7383](https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.7383-2019.pdf), [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185), [BIPM](https://www.bipm.org/en/si-base-units/mole) |
| SARS-CoV-2 virion volume | A sphere at the reported 91 nm mean diameter to the outside of the lipid membrane gives 3.94569 × 10⁻²² m³. The boundary excludes spikes. [Ke et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7116492/) |
| Influenza virion volume | A sphere at the 120 nm mean outer diameter of the round subset gives 9.04779 × 10⁻²² m³. The boundary includes the spike layer. [Harris et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1748186/) |
| Escherichia coli cell volume | A cylinder with hemispherical caps fitted to the group's 1.4 µm mean width and 3.0 µm mean end-to-end length encloses 3.90 µm³. [Volkmer and Heinemann, Table 1](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0023126) |
| Red blood cell volume | The five donor means average 90.24 fL in the Coulter Counter results, rounded to 90 fL. [Tomaiuolo et al., Table 1](https://onlinelibrary.wiley.com/doi/10.1002/cyto.a.22215) |
| Human cell volume | The mean for cultured, rounded HeLa cells in Table I column A is 3,700 µm³. [Puck, Marcus and Cieciura](https://pmc.ncbi.nlm.nih.gov/articles/PMC2136583/), [legible Table I PDF](https://bionumbers.hms.harvard.edu/files/273.full.pdf) |
| Grain of salt volume | The reported width of about 0.5 mm gives 6.54498 × 10⁻¹¹ m³ for the catalog's spherical proxy. The observed grains are rounded cubes. [UC ANR micrographs and particle sizes](https://ucanr.edu/program/uc-master-food-preserver-program/article/salt-only-rock-we-eat-may-2025) |
| Grain of sand volume | The 1 mm lower boundary of very coarse sand gives 5.236 × 10⁻¹⁰ m³ for a sphere, rounded to 5 × 10⁻¹⁰ m³. [USGS grain-size table](https://pubs.usgs.gov/sir/2007/5254/sir2007-5254.pdf) |
| Raindrop volume | The 5 mm equivalent spherical diameter gives 65.45 mm³, rounded to 65 mm³. The size represents a large, deformed drop. [NASA GPM](https://gpm.nasa.gov/science/anatomy-of-a-raindrop), [Pruppacher and Beard](https://doi.org/10.1002/qj.49709640807) |
| Sugar cube volume | A 1 cm³ bulk envelope uses the low end of the disclosed 1–1.5 cm³ range for small molded sugar pieces. [EP0218570A1](https://patents.google.com/patent/EP0218570A1/en) |
| Teaspoon | 5 mL metric measuring convention. [NIST Metric Kitchen](https://www.nist.gov/pml/owm/metric-si/metric-kitchen/metric-kitchen-cooking-measurement-equivalencies) |
| Wine glass volume | 175 mL specified serving of still wine in Great Britain. [UK Government](https://www.gov.uk/weights-measures-and-packaging-the-law/specified-quantities) |
| Coffee mug | 300 mL rated capacity, IKEA VÄRDERA. [IKEA](https://www.ikea.com/se/en/p/vaerdera-mug-white-10277366/) |
| Soda can volume | 355 mL nominal beverage fill, Crown Standard. [Crown](https://www.crowncork.com/beverage-packaging/products/beverage-cans/12oz-355ml-standard) |
| Wine bottle | 750 mL nominal fill of a listed size for still wine. [Directive 2007/45/EC](https://eur-lex.europa.eu/eli/dir/2007/45/oj/eng) |
| Bucket | 10 L rated capacity, keeeper Mika. [keeeper](https://www.keeeper.com/product/mika/) |
| Human body volume | 70 L rounded from 70.2 L corrected body volume, a measured mean for 21 women aged 60 and older. [Christine Becker, Table 4](https://macau.uni-kiel.de/servlets/MCRFileNodeServlet/dissertation_derivate_00000709/d709.pdf) |
| Bathtub | 150 L empty-bath water capacity to overflow, Kohler Evok. [Kohler](https://me.kohler.com/wp-content/uploads/2022/01/K-21351T-ACH-0_spec_sheet.pdf) |
| Family car envelope volume | Honda Civic sedan, 184.8 × 70.9 × 55.7 in, gives a box of 11.9593 m³, rounded to 12 m³. [Honda](https://www.hondainfocenter.com/2026/Civic-Sedan/Feature-Guide/Civic-Sedan-Specifications/) |
| Room volume | Modeled clear envelope, 4 × 3 × 2.5 m = 30 m³. The EPA guide supplies context on ceiling height and sizing air cleaners. [EPA](https://www.epa.gov/sites/default/files/2018-07/documents/guide_to_air_cleaners_in_the_home_2nd_edition.pdf) |
| Shipping container volume | 33 m³ published interior cargo capacity, Maersk 20-foot standard steel dry container. [Maersk equipment specifications](https://www.maersk.com/~/media_sc9/maersk/local-information/files/africa/south-africa/important-information/container-type-and-sizes/dry-equipment-specifications-updated.pdf) |
| Swimming pool | Modeled flat-bottomed pool, 8 × 4 × 1.25 m = 40 m³ of water. The laboratory reference documents the method. [PNNL](https://basc.pnnl.gov/resource-guides/variable-speed-pool-pumps) |
| Freight train car volume | FreightCar America model 3500, 3,500 ft³ = 99.109 m³, displayed as about 100 m³. [FreightCar America](https://freightcar.com/metals/) |
| Apartment | Modeled 48 m² one-bedroom plan with a 2.5 m ceiling = 120 m³. [English dwelling space standard for context](https://www.gov.uk/government/publications/technical-housing-standards-nationally-described-space-standard/technical-housing-standards-nationally-described-space-standard) |
| Classroom volume | Modeled 60 m² classroom with a 2.5 m ceiling = 150 m³. [Building Bulletin 103 for floor-area context](https://assets.publishing.service.gov.uk/media/5f23ec238fa8f57acac33720/BB103_Area_Guidelines_for_Mainstream_Schools.pdf) |
| Apartment volume | Modeled 80 m² two-bedroom plan with a 2.5 m ceiling = 200 m³. [English dwelling space standard for context](https://www.gov.uk/government/publications/technical-housing-standards-nationally-described-space-standard/technical-housing-standards-nationally-described-space-standard) |
| House interior volume | Two modeled 80 m² stories under 2.5 m ceilings = 400 m³, excluding the attic and floor thickness. [U.S. Census Bureau for floor-area context](https://www.census.gov/construction/chars/highlights.html) |

## Added observations

| Observation | Value | Gap and source basis |
| --- | ---: | --- |
| Golf ball volume | 4.068 × 10⁻⁵ m³ | Between teaspoon and wine serving. Smooth sphere at the minimum 1.680 in diameter, before subtracting dimples. [R&A and USGA Equipment Rules, Part 4.3](https://www.usga.org/content/dam/usga/pdf/Equipment/Equipment%20Rules%20Final.pdf) |
| Mount St. Helens debris avalanche volume | 2.5 × 10⁹ m³ | Between the Great Pyramid and Lake Tahoe. Mapped bulk deposit of 2.5 km³ from the May 18, 1980 collapse. [USGS fact sheet](https://pubs.usgs.gov/fs/2013/3014/fs2013-3014_text.pdf), [USGS mapping report](https://pubs.usgs.gov/of/1996/0677/) |
| Mediterranean Sea volume | 3.708 × 10¹⁵ m³ | Between the Everest envelope and the oceans. The regional report gives 3,708,000 km³, including adjacent basins and excluding the Black Sea. [UNEP Mediterranean Action Plan, section 3.1](https://www.rac-spa.org/sites/default/files/meetings/nfp10/wg_359_inf_10_en.pdf) |

## Models and verification

The existing Volume assets and registry carry forward. The city-bus GLB remains an illustrative model. Its explorer span follows the revised item value through the existing cube-root scale. The three added entries have no dedicated visual assets.

Rebuilt from the worktree root using `/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension volume`, followed by `node scripts/build_status.cjs`.

- Node suite passes all 284 tests. Added a regression for canonical Volume display IDs after the five legacy alternatives resurfaced in the initial rebuild.
- Python suite passes, with 178 tests run and one existing skip. The dataset verifier with `--skip-determinism`, scoped dry-run, model-asset verification, completeness check, version check and `git diff --check` pass.
- Compared the rebuilt artifacts against HEAD. All 54 existing display IDs survive, the three expected IDs are new, and only the bus changed value. The 24 previously selected observations outside the requested list compare equal. Both YAML copies and both SQLite copies match. The shared observation, content and writer-packet exports preserve the non-Volume rows.
- All 33 new plaques pass the content audit. The full Volume audit still reports 16 pre-existing short descriptions outside the job.
- The browser model lab stopped at Chromium launch because the macOS sandbox denied Mach-port registration. Desktop browser access was also denied, leaving the updated city-bus rendering unverified.

## Open questions

- An independent grain-volume measurement could replace the salt proxy and make the Length, Area and Volume anchors agree on one specimen. The current width comes from micrographs and the volume retains the catalog's spherical convention.
- The two virus values use different outer boundaries. A future comparison could use the membrane for both if a same-basis influenza measurement is selected.
- The modeled rooms, apartments, house and backyard pool retain their explicit design dimensions. Real-world examples would need measured interior dimensions or fill levels, and a corresponding visualization review.
