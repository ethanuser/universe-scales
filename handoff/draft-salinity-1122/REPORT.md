# Salinity draft

Promoted the 30 requested entries from Stub to Draft and added Don Juan Pond at the upper end of the scale. Salinity now has 31 Drafts across 33 displayed observations and is In progress. The 32 existing display IDs are preserved.

The [curated data](../../dataset/raw/curated/salinity.json) records the sample, condition, source figure, locator, and calculation for each point. The [plaques](../../content/descriptions/salinity) use named samples, regional benchmarks, or formulation details where a broad item name covers a range. The dimension introduction now explains how total dissolved solids, sums of ions, and salt-equivalent estimates are used on a mass-fraction axis.

## Value changes

Old and new values are fractions of the whole liquid by mass on the plot.

| Item | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Ultrapure water | 1e-7 | 1e-10 | Type E-1.2 evaporation-residue guideline, up to 0.1 µg/L. [ASTM D5127-13, Table 1](https://store.astm.org/d5127-13.html) |
| Rainwater | 1e-5 | 8.6e-6 | Sum of nine major ions at Maolan National Karst Forest Park, about 8.62 mg/L. [Maolan rain chemistry, Table 1](https://www.mdpi.com/2073-4433/11/12/1315) |
| Desalinated water | 5e-5 | 2.5e-4 | Midpoint of 208–288 mg/L calculated dissolved solids in reverse-osmosis permeate. [Olympic Dam pilot, Table H2.3.2](https://www.bhp.com/-/media/bhp/regulatory-information-media/copper/olympic-dam/0000/supplementary-eis-appendices/appendix-h2_water-and-sediment-quality.pdf) |
| Mountain stream freshwater | 5e-5 | 3e-5 | 30 mg/L dissolved solids as the upper benchmark for usual concentrations in a Colorado alpine stream record. [Caine and Thurman](https://pubs.usgs.gov/publication/70016012) |
| Great Lakes water | 1e-4 | 6e-5 | Historical Lake Superior dissolved-solids concentration of 60 mg/L. [Environment Canada, Table 3.2](https://publications.gc.ca/collections/collection_2019/eccc/En13-5-02-308-eng.pdf) |
| Tap water | 5e-4 | 5.11e-4 | 511 ppm average total dissolved solids in the East Los Angeles System, 2022–2024. [California Water Service](https://www.calwater.com/ccrs/ela-ela-2024/) |
| Freshwater aquarium | 1e-3 | 6.9e-4 | 0.69 ppt mean salinity-meter reading for recirculating zebrafish tanks. [Zebrafish feeding trial, water quality table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6916735/) |
| Greenland fjord water | 0.008 | 0.0081 | Inner Godthåbsfjord summer sample, using the reported 8.1 as approximate g/kg. [Fries, Chapter III](https://eprints.soton.ac.uk/427039/1/Fries_David_PhD_Thesis_Nov_2018.pdf) |
| Blood plasma | 0.009 | 0.0083 | Typical Na, K, Cl, bicarbonate and free Ca sum to 8.45 g/L. Use about 1.02 kg/L for plasma density. [Medical Physiology, Table 3-1](https://accessmedicine.mhmedical.com/content.aspx?bookid=1291&jumpsectionid=75576425&resultclick=2&sectionid=75576369), [gravimetric study](https://academic.oup.com/clinchem/article-abstract/20/5/615/5677011) |
| Urine | 0.009 | 0.0081 | Five-ion subtotal of 8.125 g/L from a set of fresh samples. Urea is outside this subtotal. [Finnish field pilot, Table 1](https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2020.570637/full) |
| Human sweat | 0.01 | 0.0026 | Whole-body exercise sample means for sodium, chloride, and potassium sum to 2.55 g/L. [Baker et al., §3.3 and Table 1](https://physoc.onlinelibrary.wiley.com/doi/10.14814/phy2.14524) |
| Brackish estuary | 0.015 | 0.002 | The San Francisco Estuary X2 reference is the near-bottom Practical Salinity 2 contour. [USGS Physics to Fish](https://pubs.usgs.gov/publication/ofr20231087/full) |
| Mediterranean Sea | 0.038 | 0.0387 | Western Levantine Intermediate Water around Practical Salinity 38.5, converted to about 38.7 g/kg Reference Salinity. [Argo analysis, Figure 2e](https://os.copernicus.org/articles/18/129/2022/os-18-129-2022.html), [TEOS-10 conversion](https://www.teos-10.org/pubs/Getting_Started.pdf) |
| Pickle brine | 0.05 | 0.066 | 6.6% sodium chloride by weight for the initial 25° salometer cucumber brine. [USDA-affiliated brining procedure](https://www.ars.usda.gov/ARSUserFiles/60701000/Pickle%20Pubs/p106.pdf) |
| Great Salt Lake | 0.14 | 0.12 | Historical Gilbert Bay south-arm mean from nearly 50 years of samples. [Utah Geological Survey](https://geology.utah.gov/map-pub/survey-notes/salt-crust-great-salt-lake/) |
| Soy sauce | 0.14 | 0.137 | 13.7% sodium chloride by mass for the standard traditionally brewed sauce in the product table. [Kikkoman industrial catalog](https://klassingredients.com/wp-content/uploads/2023/06/Kikkoman-Industrial-Product-Catalog-2022.pdf) |
| Salt evaporation pond | 0.25 | 0.176 | 176 g/kg in pond P3F, a late primary concentrator in Western Australia. [Segal, Table 3.1](https://research-repository.uwa.edu.au/files/3222191/Segal_Richard_Daniel_2005.pdf) |
| Lake Urmia | 0.12 | 0.217 | Historical September tabulation of 251 g/L dissolved salts and 1159 g/L brine density. [Soudi, Table 3.10, September 1991 row](https://iris.unipv.it/retrieve/e1f104fc-3b5f-8c6e-e053-1005fe0aa0dd/Final%20version%20of%20PhD%20thesis-Mina%20Soudi.pdf) |
| Brine pool | 0.2 | 0.2191 | 219.1 g/kg sum of ionic species in the small pool below the East Flower Garden Bank brine overflow in 1977. [Northern Gulf of Mexico Topographic Features Study, Table X-C-24](https://www.govinfo.gov/content/pkg/GOVPUB-I-fed90e3884370ffecda1ca4e706b0c20/pdf/GOVPUB-I-fed90e3884370ffecda1ca4e706b0c20.pdf) |
| Hypersaline brine pool | 0.3 | 0.2581 | 258.1 g/kg Orca Basin brine. [Northern Gulf of Mexico Topographic Features Study, Table X-C-24 continued](https://www.govinfo.gov/content/pkg/GOVPUB-I-fed90e3884370ffecda1ca4e706b0c20/pdf/GOVPUB-I-fed90e3884370ffecda1ca4e706b0c20.pdf) |
| Saturated salt brine | 0.26 | 0.264 | 26.4% by mass sodium chloride at saturation at 25 °C. [USGS Professional Paper 475-D, Table 156.1](https://pubs.usgs.gov/pp/0475d/report.pdf) |
| Dead Sea | 0.34 | 0.276 | 342.4 g/L dissolved salts divided by a brine density of 1240 g/L. [Geological Survey of Israel, §2.3 and Table 1](https://www.gov.il/BlobFolder/reports/gavrieli-et-al-report-2011-19/he/report_Tahal-GSI-19-2010.pdf) |

## Values verified at existing precision

- Upper Chesapeake Bay uses the upper edge of a mapped 2.6–5.0 ppt band. Chesapeake Bay estuary uses about 15 ppt for the central main stem. Both refer to the mean surface pattern from 1985 to 2018. [Chesapeake Bay Program surface map](https://d18lev1ok5leia.cloudfront.net/chesapeakebay/documents/salinity_surface.pdf)
- Baltic Sea uses 7 near the lower end of the Baltic Proper surface range of 7–8. Black Sea uses 18 at catalog precision from a southeastern surface study. Red Sea uses 40 for the northern surface on the 2001 summer cruise. [HELCOM](https://stateofthebalticsea.helcom.fi/overview/about-the-baltic-sea/), [Black Sea field study](https://www.sciencedirect.com/science/article/pii/S0078323421000956), [Sofianos and Johns](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2006JC003886)
- Seawater rounds the TEOS-10 reference composition of 35.16504 g/kg to 35. [TEOS-10 manual](https://www.teos-10.org/pubs/gsw/pdf/TEOS-10_Manual.pdf)
- Normal saline uses 9 g/L from the labeled formulation and a dilute-solution density approximation. Human tears uses an ideal sodium chloride equivalent of 302 mOsm/L, about 8.8 g/L, rounded to 0.009 by mass. [B. Braun label](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47a0313f-36df-4fa6-a828-c9e1946ba9b0), [Gilbard et al. osmometry](https://pubmed.ncbi.nlm.nih.gov/646697/)

## Addition

Don Juan Pond uses a published upper benchmark of 0.4 by mass. Its calcium chloride brine extends the high end and illustrates how salt composition affects freezing. [Toner et al.](https://faculty.washington.edu/dcatling/Toner2017_Don_Juan_Pond_water_chemistry.pdf)

## Models and rebuild

This job covers data and prose. Don Juan Pond uses the site's standard text presentation.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension salinity
node scripts/build_status.cjs
```

## Open questions

- A direct multi-ion mass assay of the same human tear samples could replace the current osmotic equivalent. A gravimetric or multi-ion trace-salts result for a named ultrapure water sample could replace the ASTM residue-limit benchmark.
- A future revision could compare practical and absolute salinities in Baltic, fjord and estuarine water where paired data exist. The current approximate conversions keep the observation conditions and method visible.
- Lake Assal and Highly evaporated brine remain Stubs outside the requested batch. Their values still need direct mass-fraction evidence or a solute concentration and matching density.

## Verification

- Node passed 285 tests. Python ran 185 tests with one skip and reported existing dependency deprecation and neuron-builder SQLite resource warnings.
- The dataset verifier passed with `--skip-determinism`. A scoped comparison retained all 32 existing display IDs and confirmed the 22 value changes, 31 verbatim plaques with source locators, and byte-identical copies of frontend YAML and SQLite. The non-Salinity observations, content, source links, and qualifiers matched the baseline in SQLite. Non-Salinity observation, content and writer-packet JSONL records also matched byte for byte.
- The content audit flagged only the two pre-existing short descriptions named above. Completeness, version references, and `git diff --check` passed.
- Offline asset verification passed for 282 GLBs and 292 registry matches. The model-lab audit stopped at the documented Chromium startup restriction (Mach port permission denied).
- The direct HTTP client hit access challenges on some links, including publisher articles and repository PDFs. Source figures for those entries were available through web retrieval.
