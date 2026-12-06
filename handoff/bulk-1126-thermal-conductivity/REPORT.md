# Thermal conductivity bulk rigor pass

## Scope and outcome

- Added concise museum-plaque Markdown for all 22 catalog labels in `content/descriptions/thermal-conductivity/`.
- Replaced the curated records' Wikipedia `source_url` values with primary technical references, standards-backed government data, or the manufacturer's exact product data sheet. Values, labels, and IDs were otherwise preserved.
- Corrected Air from 0.024 to 0.0264 W/(m·K) and Carbon dioxide gas from 0.016 to 0.0168 W/(m·K), both using the 300 K column of the NIST 100 kPa gas table. The 0.0247 W/(m·K) carbon dioxide figure is for 400 K and was not used.
- Retained Ice at about 2.2 W/(m·K) and specified near-freezing solid ice using the ASHRAE property correlation. An alternative comparison table's 1.6 W/(m·K) did not specify a condition and was not used.
- Marked generic `Aerogel` as not display eligible. It duplicates `Silica aerogel` at the same value, while “aerogel” describes a family and the record supplies no composition or specimen. No selection configuration was changed. Kept `Silica aerogel` selected, but its 0.013 value remains a representative catalog figure: NASA's materials database supports the material category and low-conductivity description, not a readily exposed condition-matched datum for that exact number. Treat this as an unresolved source/value pairing, not a universal property.

## Main references

- NIST, [Thermal Conductivity of Gases](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926438): Air and CO₂ at 300 K and 100 kPa; helium temperature table.
- NIST, [Reference Correlations for Thermophysical Properties of Liquid Water at 0.1 MPa](https://www.nist.gov/publications/reference-correlations-thermophysical-properties-liquid-water-01-mpa).
- USDA Forest Products Laboratory, [Wood Handbook](https://www.fpl.fs.usda.gov/documnts/fplgtr/fplgtr282/fpl_gtr282.pdf): softwood ranges and dependencies on moisture, species, and grain orientation.
- FHWA, [Appendix B: Models Selected for Incorporation into HIPERPAV II](https://www.fhwa.dot.gov/publications/research/infrastructure/pavements/pccp/04127/appb.cfm): concrete by aggregate and sintered-clay-brick range.
- NIST-hosted NASA thermal-control lecture, [Conduction Heat Transfer – Material Properties](https://ntrs.nasa.gov/api/citations/20230001953/downloads/ENAE%20691%20Spring23%20Thermal%20Cottingham.pdf): comparative values for ice, glass, water, insulation materials, and common solids. This is a NASA-hosted teaching reference drawing on a spacecraft handbook, not an original measurement series.
- NIST, [Thermal conductivity of selected materials](https://www.govinfo.gov/content/pkg/GOVPUB-C13-8864f8c90e1152502d9fde2e4679a6b2/pdf/GOVPUB-C13-8864f8c90e1152502d9fde2e4679a6b2.pdf) and [WR15 thermal-noise standard](https://www.govinfo.gov/content/pkg/GOVPUB-C13-ace8745302b07bd5275ce0a2408b40ad/pdf/GOVPUB-C13-ace8745302b07bd5275ce0a2408b40ad.pdf): temperature-specific metal data and stainless-steel grade example.
- AIST, [Thermophysical property database: semiconductors and semimetals](https://tpds.db.aist.go.jp/opendata/semicon_semimetal_tc_en.html): spread in reported silicon conductivity measurements.
- Utah Geological Survey, [Typical Thermal Conductivity Values of Rocks](https://geology.utah.gov/docs/geothermal/ngds/pdf/geothermal_B%26R.pdf): granite mean and range.
- NASA Ames, [TPSX Silica Aerogel material record](https://tpsx.arc.nasa.gov/MaterialProperty?id=32&property=3&units=eng); va-Q-tec, [VIP technical data](https://www.va-q-tec.com/wp-content/uploads/pimcore-2/240829_va-Q-vip_Englisch%20-%20V01.pdf).
- Diamond's 2,200 W/(m·K) remains a high-quality crystal benchmark, not a generic all-diamond value. Linked the primary study, [Thermal conductivity of diamond between 170 and 1200 K and the isotope effect](https://doi.org/10.1103/PhysRevB.47.14850), which reports measurements on natural and synthetic single crystals across that temperature range.

## Caveats and follow-up

- Several record values remain broad material-class conventions rather than reproducible measurements: polyurethane foam, EPS, brick, concrete, granite, stainless steel, silicon, aluminum, and diamond are grade-, specimen-, temperature-, moisture-, porosity-, or direction-dependent. The plaques name the main dependencies and avoid presenting rounded values as universal constants.
- Air and CO₂ are now condition-matched to 300 K and 100 kPa. Helium's source table is condition-dependent; the catalog's 0.15 is approximate and should be tied to a chosen temperature before the next numeric audit.
- Aerogel's generic record was excluded at the record level only; selection configuration remains untouched as requested. The existing silica-aerogel number is retained pending a recoverable specimen-specific source.
- No rebuilds, generated exports, status files, `AGENTS.md`, selection configuration, commits, or staging were performed.

## Verification

- Parsed the curated JSON with `jq` and reviewed the scoped diff for only `dataset/raw/curated/thermal-conductivity.json`, `content/descriptions/thermal-conductivity/*.md`, and this report.
- No project rebuild or test suite was run, per instruction.
