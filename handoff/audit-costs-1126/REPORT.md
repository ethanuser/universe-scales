# Costs rigor audit

Rewrote all 48 Costs plaques and replaced their Wikipedia measurement links with primary records from the seller, agency, survey publisher, or research team that produced each figure. Updated 46 values and four currency factors. Mansion and Estimated Earth Value retain their prior amounts with a specific sale and a specific model estimate as evidence. All display names and IDs carry forward.

The [curated observations](../../dataset/raw/curated/costs.json) record the reference period, scope, source figure, and locator. They include the calculation for values reported per grain, clip, gigabyte or semester, and for historical purchasing power and wealth aggregates. The [plaques](../../content/descriptions/costs/) put the price or estimate in context. The [legacy Costs YAML](../../dataset/raw/legacy_yaml/costs.yaml) holds the dimension and currency definitions.

- Posted and promoted prices now identify a product, seller, fare or effective date. Survey benchmarks specify the population. The fare is a JetBlue introductory round trip, the house is the U.S. median **new** single-family sale, and the tuition point is half the surveyed academic-year sticker price including fees.
- The bridge value covers the Rourke replacement design-build contract. The airport value covers Denver's Great Hall terminal renovation. The station value covers cumulative NASA investment, including Space Station Freedom, through FY 2022.
- Both GDP entries use the same 2024 current-dollar table. The net and gross household assets and wealth-share entries all use the end-of-2022 UBS and Credit Suisse estimates. The top 1% and bottom 99% sum to the net total at catalog precision.
- The Zimbabwe example is the per-note price of a 100-note bundle a researcher bought on the street in Harare in 2009. The Rockefeller estimate uses a U.S. consumer-price adjustment on a historical estimate from the University of Chicago Library, which is the secondary source for the original fortune. The ecosystem-services estimate preserves the paper's 2007 dollar basis.

## Value ledger

Dollar amounts are in USD on the named source basis. For undated retail listings, the date records when the listing was consulted. The two repeated values record amounts that the audit substantiated.

