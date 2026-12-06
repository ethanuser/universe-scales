# Concentration draft

All 30 requested items now have museum-plaque descriptions and web sources. Four gap-fillers
bring the dimension to 41 displayed items, of which 34 meet the site's Draft criteria. All 37
existing display IDs were retained. The seven out-of-scope stubs and the hidden alternate blood
glucose observation retain their existing descriptions and values.

The structured inputs are in `dataset/raw/curated/concentration.json`. The plaques are in
`content/descriptions/concentration/`. The source figures, conditions and conversion details
are recorded with the raw observations and carried through to the exports.

## Changed values

All old and new values are in mol/m³.

| Item | Old | New | Basis |
| --- | ---: | ---: | --- |
| Rainwater proton concentration | 0.0025118864315095825 | 0.0025 | Dilute-water estimate at the EPA benchmark pH of about 5.6, rounded for the source precision. [EPA](https://www.epa.gov/acidrain/what-acid-rain) |
| Atmospheric carbon dioxide | 0.017 | 0.0173 | The 2024 global marine-surface dry-air mean of 422.79 ppm, evaluated at 25 °C and 1 atm. [NOAA GML](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt) |
| Dissolved oxygen in freshwater | 0.25 | 0.258 | Equilibrium with the atmosphere at 25 °C and 1 atm gives 8.263 mg/L. [Benson and Krause, Table 7](https://aslopubs.onlinelibrary.wiley.com/doi/10.4319/lo.1984.29.3.0620) |
| Intracellular ATP | 5 | 4 | Approximate intracellular concentration in living budding yeast from fluorescence measurements. [Takaine et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018071/) |
| Seawater sulfate ions | 28 | 28.9 | Sulfate mass fraction of the Reference Composition at Practical Salinity 35, with a near-surface density of 1025 kg/m³. [TEOS-10, Table D.3](https://www.teos-10.org/pubs/TEOS-10_Manual.pdf) |
| Lemon juice | 50 | 250 | Measured 48.0 g/L of citric acid in freshly squeezed lemon juice. [Penniston et al.](https://pubmed.ncbi.nlm.nih.gov/18290732/) |
| Gastric acid | 100 | 20 | Median fasting gastric pH of 1.7 in healthy young adults, expressed as an approximate hydrogen-ion activity equivalent. [Dressman et al.](https://pubmed.ncbi.nlm.nih.gov/2395805/) |
| Milk lactose | 150 | 141 | Mean of 4.69% lactose by mass and mean density of 1.0308 g/mL from the same cow's milk study. [Parmar et al.](https://www.mdpi.com/2304-8158/9/8/1004) |
| Household bleach | 500 | 760 | A named 5.25% by mass formulation with a density of 1.08 g/mL at 20 °C. [HASA SDS 104](https://hasa.com/hubfs/Product%20Assets/Bleach%205.25/Hasa-Bleach-5.25-SDS-v0718.pdf?hsLang=en) |
| Seawater sodium chloride equivalent | 600 | 617 | Total reference-composition dissolved mass of 35.16504 g/kg, treated as NaCl and expressed per volume at 1025 kg/m³. [TEOS-10](https://www.teos-10.org/pubs/TEOS-10_Manual.pdf) |
| Seawater sodium chloride | 600 | 481 | Amount of NaCl that would supply the same sodium as reference-composition seawater at 1025 kg/m³. [TEOS-10, Table D.3](https://www.teos-10.org/pubs/TEOS-10_Manual.pdf) |
| Household bleach sodium hypochlorite | 800 | 1100 | A named 7.5% by mass formulation with a specific gravity of about 1.1. [EPA product label](https://www3.epa.gov/pesticides/chem_search/ppls/005813-00120-20240708.pdf), [Clorox SDS](https://www.thecloroxcompany.com/wp-content/uploads/2020/02/Clorox-Disinfecting-Bleach.pdf) |
| Vinegar acetic acid | 800 | 833 | A named apple cider flavored distilled vinegar at 5% acidity, or 50 g acetic acid per liter. [Heinz label](https://www.heinz.com/products/00013000007658-apple-cider-naturally-flavored-distilled-vinegar-with-5-acidity), [FDA acidity convention](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-525825-vinegar-definitions-adulteration-vinegar-eels) |
| Table vinegar acetic acid | 870 | 833 | A named distilled white vinegar at the same 5% acidity. [Heinz label](https://www.heinz.com/products/00013000008549-distilled-white-vinegar), [FDA acidity convention](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-525825-vinegar-definitions-adulteration-vinegar-eels) |

## Retained values

- Neutral water and pH 4 water are dilute-water approximations. The former uses the
  ionization constant at 25 °C and the latter defines a representative pH benchmark.
  [IAPWS R11-24](https://iapws.org/technical-guidance/release/Ionization), [IUPAC pH definition](https://goldbook.iupac.org/terms/view/P04524)
- The atmospheric argon, oxygen and nitrogen values agree with the NOAA dry-air fractions
  after ideal-gas conversion at 25 °C and 1 atm and rounding. [NOAA JetStream](https://www.noaa.gov/jetstream/atmosphere)
- Blood lactate, ionized calcium, potassium, urea, glucose, bicarbonate, chloride and sodium
  were checked against the named specimen and reference interval or fasting category. The
  representative urea value uses 14 mg/dL of urea nitrogen, with two nitrogen atoms per
  urea molecule. [Mayo lactate](https://www.mayocliniclabs.com/test-catalog/overview/601685),
  [Mayo ionized calcium](https://www.mayocliniclabs.com/test-catalog/overview/8378),
  [Mayo serum electrolytes](https://www.mayocliniclabs.com/test-catalog/overview/113632),
  [Mayo urea nitrogen](https://www.mayocliniclabs.com/test-catalog/Overview/81793),
  [NIDDK fasting plasma glucose](https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis)
- Both saline labels represent 0.9% NaCl injection at 154 mmol/L. Urine urea at 250 mmol/L
  is a rounded representative point near a 256 mmol/L measurement in a bulk urine sample.
  [Hospira label](https://www.accessdata.fda.gov/drugsatfda_docs/label/2016/019480s046lbl.pdf),
  [Liu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4758351/)

## Added examples

| Item | Value in mol/m³ | Basis |
| --- | ---: | --- |
| Atmospheric sulfur hexafluoride | 4.82 × 10⁻¹⁰ | 2024 global marine-surface annual mean of 11.80 ppt at the shared dry-air conditions. [NOAA GML](https://gml.noaa.gov/webdata/ccgg/trends/sf6/sf6_annmean_gl.txt) |
| Dissolved iron in the North Pacific | 1 × 10⁻⁷ | About 0.1 nmol/L along a measured surface transect in the central subtropical gyre. [Brown et al.](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2004GC000893) |
| Atmospheric methane | 7.89 × 10⁻⁵ | 2024 global marine-surface annual mean of 1929.47 ppb at the shared dry-air conditions. [NOAA GML](https://gml.noaa.gov/webdata/ccgg/trends/ch4/ch4_annmean_gl.txt) |
| Maple syrup sucrose | 2500 | 64.37% sucrose by mass in the tested syrups and a representative density of 11.0 lb per US gallon. [Lagacé et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6556809/), [National Park Service](https://www.nps.gov/indu/learn/education/sweet-signs-of-spring.htm) |

## Rebuild and checks

The job has no model changes. To rebuild from the worktree root, run:

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension concentration
node scripts/build_status.cjs
```

- Node tests passed, 283 of 283. Python unittest discovery ran 178 tests with one existing skip.
- Scoped rebuild and dry-run passed. The corpus verifier passed with `--skip-determinism`.
  Its full-rebuild determinism check was omitted to preserve scope.
- The status and version checks passed, as did `git diff --check`.
- A scope check compared the exports against the parent revision. All 37 existing display IDs
  survived, all 34 new plaques passed the style audit, and the two YAML copies matched byte for
  byte. Unrelated JSON export rows were byte-identical. Both SQLite copies passed integrity,
  foreign-key and concentration-value checks.
- The dimension-wide description audit still flags the seven unchanged out-of-scope stubs for
  short descriptions.

## Open questions

- Both saline display IDs carry the same normal-saline formulation. The two vinegar records
  now name distinct products with the same labeled acidity. Decide whether the chart should
  consolidate either pair in a later display curation pass.
- The seawater sodium match preserves the existing short label. A future display-label
  edit could expose the sodium-matching definition directly in the picker and chart.
- Gastric pH is an activity measurement. A directly measured molar concentration could
  replace the activity-derived proxy if the catalog adopts a specified gastric specimen
  and measurement method.
