# Loudness description and value audit

The 30 requested observations now have museum-plaque descriptions and numeric source traces. Loudness displays 33 observations, 31 at Draft. The two existing observations outside the brief are Jet engine at 30 m and Rocket launch pad. All 32 existing display IDs and names are preserved.

The dimension introduction now explains how the scale handles averages, peaks and frequency weighting. The conversion uses the reported decibel level and a 1 pW/m² reference. A-weighted levels yield filtered intensity equivalents, while a pressure level approximates physical intensity for a travelling wave in air. A peak pressure and an averaged pressure describe different parts of exposure. Rainfall uses a directly measured A-weighted intensity level from a roof specimen. [ISO 1683](https://www.iso.org/standard/64648.html), [OSHA noise measurement](https://www.osha.gov/otm/section-3-health-hazards/chapter-5), [NPS sound metrics](https://www.nps.gov/subjects/sound/data.htm)

## Existing value changes

The decibel columns give plotted values. The W/m² columns give the corresponding stored values rounded for this report. Each source trace records the measurement or estimate behind its point.

| Item | Old dB | New dB | Old W/m² | New W/m² | Numeric basis |
| --- | ---: | ---: | ---: | ---: | --- |
| Anechoic chamber | −9 | −24.9 | 1.25892541e−13 | 3.23593657e−15 | Orfield Laboratories’ A-weighted ambient reading from November 2021. [Record measurement](https://www.guinnessworldrecords.com/world-records/quietest-place) |
| Quiet rural night | 10 | 11 | 1e−11 | 1.25892541e−11 | Across six Wyoming sagebrush sites, the mean nighttime median was 11 dBA after correcting for instrument self-noise. [Ambrose et al.](https://doi.org/10.21199/WB52.1.2) |
| Refrigerator hum at 1 m | 45 | 36.6 | 3.16227766e−8 | 4.57088190e−9 | Maximum across four sides at 1 m with the compressor running on its own. [Laboratory test, section 3.2](https://www.techscience.com/sv/v54n4/40618/html) |
| Quiet home at night | 40 | 41 | 1e−8 | 1.25892541e−8 | Geometric mean of equivalent nighttime indoor levels in the three control homes. [Boyle et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5378322/) |
| Rainfall | 50 | 52 | 1e−7 | 1.58489319e−7 | A-weighted sound intensity radiated by a double-glazed roof specimen under laboratory rain at 40 mm/h. [BRE, Table 1 and Figure 2](https://files.bregroup.com/bre-co-uk-file-library-copy/filelibrary/rpts/IP02_06_Rain_noise.pdf) |
| Busy restaurant | 65 | 73.9 | 3.16227766e−6 | 2.45470892e−5 | Mean of a field study covering levels from 66.7 to 82.6 dBA. [Restaurant noise study](https://doi.org/10.1260/0957-4565.46.8.11) |
| Subway platform at platform edge | 90 | 86 | 1e−3 | 3.98107171e−4 | Mean level during train arrivals in the New York City pilot survey, measured 1.5 ft from the platform edge. [Gershon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2438596/) |
| Motorcycle at 1 m | 100 | 90 | 1e−2 | 1e−3 | The 96 dBA stationary-exhaust comparison point at 0.5 m gives about 90 dBA at 1 m using ideal spherical spreading. Bike and exhaust design can shift the result. [INCE roundtable report, Figure 2-3](https://noisenewsinternational.net/documents/MotorCycleReport_Pre-Publication_2013.pdf) |
| Threshold of discomfort | 120 | 100 | 1 | 0.01 | Approximate 50% loudness-discomfort response for tones and speech in a controlled listening study. [Dirks and Kamm](https://pubs.asha.org/doi/10.1044/jshr.1904.613) |
| Nightclub dance floor | 110 | 101 | 0.1 | 0.0125892541 | Mean of six nights of dance-floor area measurements at one Tampa nightclub. [Fitzgerald, Table X](https://stacks.cdc.gov/view/cdc/248546/cdc_248546_DS1.pdf) |
| Jet takeoff at 100 m | 130 | 103 | 10 | 0.0199526231 | Interpolated Boeing 737-800 departure maximum of 102.7 dBA, rounded to 103. [EASA archive](https://www.easa.europa.eu/en/domains/environment/policy-support-and-research/aircraft-noise-and-performance-anp-data) |
| Chainsaw | 100 | 104 | 0.01 | 0.0251188643 | Equivalent pressure level at the operator’s ear for the Husqvarna 455 Rancher version in the 2020 manual. [Husqvarna technical data](https://www.husqvarna.com/hbd/tdrdownload/v2/pub000080145/doc000140070/OM/gKmdtqmUiKGNOMfMxMVjQzm_TNU) |
| Thunderclap | 120 | 110 | 1 | 0.1 | The strongest peak reported in the Sri Lankan field study was 6.24 Pa at about 3 km from the flash, or about 110 dB peak SPL. [Bodhika et al., section III.B](https://doi.org/10.1109/ICLP.2018.8503455) |
| Emergency siren at curbside | 130 | 110 | 10 | 0.1 | Outdoor equivalent A-weighted level from one emergency van at 10 m. [Górski, Table 2](https://doi.org/10.1080/10803548.2014.11077066) |
| Jet takeoff at 30 m | 140 | 114 | 100 | 0.251188643 | Short-range extrapolation of the same Boeing 737-800 departure curve gives 113.6 dBA, rounded to 114. [EASA archive](https://www.easa.europa.eu/en/domains/environment/policy-support-and-research/aircraft-noise-and-performance-anp-data) |
| Threshold of pain at the ear | 140 | 130 | 100 | 10 | Caltrans illustration within the European Commission committee’s approximate 120–140 dB SPL range. [Caltrans](https://dot.ca.gov/programs/maintenance/pavement/noise-levels), [European Commission](https://ec.europa.eu/health/scientific_committees/opinions_layman/en/hearing-loss-personal-music-player-mp3/l-3/2-sound-measurement-decibel.htm) |

Both takeoff estimates use the archive 2.3 file `ANP2.3_NPD_data.csv` and the `CF567B, LAmax, D, 23500.0` row for the Boeing 737-800 with CFM56-7B26 engines. The row gives 107.2 and 100.9 dBA at 200 and 400 ft. The calculation is `107.2 + (100.9 - 107.2) * log2(distance_m / 60.96)`. This reads the baseline curve at a slant distance and omits airport-specific geometry, directivity and weather adjustments. [EASA archive](https://www.easa.europa.eu/en/downloads/138164/en), [FAA AEDT 3e technical manual, section 4.2.2](https://aedt.faa.gov/Documents/AEDT3e_TechManual.pdf)

## Retained values and addition

- The 0 dB hearing point is the conventional near-threshold reference at 1 kHz. The 85 dBA hearing-damage guideline comes from NIOSH’s eight-hour occupational exposure recommendation. [OSHA](https://www.osha.gov/otm/section-3-health-hazards/chapter-5), [ISO 226](https://www.iso.org/standard/83117.html), [NIOSH](https://www.cdc.gov/niosh/noise/prevent/understand.html)
- Leaves at 10 dB, a whisper at 20 dB from 15 ft, a bedroom at 30 dB, and a power mower at 90 dB from 5 ft use the National Bureau of Standards comparison table. Library at 40 dBA, conversation at 60 dBA and vacuum at 70 dBA use NASA’s comparison table, with the latter two specified at 1 m. City traffic at 70 dB and a front-row rock concert at 110 dB use the Caltrans comparison table. Those references give illustrative values. [NBS, Table 1-1](https://www.govinfo.gov/content/pkg/GOVPUB-C13-e9b310cada1ceb2e6f601a49f5f48a78/pdf/GOVPUB-C13-e9b310cada1ceb2e6f601a49f5f48a78.pdf), [NASA, Table 3.1-1](https://www.nasa.gov/wp-content/uploads/2024/07/finalsite-wide-peis-epa-doc-only.pdf), [Caltrans](https://dot.ca.gov/programs/maintenance/pavement/noise-levels)
- Quiet office at 30 dBA is the measured background at the workstation. Busy street at 80 dBA marks the ten-minute level reached by 33 of the 116 high-traffic samples. The gunshot at 150 dB peak SPL is a rounded illustration from a study that measured a lower-end mean peak of 151.8 dB at the ear position. [Chalmers, Table 4.1](https://publications.lib.chalmers.se/records/fulltext/212702/212702.pdf), [McAlexander et al., Table 1](https://link.springer.com/article/10.1186/s12940-015-0006-y), [Meinke et al., Table 3](https://stacks.cdc.gov/view/cdc/199749/cdc_199749_DS1.pdf)
- Added Arrowhead Stadium crowd roar at 142.2 dBA, or approximately 165.958691 W/m² on the nominal comparison scale. It fills the interval between the 130 dB pain example and the 150 dB gunshot example. The certified record is from September 29, 2014. The public record gives the reading without the microphone position or meter time response. [Guinness World Records](https://www.guinnessworldrecords.com/world-records/loudest-crowd-roar-at-a-sports-stadium)

## Rebuild and checks

Only the Loudness dimension was rebuilt. This job is data and prose only.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension sound-intensity
node scripts/build_status.cjs
```

- The Node suite passed all 285 tests. The Python suite ran 185 tests with one existing skip.
- The dataset verifier passed with `--skip-determinism`. The scoped comparison verified all 32 prior display IDs and names, all 31 drafted conversions and source traces, both untouched stubs, matching frontend YAML and database copies, SQLite integrity and foreign keys, and parity for unrelated JSON and SQLite rows.
- `build_status.cjs --check`, `bump_versions.py --check` and `git diff --check` passed. The content audit accepted all 31 new plaques and reported the two existing short descriptions outside the job.

## Open questions

- An in-situ measurement for a named aircraft at 30 m and a directly measured motorcycle exhaust level at 1 m would make stronger examples. The present plaques label the extrapolations.
- A future display can surface level types next to the decibel numbers in the picker and chart. The current source traces and plaques state the weighting or time statistic where it is known.
- Jet engine at 30 m and Rocket launch pad still need their own source and description pass.
