# Event Rate Draft pass

Promoted all 23 requested entries to Draft and added seven sourced benchmarks between the original examples. Counts per Unit Time now has 30 Draft entries across 15 of its 24 coverage bins. The existing item names and IDs are preserved. The introduction and observation metadata distinguish a repeating cycle, a count averaged over time, and an equipment benchmark under specified conditions.

## Value changes

All plotted values are in events per second. The event being counted is specified per observation. Long decimals below are shown rounded for readability.

| Entry | Previous | Updated | Basis and source |
| --- | ---: | ---: | --- |
| Halley comet returns | 4.21112775349e-10 | 4.16948523869e-10 | One perihelion per approximately 76 Julian years. NASA reports that actual intervals vary. [NASA Science, 1P/Halley, Orbit](https://science.nasa.gov/solar-system/comets/1p-halley/) |
| US presidential election | 7.92744799594e-9 | 7.92218462670e-9 | One federal general election day per four mean Gregorian calendar years of 365.2425 days. [3 U.S.C. § 21(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title3/html/USCODE-2024-title3-chap1-sec21.htm), [USNO leap-year rule](https://aa.usno.navy.mil/faq/leap_years) |
| Birthday | 3.17097919838e-8 | 3.16887385068e-8 | One birthday observance per person per mean Gregorian calendar year, allowing a substitute observance in common years for February 29 births. [USNO leap-year rule](https://aa.usno.navy.mil/faq/leap_years) |
| World deaths | 1.9 | 1.95495966515 | 61,651,608 deaths in calendar 2023 divided by 365 days. Read the World row, time 2023, field `Deaths`, in thousands. [UN World Population Prospects 2024 CSV](https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz) |
| Conversational speech | 2.5 | 3.26666666667 | 196 words/min across both speakers and the elapsed time of 2,438 English telephone conversations. [Yuan, Liberman and Cieri, section 2](https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.pdf) |
| World births | 4.3 | 4.18918899036 | 132,110,264 live births in calendar 2023 divided by 365 days. Read the same World row, field `Births`, in thousands. [UN World Population Prospects 2024 CSV](https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz) |
| Lightning strikes on Earth | 50 | 44 | 44 ± 5 flashes/s globally over five years of satellite observations. This estimate includes cloud lightning. [Christian et al., abstract](https://doi.org/10.1029/2002JD002347) |
| Hummingbird wingbeat | 70 | 64 | The highest ordinary hovering rate recorded for a female Calliope hummingbird in the study. Faster wingbeats accompanied trills in some observations. [Hunter and Picman, wing trills and wingbeat frequencies](https://doi.org/10.1093/condor/107.3.570) |
| YouTube uploads | 8.3 | 231.481481481 | The company reported more than 20 million uploads/day in April 2025. The plotted point uses that threshold and counts videos. The old point counted hours of footage. [YouTube anniversary announcement](https://blog.youtube/news-and-events/happy-birthday-youtube-20/) |
| Neuron upper-end firing rate | 1000 | 338.1 | Study mean of the maximum train-average firing rates for human fast-spiking cortical neurons during 500 ms stimulation in tissue slices. [Wang et al., Figure 2](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2016.00239/full) |
| SSD random IOPS | 1,000,000 | 1,200,000 | Manufacturer's maximum for 4 KB random reads with queue depth 32 on a 1 TB Samsung 990 PRO. [Samsung specifications, Performance](https://www.samsung.com/uk/memory-storage/nvme-ssd/990-pro-1tb-nvme-pcie-gen-4-mz-v9p1t0bw/) |
| Human genome sequencing on one instrument | 100,000,000 | 107,000,000 | One NovaSeq X Plus dual-cell run. Doubled the midpoint of the specified 8–10.5 trillion bases per 25B cell and divided by the approximately 48-hour run time. The result counts reported bases, including repeated coverage. [Illumina output and run-time tables, 25B, 2 × 150 bp](https://assets.illumina.com/systems/sequencing-platforms/novaseq-x-plus/specifications.html) |
| Bitcoin network hash attempts | 1e20 | 9.29e20 | Arithmetic mean of 365 daily UTC estimates for calendar 2025, 929,217,281.91 TH/s. Coin Metrics estimates the network rate from block counts and difficulty. [Coin Metrics API rows](https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc&metrics=HashRate&frequency=1d&start_time=2025-01-01&end_time=2025-12-31&page_size=1000), [Coin Metrics metric definition](https://github.com/coinmetrics/product-docs/blob/master/docs/network-data/network-data-overview/mining/hash-rate.md#hashrate) |

## Values retained after sourcing

| Entry | Events/s | Basis and source |
| --- | ---: | --- |
| Resting breathing | 0.2 | 12 breaths/min, the low endpoint of the cited healthy adult resting range. [MedlinePlus vital signs](https://medlineplus.gov/ency/article/002341.htm) |
| Resting heartbeat | 1 | 60 beats/min, the low endpoint of the cited healthy adult resting range. [MedlinePlus vital signs](https://medlineplus.gov/ency/article/002341.htm) |
| Walking cadence | 2 | 120 steps/min, a rounded treadmill-study threshold associated with 5 metabolic equivalents in adults aged 41–60. [CADENCE-Adults, Results and Table 3](https://doi.org/10.1186/s12966-020-01045-z) |
| Clapping rapidly | 4 | Approximate peak near 4 Hz in the distribution of fast individual clapping, modeled on the initial phase of applause. [Néda et al., controlled clapping experiments](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.61.6987), [authors’ plotted results](https://hal.elte.hu/~vicsek/other_complex_systems/rhythmic_applause/clap.pdf) |
| Typing at 60 wpm | 5 | Scenario at 60 wpm, using five output characters per standardized word. [Wobbrock and Myers, Equation 4](https://faculty.washington.edu/wobbrock/pubs/assets-06.pdf) |
| Camera frame rate | 24 | Standard rate for the specified 35-mm film format. [SMPTE 418M-2005](https://pub.smpte.org/pub/st418/st0418-2005_stable2015.pdf) |
| High-refresh display | 144 | ASUS VG248QE quoted refresh rate. [ASUS product page](https://www.asus.com/nz/displays-desktops/monitors/gaming/vg248qe/) |
| Honeybee wingbeat | 230 | Western honeybee mean for four hovering recordings in air. [Altshuler et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1312389/) |
| LHC bunch crossings | 4e7 | Nominal frequency in a closely spaced train with 25 ns slots. Empty slots reduce the actual average crossing rate, and a filled crossing can contain many proton interactions. [ATLAS design rate](https://atlas-public.web.cern.ch/updates/blog/needle-haystack), [ATLAS Run 2 analysis](https://arxiv.org/abs/2407.10819) |
| CPU clock at 3 GHz | 3e9 | Performance-core base frequency for one Intel Core i5-12500 core. [Intel CPU specifications](https://www.intel.com/content/www/us/en/products/sku/96144/intel-core-i512500-processor-18m-cache-up-to-4-60-ghz/specifications.html) |

## Gap benchmarks

| Added entry | Events/s | Basis and source |
| --- | ---: | --- |
| Full moons | 3.91935090562e-7 | Reciprocal of the 29.530589-day mean phase cycle. [NASA GSFC synodic month](https://eclipse.gsfc.nasa.gov/SEpanorama.html) |
| Principal lunar tide | 2.23653605296e-5 | Reciprocal of the 12.42-hour M2 tidal component period. [NOAA CO-OPS, Table 1](https://tidesandcurrents.noaa.gov/publications/tidal_datums_and_their_applications) |
| International Space Station orbits | 1.85185185185e-4 | Reciprocal of the approximately 90-minute orbital period. [NASA Spot the Station FAQ](https://www.nasa.gov/missions/station/spot-the-station-frequently-asked-questions/) |
| Cape Lookout Lighthouse flashes | 0.0666666666667 | One apparent flash every 15 seconds for the documented rotating-beacon pattern. [National Park Service lighthouse history](https://www.nps.gov/calo/learn/historyculture/1859lh.htm) |
| Broadcast audio samples | 48,000 | Recommended digital audio sampling frequency per channel for television. [EBU R83-1996, section 1](https://tech.ebu.ch/docs/r/r083.pdf) |
| 800-gigabit Ethernet bits | 8e11 | Nominal media access control rate in one direction. [IEEE 802.3df-2024](https://standards.ieee.org/ieee/802.3df/11107/) |
| Photons from a red helium-neon laser | 2.54847117115e15 | Nominal 0.8 mW at 632.8 nm divided by the energy per photon, hc/λ. [Thorlabs HNL008L-EC](https://www.thorlabs.com/catalogpages/obsolete/2017/HNL008L-EC.pdf), [NIST optical radiation measurements](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote910-4.pdf) |

## Rebuild and checks

The job covered data and prose. The seven new benchmarks have no images or models. Rebuild from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension event-rate
node scripts/build_status.cjs
```

- Node suite passed all 285 tests.
- Python suite ran 189 tests, with one existing skip.
- Dataset verifier passed with `--skip-determinism`.
- The Event Rate description audit found zero issues across 30 observations.
- Status and version checks passed. The asset verifier passed for 283 GLBs and 293 exact-name matches.
- Model Lab's browser audit could not start. The sandbox denied Chromium's Mach port registration, as documented in `AGENTS.md`.
- The scope check confirmed that the 23 original item IDs and names carry forward, all 30 descriptions and web sources reach the frontend, and other dimensions have identical rows in the shared JSONL exports.

## Open questions

- The existing Lightning strikes on Earth label supports old links and image lookup. Its plaque and metadata use the study's global flash count. If the label becomes Lightning flashes on Earth, preserve the existing deep link and image match during the rename.
- YouTube and Bitcoin are dated historical points. Future refreshes can use the same definitions and update the observation dates and measurement windows.
