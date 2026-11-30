# Angle draft

Promoted all 29 requested entries from Stub to Draft and added six examples between existing scale positions. Angle now has 35 display items, all Draft. All 29 previous display IDs and names are preserved. Each plaque explains the angle and its context. The raw manifest records source locators, conversions and any assumptions.

## Value changes

Values in the table are in radians.

| Item | Old | New | Basis and source |
| --- | ---: | ---: | --- |
| Moon angular diameter | 0.0091 | 0.009039572921009155 | Geocentric diameter from the 1,737.4 km mean radius and 384,400 km orbital semimajor axis, using the same reference geometry as the Visual Angle Full Moon. [NASA Moon Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html) |
| Sun angular diameter | 0.0093 | 0.009303574540491995 | Published apparent diameter of 1,919 arcseconds at one astronomical unit. [NASA Sun Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html) |
| Great Pyramid face angle | 0.9047786842338605 | 0.9052441053677256 | Petrie’s central estimate of 51° 52′ for the original casing, with a reported uncertainty of 2′. [Petrie’s survey, Outside of Great Pyramid](https://gizamedia.rc.fas.harvard.edu/images/MFA-images/Giza/GizaImage/full/library/petrie_gizeh.pdf) |

## Scale additions

| Item | Source value | Gap and source |
| --- | ---: | --- |
| M87* emission ring diameter | 42 ± 3 µas | Between microarcsecond and milliarcsecond. The diameter measures the bright emission ring reconstructed from 2017 observations. [Event Horizon Telescope Collaboration, Paper I](https://doi.org/10.3847/2041-8213/ab0ec7) |
| Proxima Centauri annual parallax | 768.7 ± 0.3 mas | Between Hubble’s pointing stability and one arcsecond. The measurement gives a nearby stellar distance. [Benedict et al., Hubble Fine Guidance Sensor observations](https://www.as.utexas.edu/astronomy/education/spring02/scalo/benedict3.pdf) |
| Annual aberration of starlight | 20.49552 arcsec | Between one arcsecond and one arcminute. The constant describes the scale of apparent stellar shifts driven by Earth’s orbital velocity. [Smith et al., astronomical reference constants](https://aa.usno.navy.mil/downloads/reports/Smithetal1989.pdf) |
| Moon horizontal parallax | 0.950715° | Between the solar disk and Jupiter’s axial tilt. Derived for an equatorial observer at the geometric horizon using the lunar semimajor axis and Earth’s equatorial radius. [NASA inputs](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html), [U.S. Naval Observatory moonrise geometry](https://aa.usno.navy.mil/faq/RST_defs) |
| Golden angle | 137.507764° | Between the 120° entries and a straight angle. The smaller golden-ratio division of a turn is a reference for leaf and floret arrangement. [Reick, phyllotaxis models](https://doi.org/10.1016/j.jtbi.2012.08.009) |
| Due west bearing | 270° | Between a straight angle and a full turn. The bearing uses the clockwise-from-true-north convention. [NOAA JetStream](https://www.noaa.gov/jetstream/appendix/weather-glossary-a) |

## Reference choices

- The 35° jetliner sweep now has a named representative, NASA’s Boeing 707-320B/C test aircraft. The 120° laptop opening is the illustrated service inspection position in the ASUS X421E repair manual. [NASA aircraft geometry, Figure 1](https://ntrs.nasa.gov/api/citations/19710008193/downloads/19710008193.pdf), [ASUS repair manual](https://dlcdnets.asus.com/pub/ASUS/nb/X421EA/X421E_Repair_Manual.pdf?model=S433EA)
- The 12° baseball launch remains an illustrative hit within MLB’s 10–25° line-drive band. The 34.3° DNA twist is the rounded per-step average from a measured 10.5-base-pair B-form helical repeat for alternating A–T DNA in solution. [MLB Statcast](https://www.mlb.com/glossary/statcast/launch-angle), [Rhodes and Klug](https://doi.org/10.1038/292378a0)
- The acuity entry uses the critical one-arcminute stroke or gap of the standard 20/20 distance test. The ramp uses the general 1:12 ADA running-slope maximum and describes the existing-site exception. [National Research Council](https://www.ncbi.nlm.nih.gov/books/NBK11509/?report=reader), [U.S. Department of Justice, §§ 405.2 and 405.6](https://www.ada.gov/law-and-regs/design-standards/2010-stds/)

## Rebuild and checks

Rebuilt Angle with `/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension angle` and regenerated completeness with `node scripts/build_status.cjs`. This draft contains no model or image changes.

- Node passed all 285 tests. Python ran 189 tests with one skip.
- Dataset verification with `--skip-determinism`, dimension status, cache versions and `git diff --check` passed. The Angle plaque audit found zero issues across 35 records.
- A scoped comparison verified all 35 values across raw JSON, display JSON, YAML and both SQLite copies. It also verified the 29 original display IDs, matching YAML copies, SQLite integrity and foreign keys, and exact preservation of the other dimensions’ observation, content, writer, coverage and status records.

## Open questions

- A selected Statcast record could anchor the 12° example to one documented hit. The current entry illustrates the low end of MLB’s line-drive band.
- Angle and Visual Angle both contain solar disk examples. Angle uses NASA’s tabulated value at one astronomical unit. Visual Angle independently uses the IAU nominal solar radius at the same distance and stores a rounded value.
