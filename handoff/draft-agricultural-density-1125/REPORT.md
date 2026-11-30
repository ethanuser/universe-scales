# Agricultural density draft

Promoted all 24 requested countries to Draft. Added Greece, Thailand, South Korea and Ecuador in gaps in the recalculated range, and Singapore as a high-end example of the effect of a small arable area. The chart now has 29 Drafts and is In progress. All 24 original display IDs are preserved.

The new benchmark pairs **2024 employment in agriculture, forestry and fishing** with **2024 arable land area**. The ILO count includes people employed across the sector, so the chart now uses agricultural-sector workers in all three unit labels. The dimension introduction explains that temporary crops, temporary pasture and fallow land contribute to arable area. Permanent crops and pastures are separate land-use categories. Some plaques use this difference to explain why a national ratio can be high even when the country's agriculture relies heavily on pasture, perennial crops, or aquaculture. [ILO employment methodology](https://ilostat.ilo.org/databases/iloest/description/), [FAO land-use classification](https://www.fao.org/4/a0135e/A0135E07.htm)

The curated rows record the employment figure, its row locator, the arable area with a source link, and the calculation. Each plaque links to its country-specific context. Five unsupported alternatives remain as deprecated historical records with their seed figures recorded in the raw file (Argentina 5, France 30, Germany 35, India 700 and Rwanda 450). [Curated observations](../../dataset/raw/curated/agricultural-density.json), [Country plaques](../../content/descriptions/agricultural-density)

## Source inputs and calculation

