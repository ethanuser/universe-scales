# Physiological Density: 2023 country batch

Drafted all 20 existing displayed countries on the same definition and year. Five
legacy duplicates remain in the raw file off display, in their original order, so the
canonical observations retain their established :2 IDs. None was deleted.

The two inputs are the World Bank WDI API's fixed 2023 slice: [population
(SP.POP.TOTL)](https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?date=2023&format=json&per_page=400)
and [FAO-sourced arable land
(AG.LND.ARBL.HA)](https://api.worldbank.org/v2/country/all/indicator/AG.LND.ARBL.HA?date=2023&format=json&per_page=400).
Both API payloads reported source 2 and last update 2026-11-11. Direct API checks
replaced the preliminary indicator-page estimates, which differed for several countries.
The raw qualifiers retain the exact population and area returned by the API.

Formula: people/km² arable = 100 × population in persons / arable area in hectares,
rounded to the nearest whole person per km². The [WDI definition](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/AG.LND.ARBL.HA)
includes temporary crops, temporary meadows, gardens and temporarily fallow land,
and excludes permanent pasture and permanent crops. Arable land is not total
agricultural land, total territory, local settlement density, or food-production capacity.

| Country | 2023 people | 2023 arable hectares | Previously displayed | Updated people/km² arable |
| --- | ---: | ---: | ---: | ---: |
| Australia | 26659922 | 31265000 | 50 | 85 |
| Bangladesh | 171466990 | 7958992 | 5000 | 2154 |
| Brazil | 211140729 | 55642000 | 140 | 379 |
| Canada | 40049088 | 38151000 | 60 | 105 |
| China | 1410710000 | 108845565 | 900 | 1296 |
| Egypt | 114535772 | 3163000 | 3500 | 3621 |
| France | 68372286 | 16923894 | 300 | 404 |
| Germany | 83287273 | 11681000 | 550 | 713 |
| India | 1438069596 | 154154699 | 720 | 933 |
| Ireland | 5311538 | 439000 | 650 | 1210 |
| Japan | 124516650 | 4044000 | 1000 | 3079 |
| Kenya | 55339003 | 6687840 | 850 | 827 |
| Netherlands | 17877117 | 1009000 | 1900 | 1772 |
| Pakistan | 247504495 | 30260000 | 2600 | 818 |
| Russia | 143826130 | 121649000 | 230 | 118 |
| Rwanda | 13954471 | 1121000 | 2500 | 1245 |
| Saudi Arabia | 33702731 | 3865210 | 1400 | 872 |
| United Kingdom | 68526000 | 6043691.6 | 1000 | 1134 |
| United States | 336755052 | 151563530 | 180 | 222 |
| Vietnam | 100352192 | 6728480 | 1700 | 1491 |

The plaques are drafts, not owner reviews. All countries in scope had a value for both
series; no substituted land definition or other observation year was used.
