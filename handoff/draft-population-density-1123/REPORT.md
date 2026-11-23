# Population Density Draft pass

Promoted all 28 requested stubs to Draft and preserved all 28 display IDs and names. Updated 27 existing plotted values and confirmed Australia at 3.5 people/km². Added eight sourced benchmarks spanning the Arctic territories, national averages, and dense urban areas. Population Density now has 36 Draft entries out of 36 displayed.

The dimension introduction explains why the boundary and date matter. Each record gives the source geography, reference date, and table or indicator. Four older alternate estimates for Mongolia, Namibia, Germany, and Singapore remain in the dataset as deprecated, hidden records at their previous values. The displayed records retain their `:2` IDs.

## Value audit

Stored values are people per square kilometer. The source figures column gives either the reported density or the inputs to the calculation. The World Bank links return the specific observation year. Its methodology defines density as midyear population divided by land area, generally excluding inland water. [World Development Indicators methodology](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.POP.DNST)

| Entry | Previous | Draft | Source figure or inputs | Reference and locator |
| --- | ---: | ---: | --- | --- |
| Nunavut | New | 0.0201 | 36,858 people / 1,836,993.78 km² | 2021-05-11, [Statistics Canada, 2021 Census, table 98-10-0001-01, Nunavut](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000101) |
| Greenland | 0.03 | 0.0261 | 56,542 people / 2,166,086 km² | 2025-01-01, [Greenland in Figures 2025, Key Figures](https://stat.gl/publ/EN/GF/2025/pdf/Greenland%20in%20Figures%202025.pdf) |
| Falkland Islands | New | 0.304 | 3,662 people / 12,030.6 km² | 2021-10-10, [Falkland Islands Government, 2021 Census Report, Population change and historical perspective](https://www.gov.fk/policy/downloads/?catid=13&id=219%3Afalkland-islands-2021-census-report&task=download.send) |
| Mongolia | 2.2 | 2.26 | 2.26165292694361 | 2024-07-01, [World Development Indicators EN.POP.DNST, MNG, 2024](https://api.worldbank.org/v2/country/MNG/indicator/EN.POP.DNST?date=2024&format=json) |
| Australia | 3.5 | 3.5 | 3.5 | 2024-06-30, [Regional population 2023–24, Population density](https://www.abs.gov.au/statistics/people/population/regional-population/2023-24) |
| Namibia | 3.1 | 3.7 | 3.7 | 2023-09-24, [2023 Population and Housing Census Main Report, national and regional results](https://nsa.org.na/census/2023) |
| Iceland | 3.8 | 3.83 | 3.83324407418427 | 2024-07-01, [World Development Indicators EN.POP.DNST, ISL, 2024](https://api.worldbank.org/v2/country/ISL/indicator/EN.POP.DNST?date=2024&format=json) |
| Canada | 4.2 | 4.69 | 4.69492973932436 | 2024-07-01, [World Development Indicators EN.POP.DNST, CAN, 2024](https://api.worldbank.org/v2/country/CAN/indicator/EN.POP.DNST?date=2024&format=json) |
| Russia | 8.5 | 8.77 | 8.77271713092917 | 2024-07-01, [World Development Indicators EN.POP.DNST, RUS, 2024](https://api.worldbank.org/v2/country/RUS/indicator/EN.POP.DNST?date=2024&format=json) |
| Saudi Arabia | New | 16.4 | 16.421102577581 | 2024-07-01, [World Development Indicators EN.POP.DNST, SAU, 2024](https://api.worldbank.org/v2/country/SAU/indicator/EN.POP.DNST?date=2024&format=json) |
| United States | 36 | 37.2 | 37.1693654604249 | 2024-07-01, [World Development Indicators EN.POP.DNST, USA, 2024](https://api.worldbank.org/v2/country/USA/indicator/EN.POP.DNST?date=2024&format=json) |
| World (land area) | New | 62.1 | 62.1354378370614 | 2023-07-01, [World Development Indicators EN.POP.DNST, WLD, 2023](https://api.worldbank.org/v2/country/WLD/indicator/EN.POP.DNST?date=2023&format=json) |
| France | 119 | 107.6 | 107.6 | 2023-01-01, [Comparateur de territoires, Population, 2023, France entière](https://www.insee.fr/fr/statistiques/1405599?geo=FE-1+METRO-1) |
| Indonesia | New | 150 | 149.802588244483 | 2024-07-01, [World Development Indicators EN.POP.DNST, IDN, 2024](https://api.worldbank.org/v2/country/IDN/indicator/EN.POP.DNST?date=2024&format=json) |
| Germany | 233 | 239 | 239.008078871305 | 2024-07-01, [World Development Indicators EN.POP.DNST, DEU, 2024](https://api.worldbank.org/v2/country/DEU/indicator/EN.POP.DNST?date=2024&format=json) |
| United Kingdom | 280 | 286 | 286.367957673707 | 2024-07-01, [World Development Indicators EN.POP.DNST, GBR, 2024](https://api.worldbank.org/v2/country/GBR/indicator/EN.POP.DNST?date=2024&format=json) |
| Japan | 330 | 340 | 340.124474622771 | 2024-07-01, [World Development Indicators EN.POP.DNST, JPN, 2024](https://api.worldbank.org/v2/country/JPN/indicator/EN.POP.DNST?date=2024&format=json) |
| Belgium | 380 | 389 | 388.880581303604 | 2024-07-01, [World Development Indicators EN.POP.DNST, BEL, 2024](https://api.worldbank.org/v2/country/BEL/indicator/EN.POP.DNST?date=2024&format=json) |
| India | 470 | 488 | 488.006414322664 | 2024-07-01, [World Development Indicators EN.POP.DNST, IND, 2024](https://api.worldbank.org/v2/country/IND/indicator/EN.POP.DNST?date=2024&format=json) |
| South Korea | 520 | 530 | 530.236321721311 | 2024-07-01, [World Development Indicators EN.POP.DNST, KOR, 2024](https://api.worldbank.org/v2/country/KOR/indicator/EN.POP.DNST?date=2024&format=json) |
| Netherlands | 520 | 534 | 534.407038907039 | 2024-07-01, [World Development Indicators EN.POP.DNST, NLD, 2024](https://api.worldbank.org/v2/country/NLD/indicator/EN.POP.DNST?date=2024&format=json) |
| Taiwan | 670 | 646.46 | 646.46 | 2024-12-31, [2024 Statistical Yearbook of Interior, Population by Sex, Rate of Population Increase, Area and Population Density, End of 2010–2024](https://ws.moi.gov.tw/Download.ashx?icon=.pdf&n=MTEz5bm05YWn5pS%2F6YOo57Wx6KiI5bm05aCx6Zu75a2Q5pu4LnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDAwL3JlbGZpbGUvMC8yMjg5Ni85MWFjMDg2My1mNjM5LTQ1ZmQtODA1ZS1lZmZjNzViYWIxMzcucGRm) |
| Bangladesh | 1,300 | 1,333 | 1333.35149419989 | 2024-07-01, [World Development Indicators EN.POP.DNST, BGD, 2024](https://api.worldbank.org/v2/country/BGD/indicator/EN.POP.DNST?date=2024&format=json) |
| Vatican City | 1,800 | 2,000 | 882 people / 0.44 km² | 2024-12-31, [Vatican City State, Population, statistical data updated 31 December 2024](https://www.vaticanstate.va/en/state-and-government/general-informations/population.html) |
| Gibraltar | New | 5,600 | 37,936 people / 6.8 km² | 2022-11-14, [Census of Gibraltar 2022, section 8.1, usually resident population](https://www.gibraltar.gov.gi/uploads/statistics/2025/Census/Census%20of%20Gibraltar%202022%20-%20Report.pdf) |
| Hong Kong | 7,000 | 6,900 | 6,900 | 2024-07-01, [Hong Kong 2024: The Facts, Overall density and most densely populated District Council district](https://www.yearbook.gov.hk/2024/en/pdf/Facts.pdf) |
| Singapore | 8,360 | 8,207 | 8,207 | 2024-07-01, [SingStat, Indicators On Population, Annual, Population Density row, 2024 column](https://data.gov.sg/datasets/d_3d227e5d9fdec73f3bcadce671c333a6/view) |
| New York City | New | 11,314 | 29,303.2 people/mi² | 2020-04-01, [U.S. Census Bureau QuickFacts, Population per square mile, 2020](https://www.census.gov/quickfacts/fact/table/newyorkcitynewyork/POP060220) |
| Seoul | 16,000 | 15,900 | 9,597,372 people / 605.23 km² | 2024-12-31, [Seoul Metropolitan Government, Population, residents by year, 2024](https://world.seoul.go.kr/seoul-views/meaning-of-seoul/4-population/) |
| Monaco | 19,000 | 18,500 | 38,423 people / 2.08 km² | 2024-12-31, [Journal de Monaco, Ministerial Order 2025-190, official 2024 population](https://journaldemonaco.gouv.mc/Journaux/2025/Journal-8743/Arrete-Ministeriel-n-2025-190-du-11-avril-2025-relatif-a-la-publication-du-chiffre-officiel-de-la-population-de-la-Principaute-de-Monaco) |
| Paris | 21,000 | 19,959.9 | 19,959.9 | 2023-01-01, [INSEE Comparateur de territoires, Population, 2023, Commune de Paris (75056)](https://www.insee.fr/fr/statistiques/1405599?geo=COM-75056) |
| Macau | 21,000 | 20,600 | 20.6 thousand people/km² | 2024-12-31, [Macao Statistics and Census Service, Principal Indicators 2024](https://www.dsec.gov.mo/getAttachment/0ef056f3-129b-496f-9200-4941a1fd75ca/E_MN_PUB_2025_Y.aspx) |
| Mumbai | 21,000 | 28,400 | 12,442,373 people / 437.71 km² | 2011, [Final Regional Plan for Mumbai Metropolitan Region, 2016–2036, demographic tables, Greater Mumbai row](https://www.mmrda.maharashtra.gov.in/en/planning/regional-plan/final-rp-for-mmr) |
| Dhaka | 47,000 | 33,800 | 10,295,786 people / about 305 km² | 2022, [Bangladesh Population and Housing Census 2022, National Report Volume I, Table 3.2.6](https://file.portal.gov.bd/uploads/34bdd5b8-5c48-4624-a299-4a1b43862f9a/659/d2c/7e3/659d2c7e3f35e896330676.pdf) |
| Malé (main island) | New | 66,770 | 667.7 people/ha | 2022, [Maldives Statistical Yearbook 2024, Table 1.5, first row, Resident Population density](https://statisticsmaldives.gov.mv/yearbook/2024/wp-content/uploads/sites/11/2024/06/1.5.pdf) |
| Manila | 43,000 | 73,920 | 73,920 | 2020-05-01, [Philippine Statistics Authority, 2020 Census of Population and Housing Results, City of Manila, population density](https://rssoncr.psa.gov.ph/content/2020-census-population-and-housing-results-city-manila) |

## Source conventions

- Greenland includes the ice sheet in the plotted area. The plaque also compares the density calculated from the same population over ice-free land. [Statistics Greenland, Key Figures](https://stat.gl/publ/EN/GF/2025/pdf/Greenland%20in%20Figures%202025.pdf)
- France uses the INSEE 2023 census territory of metropolitan France and Guadeloupe, Martinique, French Guiana, and Réunion. INSEE's metropolitan result is 121.6 people/km². Its 68,094,280 census population excludes Mayotte. [INSEE reference populations](https://www.insee.fr/fr/statistiques/8682718)
- Vatican City uses the Vatican State's own figure of 0.44 km². Different published area conventions explain why 882 residents can produce different densities. [Vatican City State geography](https://www.vaticanstate.va/en/state-and-government/general-informations/geography.html)
- Hong Kong uses the government's published midyear density. The government's definition excludes the marine population and reservoir areas. Macau and Singapore also use their statistical offices' published densities. [Hong Kong Department of Health, density footnote](https://www.dh.gov.hk/english/statistics/statistics_hs/files/2025.pdf)
- Seoul uses registered population including registered foreigners and the municipality's area. Monaco uses 38,423 residents and the published rounded area of 208 hectares. [Seoul Metropolitan Government, city area](https://english.seoul.go.kr/policy/smart-city/spatial-data/) [Italian Trade Agency, Monaco profile using Monaco en Chiffres](https://www.ice.it/it/sites/default/files/inline-files/Scheda%20Principato_di_Monaco_2024%20FT%20agg%20CE%203T%202025%20e%20PIL.docx.pdf)
- Mumbai uses Greater Mumbai's municipal footprint and its 2011 census count. Manila uses the Philippine Statistics Authority's 2020 density for the City of Manila on 24.98 km² of land. The same census reports 21,765 people/km² for the surrounding National Capital Region. [Mumbai municipal city profile, section 2.1](https://dm.mcgm.gov.in/assets/pdf/city_profile.pdf) [PSA National Capital Region census release](https://rssoncr.psa.gov.ph/content/RSSO/highlights-national-capital-region-ncr-population-2020-census-population-and-housing-2020)
- Dhaka combines two city corporations. The census reports 5,990,723 people in Dhaka North and 4,305,063 in Dhaka South. The municipal climate plan gives their combined jurisdiction as about 305 km², so the chart figure is approximate. [Dhaka South City Corporation Climate Action Plan](https://adbprojectb.s3.amazonaws.com/strategies_plan/DhakaSouthCityCorporationClimateActionPlan_8RwxkBo.pdf)
- The Falkland Islands uses the usually resident count and JNCC's mapped land area. Gibraltar combines its 2022 usually resident census count with the statistics office's rounded 6.8 km² area. [JNCC overseas territory land areas](https://hub.jncc.gov.uk/our-work/uk-overseas-territory-protected-area-statistics/) [Gibraltar Statistics Office key indicators](https://www.gibraltar.gov.gi/statistics/key-indicators)

## Rebuild and checks

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension population-density
node scripts/build_status.cjs
```

- Node suite passed all 285 tests. Python ran 189 tests with one existing skip.
- The dataset verifier passed with `--skip-determinism`. The scoped content audit checked 36 displayed plaques and found zero issues.
- Dimension status, asset reference versions, and `git diff --check` passed.
- Compared the source arithmetic, display IDs, YAML copies, JSON rows, and SQLite contents with the raw inputs and Git baseline.
- No images or models changed.

## Open questions

- The chart combines dated snapshots from different statistical programs. A synchronized international ranking would need a separate boundary and population harmonization project. Mumbai's 2011 census benchmark and Manila's 2020 density are the dated cases to revisit once comparable newer population and area figures are published together.
- Several official sites returned access errors to direct script requests. Their figures were checked through indexed official publications or alternate government endpoints. The WDI sources use the official API with the reference year pinned.