- Numerator from ILOSTAT's November 2025 modelled edition. Annual indicator `EMP_2EMP_SEX_ECO_NB_A`, year 2024, both sexes (`SEX_T`), agriculture sector (`ECO_SECTOR_AGR`), one row per ISO alpha-3 code listed below. The source dictionary identifies each selected row as ILO Modelled Estimates. The series uses 13th ICLS employment definitions. The filtered CSV retrieved on 2026-11-25 had SHA-256 `c8863e971163ec1045542c79925d34b57ad893776045f4cc4a586d47f73d780a`. [ILOEST tables](https://ilostat.ilo.org/databases/iloest/), [Indicator dictionary](https://rplumber.ilo.org/metadata/dic?var=indicator&lang=en&format=.csv), [Filtered data download](https://rplumber.ilo.org/data/indicator/?id=EMP_2EMP_SEX_ECO_NB_A&time=2024&sex=SEX_T&classif1=ECO_SECTOR_AGR)
- Denominator from FAOSTAT land use, distributed in World Development Indicators as `AG.LND.ARBL.HA`. Used the 2024 column for the same country code in each row. The WDI file reports an update date of 2026-11-11. The CSV ZIP retrieved on 2026-11-25 had SHA-256 `c574a1aff995720a0942640bb779df1259b32303524d98326c883d466d6ad81a`. [WDI series](https://data.worldbank.org/indicator/AG.LND.ARBL.HA), [CSV download](https://api.worldbank.org/v2/en/indicator/AG.LND.ARBL.HA?downloadformat=csv)

Multiply the employment figure in thousands by 1,000, divide the arable hectares by 100 to get square kilometers, then divide people by square kilometers. Round the result to three significant figures. The table retains the source-side figures for recomputation if a publisher revises its files.

## Value changes and additions

The old column gives the prior plotted values. The new column uses agricultural-sector workers per square kilometer of arable land. Of the 24 requested values, 23 changed and Australia verified at 1.00.

| Country | ISO code | Old | ILO workers (thousands) | FAOSTAT/WDI arable area (ha) | New |
| --- | --- | ---: | ---: | ---: | ---: |
| Argentina | ARG | 0.8 | 1,491.521 | 46,841,935 | 3.18 |
| Australia | AUS | 1 | 313.739 | 31,265,000 | 1.00 |
| Brazil | BRA | 1.2 | 7,756.979 | 55,642,000 | 13.9 |
| France | FRA | 1.5 | 703.561 | 16,881,995 | 4.17 |
| Germany | DEU | 2 | 468.25 | 11,656,000 | 4.02 |
| Canada | CAN | 4 | 231.028 | 38,064,000 | 0.607 |
| India | IND | 6.5 | 246,973.731 | 153,809,668 | 161 |
| Rwanda | RWA | 10 | 1,836.003 | 1,162,418 | 158 |
| South Africa | ZAF | 12 | 971.009 | 12,000,000 | 8.09 |
| Mongolia | MNG | 15 | 367.468 | 1,123,166 | 32.7 |
| United States | USA | 20 | 2,664.602 | 151,553,420 | 1.76 |
| Mexico | MEX | 22 | 6,877.315 | 20,000,788.3 | 34.4 |
| Spain | ESP | 25 | 742.626 | 11,384,222 | 6.52 |
| Italy | ITA | 45 | 830.515 | 6,949,250 | 12.0 |
| Netherlands | NLD | 60 | 175.729 | 1,003,000 | 17.5 |
| Japan | JPN | 80 | 1,949.767 | 4,023,000 | 48.5 |
| China | CHN | 140 | 164,021.471 | 108,465,620 | 151 |
| Ethiopia | ETH | 150 | 32,486.962 | 16,399,970 | 198 |
| Kenya | KEN | 200 | 10,562.04 | 6,687,840 | 158 |
| Nigeria | NGA | 220 | 37,467.316 | 37,184,030 | 101 |
| Pakistan | PAK | 500 | 28,740.83 | 30,690,000 | 93.6 |
| Nepal | NPL | 600 | 1,753.508 | 1,803,800 | 97.2 |
| Vietnam | VNM | 600 | 14,436.68 | 6,728,480 | 215 |
| Bangladesh | BGD | 900 | 31,737.226 | 7,877,000 | 403 |
| Greece | GRC | new | 451.176 | 1,834,520 | 24.6 |
| Thailand | THA | new | 11,795.543 | 15,728,810 | 75.0 |
| South Korea | KOR | new | 1,506.353 | 1,302,000 | 116 |
| Ecuador | ECU | new | 2,781.914 | 929,403.8 | 299 |
| Singapore | SGP | new | 3.397 | 560 | 607 |

## Rebuild

This job uses the existing chart and its standard text presentation.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension agricultural-density
node scripts/build_status.cjs
```

## Verification

- Node passed 285 tests. Python ran 189 tests with one skip and existing neuron-builder SQLite resource warnings.
- The dataset verifier passed with `--skip-determinism`. The scoped content audit found zero issues in 29 plaques. The status check, version check and `git diff --check` passed.
- Recomputed all 29 exported ratios from the two downloads and verified their row locators and source figures. Confirmed all 24 existing display IDs, five deprecated historical records, 29 verbatim plaque exports, and byte-identical copies of the frontend YAML and SQLite artifacts. Compared unrelated observations, content, sources, qualifiers, subjects, units and coverage bins to the base SQLite rows. The unrelated JSONL records and catalog, coverage and status entries also matched the base.

## Open questions

- A narrower crop-and-livestock numerator would track farming more closely. ILOSTAT's detailed 2024 ISIC division 01 table had rows for 16 of the 24 requested countries. Canada, South Africa, Japan, China, Ethiopia, Kenya, Pakistan and Nepal lacked that common-year row. The broader common series avoids mixing sector definitions across the chart. [Detailed ILOSTAT table](https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_EC2_NB_A&time=2024&sex=SEX_T)
- Employment estimates can differ from national surveys of farm households or people who grow food for their own use. Differences in survey coverage and national employment definitions deserve a closer look before interpreting small gaps between countries. Singapore's value is particularly sensitive to revisions of its 560 ha denominator. [ILO modelled estimates methodology](https://ilostat.ilo.org/databases/iloest/description/)