| Item | Previous USD | Audited USD | Source figure, definition and period |
| --- | ---: | ---: | --- |
| Grain of Rice | 0.0001 | 0.000026 | 2026-11-26. 11.57 USD per 20 lb. Reference milled kernel mass 20.0 mg. Multiply $11.57 by 0.0200 g and divide by 9,071.8474 g (20 lb). Rounded to two significant figures. The measured Pirogue kernel supplies a representative mass for a different retail variety. [Walmart](https://www.walmart.com/product/10315883), [supporting source](https://www.ars.usda.gov/ARSUserFiles/30421000/HardWinterWheatRegionalNurseryProgram/Cultivarsandgermplasm/partial%20waxy%20germplasm.pdf) |
| Paper Clip | 0.01 | 0.01529 | 2026-11-26. 15.29 USD per 1,000 clips. Divide the posted pack price by 1,000. [Staples](https://www.staples.com/acco-paper-clips-1-smooth-1000-pk/product_ACC72380) |
| Stamp | 0.55 | 0.82 | 2026-07-12. 82 cents per first ounce. Divide cents by 100. [USPS](https://about.usps.com/who/profile/history/domestic-letter-rates-since-1863.htm), [supporting source](https://pe.usps.com/cpim/ftp/manuals/dmm300/full/mailingStandards.pdf) |
| Cup of Coffee | 3 | 3.79 | 2026-10. 3.79 USD per regular hot coffee. [Toast](https://pos.toasttab.com/blog/data/coffee-prices) |
| Sandwich | 8 | 6.99 | 2025-05. 6.99 USD per qualifying sub. [Subway](https://newsroom.subway.com/2025-04-30-Subway-R-Makes-Mealtime-Easy-with-the-Return-of-6-99-Any-Footlong) |
| Movie Ticket | 12 | 10.03 | 2024. 10.03 USD in admissions revenue per patron. [Cinemark](https://ir.cinemark.com/sec-filings/all-sec-filings/content/0000950170-25-022756/cnk-20241231.htm) |
| Book | 15 | 16 | 2026-11-26. 16.00 USD list price. [Penguin Random House](https://www.penguinrandomhouse.com/books/675830/the-great-gatsby-by-f-scott-fitzgerald/9780593311844/) |
| USB Cable | 10 | 19 | 2026-11-26. 19.00 USD per cable. [Apple](https://www.apple.com/shop/product/mw493am/a/60w-usb-c-charge-cable-1-m) |
| Headphones | 50 | 49 | 2024. 49.00 USD indicative U.S. price. [Audio-Technica](https://docs.audio-technica.com/all/Vol1.Auriculares-Pro_2024_mayo.pdf) |
| Smartphone | 800 | 799 | 2024-09. 799 USD starting price. [Apple](https://www.apple.com/newsroom/2024/09/apple-introduces-iphone-16-and-iphone-16-plus/) |
| Laptop | 1,200 | 999 | 2025-03. 999 USD starting price. [Apple](https://www.apple.com/newsroom/2025/03/apple-introduces-the-new-macbook-air-with-the-m4-chip-and-a-sky-blue-color/) |
| Bicycle | 300 | 299.99 | 2026-11-26. 299.99 USD listed sale price. [Retrospec](https://retrospec.com/collections/hybrid-bikes/products/barron-comfort-hybrid-bike-7-speed?variant=43711644631212) |
| Motorcycle | 8,000 | 8,599 | 2025-11. 8,599 USD MSRP. [Yamaha](https://yamaha-motor.com/articles/yamaha-announces-thrilling-new-yzf-r7-and-all-new-adventure-ready-wr125r-dual-sport) |
| Car | 25,000 | 24,250 | 2025-01-03. 24,250 USD base MSRP. 25,400 USD with destination. [Honda](https://hondanews.com/en-US/honda-automobiles/releases/release-d73d9911716c8277bb60a27897015f1e-2025-honda-civic-sedan-pricing-and-epa-ratings-2025) |
| Luxury Car | 100,000 | 102,800 | 2025. 102,800 USD MSRP. [Porsche](https://newsroom.porsche.com/dam/jcr%3A6e513c19-3b43-4ef5-baa4-71add9ba1d27/2025_Panamera_TechSpecs.pdf) |
| Apartment (Monthly) | 1,500 | 1,487 | 2024. 1,487 USD per month. [U.S. Census Bureau](https://www.census.gov/newsroom/press-releases/2025/acs-1-year-estimates.html) |
| House | 300,000 | 420,300 | 2024. 420,300 USD median sale price. [U.S. Census Bureau](https://www.census.gov/construction/nrs/pdf/quarterly_sales.pdf), [supporting source](https://www.census.gov/construction/soc/about.html) |
| Mansion | 5,000,000 | 5,000,000 | Sale date unspecified. 5,000,000 USD reported sale price. [Sotheby's International Realty](https://www.sothebysrealty.com/eng/sold/pacific-palisades-ca-usa/38-pg) |
| Small Business | 50,000 | 80,000 | 2004. About 80,000 USD per new firm on average. [Kauffman Foundation](https://www.kauffman.org/reports/kauffman-firm-survey-series/an-overview-of-the-kauffman-firm-survey-20042008/) |
| Restaurant | 200,000 | 1,500,000 | 2024. About 1.5 million USD gross per new restaurant and 1.3 million USD after reimbursements. [Chipotle](https://www.sec.gov/Archives/edgar/data/1058090/000105809025000014/cmg-20241231.htm) |
| Office Building | 10,000,000 | 238,000,000 | 2021. 238 million USD construction cost. [Glumac](https://glumac.com/project/clifford-l-allenby-building/), [supporting source](https://www.dgs.ca.gov/Press-Releases/Page-Content/News-List-Folder/First-New-State-Building-in-Sacramento) |
| Bridge | 100,000,000 | 303,000,000 | 2025. 303 million USD design-build contract. [MassDOT](https://www.mass.gov/news/massdot-breaks-ground-on-rourke-bridge-replacement-project) |
| Airport | 1,000,000,000 | 2,100,000,000 | 2023-04. About 2.1 billion USD including related earlier costs of about 245 million USD. [Denver Auditor](https://cdn.flydenver.com/app/uploads/2023/09/14085148/greathallconstruction_Auditapril2023-1.pdf) |
| Space Station | 150,000,000,000 | 118,000,000,000 | 2022. Approximately 118 billion USD through FY 2022. [NASA OIG](https://oig.nasa.gov/wp-content/uploads/2024/09/ig-24-020.pdf) |
| US Military Budget (Annual) | 700,000,000,000 | 874,000,000,000 | 2024. 874.0 billion USD in national-defense outlays. [Council of Economic Advisers](https://www.govinfo.gov/content/pkg/ECONI-2024-10/pdf/ECONI-2024-10-Pg33.pdf) |
| US GDP (Annual) | 21,000,000,000,000 | 28,750,956,000,000 | 2024. 28,750,956 million USD. [World Bank](https://datacatalogfiles.worldbank.org/ddh-published/0038130/DR0046441/GDP.pdf) |
| Global GDP (Annual) | 84,000,000,000,000 | 110,982,661,000,000 | 2024. 110,982,661 million USD. [World Bank](https://datacatalogfiles.worldbank.org/ddh-published/0038130/DR0046441/GDP.pdf) |
| Electricity (per kWh) | 0.15 | 0.1648 | 2024. 16.48 cents per kWh. Divide cents by 100. [U.S. EIA](https://www.eia.gov/electricity/Annual/table.php?t=epa_02_04.html) |
| Cloud VM (per hour) | 0.1 | 0.0832 | 2026-11-26. 0.0832 USD per instance-hour. [Amazon Web Services](https://docs.aws.amazon.com/prescriptive-guidance/latest/optimize-costs-microsoft-workloads/right-size-selection.html), [supporting source](https://aws.amazon.com/ec2/pricing/on-demand/) |
| SSD Storage (per GB) | 0.05 | 0.12999 | 2021-01. 129.99 USD per 1 TB drive. Divide $129.99 by 1,000 decimal GB. [Samsung](https://news.samsung.com/us/storage-memory-sata-ssd-870-evo/) |
| Open Access Article Fee | 3,000 | 2,477 | 2026-11-26. 2,477 USD per standard research article. [PLOS](https://plos.org/fees/) |
| Flight Ticket Transatlantic | 700 | 599 | 2021-05-19. 599 USD starting round-trip Core fare. [JetBlue](https://news.jetblue.com/latest-news/press-release-details/2021/JetBlue-Set-to-Bring-Transatlantic-Travelers-Low-Fares-New-Choices-and-Incredible-Service-as-It-Lands-at-Both-London-Heathrow-and-London-Gatwick-05-19-2021/default.aspx) |
| Violin (Student High End) | 8,000 | 5,200 | 2026-11-26. 5,200 USD listed outfit price. [Shar Music](https://www.sharmusic.com/products/ming-jiang-zhu-artist-outfit) |
| University Tuition (Semester) | 6,000 | 5,805 | 2024–25. 11,610 USD for the academic year. Divide by two for a semester equivalent. Individual schools can bill on different schedules. [College Board](https://research.collegeboard.org/media/pdf/Trends-in-College-Pricing-and-Student-Aid-2024-ADA.pdf) |
| Dental Crown | 1,200 | 825 | 2025-11-01. 825 USD per porcelain or ceramic crown. [Delta Dental](https://www.du.edu/sites/default/files/2026-01/Patient%20Direct%20General%20Practice%20Dental%20Fee%20Schedule%20Effective%2011-01-2025.pdf) |
| Used Textbook | 80 | 6.19 | 2026-11-26. 6.19 USD listed price in Acceptable condition. [ThriftBooks](https://www.thriftbooks.com/w/biology_jane-b-reece_neil-a-campbell/246539/) |
| Transit Pass (Monthly) | 100 | 86 | 2025-07-01. 86 USD per month. [SFMTA](https://www.sfmta.com/notices/muni-fare-changes-effective-july-1-2025), [supporting source](https://www.sfmta.com/getting-around/muni/fares) |
| Mobile Plan (Monthly) | 60 | 65 | 2024. 65 USD per month with Auto Pay, plus taxes and fees. [Verizon](https://www.verizon.com/about/sites/default/files/Verizon-MyPlan-Comparison.pdf) |
| Concert Ticket | 120 | 135.92 | 2024. 135.92 USD average ticket price. [Pollstar](https://news.pollstar.com/2024/12/13/2024bizanalysis/) |
| Zimbabwe 100 trillion dollar note (peak street value) | 0.5 | 0.2 | 2009. 20 USD for a bundle of 100 notes of Z$100 trillion each. Divide US$20 by 100 notes. The exchange rate implied by this bundle is Z$500 trillion per US$1. The price is a single transaction for a bundle. [Jeremy Jones](https://doi.org/10.1080/03056240903083441), [supporting source](https://www.academia.edu/8667450/_Dollarisation_in_Zimbabwe_and_the_death_of_an_industry) |
| Global Real Estate Value | 300,000,000,000,000 | 393,300,000,000,000 | 2024-12-31. 393.3 trillion USD. [Savills Research](https://impacts.savills.com/market-trends/how-much-is-global-real-estate-worth.html) |
| Global Household Wealth (Net) | 500,000,000,000,000 | 454,400,000,000,000 | 2022-12-31. 454.4 trillion USD after household debts. [UBS and Credit Suisse](https://www.ubs.com/global/en/media/display-page-ndp/en-20230815-global-wealth-report-2023.html) |
| Wealth of Top 1 percent | 225,000,000,000,000 | 202,200,000,000,000 | 2022-12-31. 454.4 trillion USD total, 44.5% top share. 454.4 trillion × 0.445 = 202.208 trillion USD. Round to 0.1 trillion USD. [UBS and Credit Suisse](https://www.ubs.com/global/en/media/display-page-ndp/en-20230815-global-wealth-report-2023.html) |
| Wealth of Bottom 99 percent | 275,000,000,000,000 | 252,200,000,000,000 | 2022-12-31. 454.4 trillion USD total, 55.5% remaining share. 454.4 trillion × (1 − 0.445) = 252.192 trillion USD. Round to 0.1 trillion USD. [UBS and Credit Suisse](https://www.ubs.com/global/en/media/display-page-ndp/en-20230815-global-wealth-report-2023.html) |
| Richest Person (current) | 250,000,000,000 | 839,000,000,000 | 2026-03-01. 839 billion USD estimated net worth. [Forbes](https://www.forbes.com/sites/pr/2026/03/10/forbes-40th-annual-worlds-billionaires-list-elon-musk-is-worlds-richest-person-ever-recorded/) |
| Richest Person (historical, adjusted) | 400,000,000,000 | 28,500,000,000 | 1913. 900 million 1913 USD. Annual CPI-U 9.9 in 1913 and 313.689 in 2024. Multiply $900 million by 313.689 / 9.9 and round to $28.5 billion. [U.S. BLS and University of Chicago Library](https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202412.pdf), [supporting source](https://www.lib.uchicago.edu/ead/rlg/ICU.SPCL.ROCKEFELLER.pdf) |
| Total Assets of Everyone (gross) | 700,000,000,000,000 | 513,400,000,000,000 | 2022-12-31. 95,718 USD gross wealth per adult and 5,363,519 thousand adults worldwide. Multiply gross wealth per adult by 5,363,519,000 adults and round the result to 0.1 trillion USD. [UBS and Credit Suisse](https://rev01ution.red/wp-content/uploads/2023/09/global-wealth-report-2023-databook.pdf), [supporting source](https://www.ubs.com/global/en/media/display-page-ndp/en-20230815-global-wealth-report-2023.html) |
| Estimated Earth Value (annual ecosystem services) | 125,000,000,000,000 | 125,000,000,000,000 | 2011. 125 trillion 2007 USD per year. [Costanza et al.](https://doi.org/10.1016/j.gloenvcha.2014.04.002) |

## Currency factors

The chart multiplies USD by the factor. The exchange quotations are the December 31, 2025 observations in the January 5, 2026 release. The EUR and GBP reciprocals are rounded to six decimal places. [Federal Reserve H.10](https://www.federalreserve.gov/releases/h10/20260105/)

| Unit | Previous units per USD | Audited units per USD | Source quote and conversion |
| --- | ---: | ---: | --- |
| USD | 1 | 1 | 1 USD = 1 USD. |
| EUR | 0.85 | 0.852079 | 1 EUR = 1.1736 USD. Invert to get EUR per USD. |
| GBP | 0.73 | 0.74366 | 1 GBP = 1.3447 USD. Invert to get GBP per USD. |
| JPY | 110 | 156.8 | 1 USD = 156.8000 JPY. |
| CNY | 6.45 | 6.9931 | 1 USD = 6.9931 CNY. |

## Images

Replaced 48 item images and five currency images, plus their thumbnails. The earlier set included a vintage car, the wrong postage, unrelated currency imagery, two copies of the same wealth graphic, and files with incomplete reuse records. The new JPEGs use original pictograms and short labels tied to the price basis. The wealth-share rings show the two published shares at the same precision. The [CC0 credit manifest](../../images/credits/costs.json) records the benchmark source and hashes for both sizes. The 2D renderer reads the amounts from the curated catalog and the exchange factors from the unit definitions.

Run these commands from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension costs
node scripts/build_status.cjs
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_costs_images.py
```

## Checks

- Node test suite passed all 285 tests. Python ran 189 tests, with one existing skip.
- The Costs description audit passed for all 48 items. The corpus dataset verifier passed with `--skip-determinism`, using the scoped rebuild in place of a full rebuild.
- Both YAML routes agree with the dimension JSON and SQLite. A comparison against the base confirmed all 48 display IDs, the 46 amount changes, all five currency factors, and matching non-Costs records in the shared JSONL exports, observations, units, and coverage bins. SQLite integrity and foreign keys passed.
- Status, cache-busting version, and whitespace checks passed. The image builder's `--check` reproduced all 53 original and thumbnail pairs and their credit hashes. Pillow decoded every JPEG and the 53-card contact sheet was inspected at thumbnail size.

## Open questions

- Consider dated display labels for “Richest Person (current)” and “Zimbabwe 100 trillion dollar note (peak street value)” if the app gains a way to keep older name-based links. The plaques name the dated Forbes list and the particular Harare transaction.
- The Rockefeller figure uses consumer purchasing power. An alternative based on the fortune's share of U.S. output would measure economic weight and would need its own label and source series.
- The brokerage's public sales list gives the price of 515 Alma Real Drive. An exact closing date would require a dated transaction record. Retail listings can also change, so the ledger records the amounts observed at audit time.
