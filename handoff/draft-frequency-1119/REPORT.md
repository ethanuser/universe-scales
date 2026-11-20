# Frequency drafting

The 30 requested items now have museum-plaque descriptions and web sources. Frequency displays 54 items, 34 of them Draft. The display target grew from 50 to 54 to accommodate four additions, and each of the 50 existing display IDs still resolves to the same named item.

The plaques are in `content/descriptions/frequency/`. Each observation in `dataset/raw/curated/frequency.json` records its numeric reference, the basis for any representative choice, and the conversion where applicable. The source trace in the exports carries those details alongside the prose.

## Value corrections

All values in this table are in hertz. Periods given in years were converted with the Julian year of 31,557,600 seconds. [U.S. Naval Observatory Astronomical Almanac glossary](https://aa.usno.navy.mil/faq/asa_glossary)

| Item | Previous | Rebuilt | Numeric basis |
| --- | ---: | ---: | --- |
| Inverse age of the universe | 2.285e-18 | 2.297e-18 | Reciprocal of 13.797 billion years from the baseline temperature, polarization and lensing fit. [Planck 2018 results VI, Table 2](https://doi.org/10.1051/0004-6361/201833910) |
| Solar cycle | 2.882e-9 | 2.881e-9 | Reciprocal of the nominal 11 years between sunspot maxima. The magnetic field returns to its original polarity after about 22 years. [NASA Solar Dynamics Observatory](https://sdo.gsfc.nasa.gov/mission/science/irradiance.php) |
| Semidiurnal tide | 2.237e-5 | 2.236e-5 | NOAA's M2 phase speed is 28.984104 degrees per hour, or one cycle in about 12.4206 hours. [NOAA harmonic constituents](https://tidesandcurrents.noaa.gov/harcon.html?id=9451853) |

## Representative values and definitions

- Earth's orbital frequency uses the 365.256-day sidereal period. The synodic month uses the 29.53059-day mean interval between lunar phases at J2000. [NASA Earth Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html), [Explanatory Supplement to the Astronomical Almanac](https://aa.usno.navy.mil/downloads/c15_usb_online.pdf)
- Resting breathing uses the midpoint of the cited adult range. Resting heartbeat uses 72 beats a minute as an example within the cited range. Walking uses the observed mean of 108 steps a minute in the 85-and-older female subgroup of a usual-pace study. [MedlinePlus vital signs](https://medlineplus.gov/ency/article/002341.htm), [American Heart Association heart rate reference](https://www.heart.org/en/health-topics/high-blood-pressure/the-facts-about-high-blood-pressure/all-about-heart-rate-pulse), [Hollman et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3104090/)
- The fan and washer are rated speeds for named products. The idle rate is an example for a warm 2009 Lexus ES350 with an accessory load. The dental drill is an example of an air-turbine handpiece. [Westinghouse Comet](https://www.westinghouselighting.eu/ceiling-fans/products/comet-132-cm-52-inch-reversible-five-blade-indoor-ceiling-fan-7801740.aspx), [Bosch WGA1220TIN specification](https://media3.bosch-home.com/Documents/specsheet/en-IN/WGA1220TIN.pdf), [NHTSA report, section 2.3.2](https://static.nhtsa.gov/odi/inv/2015/INFD-DP15005-62532.pdf), [NSK handpiece description](https://www.nsk.com/company/stories/2023/nsk-innovation-in-dental-handpiece-technology-reimagining-what-a-bearing-can-do/)
- The hummingbird point represents a male ruby-throated hummingbird. The honey bee point represents a hovering western honey bee. The mosquito point rounds the 514 Hz mean for tethered female yellow fever mosquitoes to 500 Hz. The conversation-pitch points round the 119 Hz and 211 Hz comparison means in Black et al. [Hunter and Picman](https://academic.oup.com/condor/article/107/3/570/5563604), [Altshuler et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1312389/), [Arthur et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3985972/), [Black et al., Table 4](https://sail.usc.edu/publications/files/1-s2.0-s0167639311001762-main.pdf)
- The first Schumann resonance uses the nominal 7.83 Hz reference. Field campaigns found a mean near 7.8 Hz and observed small shifts. [NASA NTRS presentation](https://ntrs.nasa.gov/api/citations/20160005340/downloads/20160005340.pdf), [Toledo-Redondo et al.](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2010JD014316)
- Concert A4 is the ISO 16 reference. Middle C, A5, E7 and C8 use values derived from it in twelve-tone equal temperament. [ISO 16](https://www.iso.org/standard/3601.html), [UNSW note frequencies](https://newt.phys.unsw.edu.au/jw/notes.html), [Yamaha 88-key range](https://usa.yamaha.com/musical-instruments/pianos/explore/musical-instrument-guide/piano/trivia/trivia007.html)

## Additions

| Item | Hertz | Source and gap |
| --- | ---: | --- |
| Earth orbit eccentricity cycle | 7.824e-14 | The 405,000-year cycle fills part of the span between the galactic year and sunspot cycle. [Kent et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004457/) |
| Five-minute solar oscillation | 0.003333 | The reciprocal of 300 seconds sits between the minute hand and resting breathing. [NASA Marshall helioseismology](https://solarscience.msfc.nasa.gov/Helioseismology.shtml) |
| Fisheries survey sonar | 200,000 | The 200 kHz channel of NOAA Ship Bell M. Shimada sits between bat echolocation and medical ultrasound. [NOAA Fisheries survey documentation](https://www.fisheries.noaa.gov/science-blog/acoustic-echosounders-essential-survey-equipment) |
| WWV shortwave time signal | 5,000,000 | NIST's 5 MHz radio carrier sits between medical ultrasound and proton NMR. [NIST Radio Station WWV](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv) |

## Rebuild and checks

The additions are data and prose entries. This job has no new image or 3D asset to generate.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension frequency
node scripts/build_status.cjs
```

- Node suite passed all 283 tests.
- Python suite ran 178 tests and passed with one existing skip.
- Dataset verifier passed with `--skip-determinism`. The scoped comparison checked all 54 display entries, the 34 sourced rates and plaques, all prior IDs, matching deployment and frontend YAML, and parity for unrelated JSON and SQLite rows.
- Completeness and cache-version checks passed. The description audit reports 20 short descriptions, all on existing stubs outside this batch. The 34 new plaques pass the audit.
- `git diff --check` passed.

## Open questions

- The remaining 20 display stubs still need review. Two useful definition decisions for that round are which population and test conditions to name for the upper limit of human hearing, and which probe or clinical application the 1 MHz ultrasound example will represent.
