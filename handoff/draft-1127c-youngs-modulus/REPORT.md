# Young's Modulus source audit

Date: 2026-11-27

## Scope and method

Reviewed the 36 existing material records. Replaced Wikipedia citations and refined the value/description for 11 familiar materials where an official manufacturer property sheet, engineering handbook, or direct test report gave a traceable elastic-modulus value and a sufficiently clear specimen or product scope. Existing item names and IDs were preserved; no entries were hidden or removed. Values remain in pascals in the YAML authoring file.

Modulus is an elastic stress/strain slope, not yield strength or ultimate tensile strength. The sources do not all measure the same mode: most selected polymer and fiber values are tensile, steel is explicitly tensile, concrete is an ASTM C469 static compression modulus, and Sitka spruce is a static-bending longitudinal modulus. The descriptions make those distinctions explicit and avoid treating these values as interchangeable exact constants.

## Updated records

- **Wood (Soft), 10.8 GPa:** USDA Forest Products Laboratory *Wood Handbook*, Sitka spruce, clear straight-grained specimens, longitudinal static bending, 12% moisture content; specific gravity 0.40. [Handbook, GTR-299](https://www.fpl.fs.usda.gov/documnts/fplgtr/fpl_gtr299.pdf).
- **Aluminum, 68.3 GPa:** Kaiser 6061-T6/T651 sheet, coil, and plate datasheet. The supplier calls this an elastic modulus and does not separate tension from compression or state a test temperature; the plaque does not imply a tensile-only test. [Kaiser datasheet](https://online.kaiseraluminum.com/depot/PublicProductInformation/Document/1015/Kaiser_Aluminum_6061_Sheet_Coil_and_Plate.pdf).
- **Steel, 193 GPa:** AISI 304 / UNS S30400 Young's modulus in tension at 20 °C; the same table gives 179 GPa at 500 °C. [International Molybdenum Association handbook](https://www.imoa.info/download_files/stainless-steel/Austenitics.pdf).
- **Titanium, 105 GPa:** Carpenter's nominal modulus of elasticity for Ti-6Al-4V, 15.2 million psi converted to pascals. The manufacturer does not identify tension/compression or temperature for this modulus entry, so the plaque explicitly marks that qualification. [Carpenter datasheet](https://www.carpentertechnology.com/hubfs/7407324/Material%20Saftey%20Data%20Sheets/Ti%206Al-4V.pdf).
- **Concrete, 36.1 GPa:** Direct ASTM C469 static compression test on 6 × 12 inch cylinders of Miles Sand & Gravel Special 4000D at 28 days; laboratory reported 5.23 million psi average modulus. This is not inferred by relabeling compressive strength. [WSDOT research report and lab results](https://www.wsdot.wa.gov/research/reports/fullreports/845.1.pdf).
- **Glass, 71.5 GPa:** Typical soda-lime silicate glass property, density 2.49 g/cm³, from Corning's comparison of glass materials. The value is not specified for a test temperature or a particular production lot. [Corning TIP 306](https://www.corning.com/media/worldwide/cdt/documents/TIP_306.pdf).
- **Ceramic, 370 GPa:** CoorsTek nominal 99.5% alumina (AD-995) elastic modulus at 20 °C; density 3.90 g/cm³. This is one alumina grade, not all ceramics. [CoorsTek alumina property table](https://www2.coorstek.com/en/materials/alumina/).
- **Carbon Fiber, 230 GPa:** Toray T700S filament tensile modulus along the fiber axis, method TY-030B-01; density 1.80 g/cm³. It is a fiber value, not a laminate or composite value. [Toray datasheet](https://www.toraycma.com/wp-content/uploads/T700S-Data-Sheet-4.22.2025.pdf).
- **Polyethylene, 1.38 GPa:** Mitsubishi Chemical Advanced Materials Proteus HDPE tensile modulus, ASTM D638; density 0.960 g/cm³. This product-grade value is not generalized to all polyethylene. [Product datasheet](https://www.polymershapes.com/wp-content/uploads/2020/04/Polymershapes_MitsubishiChemicalAdvancedMaterials_DataSheet-Proteus-HDPE.pdf).
- **ABS Plastic, 2.3 GPa:** INEOS Styrolution Terluran GP-35 tensile modulus, ISO 527. Kept separate from the same product's yield stress and impact strength. [Manufacturer product specification](https://eshop.ineos-styrolution.com/Product/Terluran_TERLURAN-GP-35_SKU300600120829.html?SKU=300600120829&SelectedRegion=Region_Asia).
- **Nylon, 3.3 GPa:** Ensinger TECAMID 6 (PA 6) tensile modulus, DIN EN ISO 527-2; standard-climate values taken directly after machining. The handbook flags strong humidity dependence. [Ensinger engineering plastics manual](https://www.ensingerplastics.com/en-us/-/media/ensinger/files/document-teaser-files/brochures/shapes/engineering-plastics-manual-english.ashx).

## Not promoted

Foam remains unchanged. The available Covestro Bayfit information reports compressive stress at 40% strain, not a small-strain Young's modulus; substituting that number would conflate a finite-strain foam response with the dimension's elastic slope. Other generic or specialist records remain untouched in this bounded pass. No new items were added.

## Files and checks

- Raw authoring YAML: `dataset/raw/legacy_yaml/youngs-modulus.yaml`
- Plaques: `content/descriptions/youngs-modulus/`
- Validation: parsed YAML with `venv/bin/python` and PyYAML; confirmed 36 records and unchanged unique names; checked all 11 plaque front matters against their existing item names; checked scoped trailing whitespace.
- No rebuild, generated-file edit, or commit was performed.
