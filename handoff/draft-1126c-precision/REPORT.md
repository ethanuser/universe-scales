# Precision source and metric-validity pass

Drafted six of the remaining Precision records. Kept the five existing plaques unchanged: Quartz wristwatch monthly rate, Cesium fountain clock, Rubidium frequency standard, Eyeballing a crowd size, and Eyeballing the width of a room. Each new description is over 200 characters and cites a real source through the corresponding curated observation. No exports, status files, or other dimensions were changed.

## Updated observations

| Subject key | Old value | New value | Measurement interpretation | Old source URL | New source URL |
| --- | ---: | ---: | --- | --- | --- |
| `scenario:precision:tape-measure-on-a-2-m-board` | `5e-4` | `4.34e-4` | NIST permissible error of 0.79 mm on a 1.82 m trade tape, expressed relatively; not repeatability. | https://en.wikipedia.org/wiki/Tape_measure | [NIST](https://www.nist.gov/how-do-you-measure-it/how-do-you-ensure-tape-measure-accurate) |
| `scenario:precision:digital-multimeter-on-a-5-v-usb-rail` | `2e-3` | `7e-4` | Fluke 87V at 5.000 V on 6.000 V range: ±(0.05% of reading + 1 mV count), relative maximum error. | https://en.wikipedia.org/wiki/Multimeter | [Fluke 80 Series V datasheet](https://media.fluke.com/20f0604b-a7ca-41a7-92f9-b1060066a29e_original%20file.pdf) |
| `scenario:precision:micrometer-screw-gauge-on-a-10-mm-shaft` | `1e-5` | `1e-4` | Mitutoyo 293-230-32 specifies ±1 µm accuracy on a 10 mm reading; resolution is separately 1 µm. | https://en.wikipedia.org/wiki/Micrometer_(device) | [Mitutoyo Series 293](https://pim.mitutoyo.com/products/small-tool-instruments-and-data-management/micrometers/digimatic-micrometers/coolant-proof-micrometer/) |
| `scenario:precision:surveyor-total-station-distance-measurement` | `1e-5` | `1.15e-5` | Leica TS16 single-prism spec ±(1 mm + 1.5 ppm), evaluated at 100 m; accuracy limit, not repeatability. | https://en.wikipedia.org/wiki/Total_station | [Leica TS16 datasheet](https://leica-geosystems.com/-/media/files/leicageosystems/products/datasheets/leica_viva_ts16_ds.pdf?hash=3B00A9D1BFEC59E5CEAEF07AE2BD5EC3&sc_lang=en-us) |
| `scenario:precision:civilian-gps-on-a-100-km-trip` | `5e-5` | `3e-5` | USGS approximate 3 m horizontal accuracy for a commercial handheld with WAAS, divided by 100 km only as a scale comparison; not route error. | https://en.wikipedia.org/wiki/Global_Positioning_System | [USGS GPS overview](https://water.usgs.gov/usgs/osw/gps/index.html) |
| `scenario:precision:ligo-strain-sensitivity` | `1e-21` | `1e-21` | Kept the magnitude but relabeled it as detectable strain sensitivity, explicitly not strain error or accuracy. | https://en.wikipedia.org/wiki/LIGO | [LIGO Scientific Collaboration summary](https://ligo.org/science-summaries/s6cbcrangedoc/) |

## Remaining stubs and metric audit

The other 14 catalog entries remain stubs. Several do not support one generic precision value: pure guess and back-of-envelope are informal scenarios; forecast performance needs a specified forecast product, lead time, place, and verification statistic; consumer blood-pressure and household-scale claims need named products and test conditions; stopwatch resolution is not human timing accuracy; a speedometer needs a specific legal or manufacturer tolerance; machining tolerances depend on process, material, and drawing; survey GNSS needs a specified receiver, correction mode, baseline, and confidence definition; semiconductor overlay depends on process and metrology definition; a ppb concentration is not assay precision; and GPS satellite clocks and rubidium standards require timebase, averaging interval, and stability-versus-accuracy distinctions. No medical guidance was added.

The selected sources use `official_dataset`, the repository's existing first-party/measurement source class. No new source classes were introduced. No changes outside `dataset/raw/curated/precision.json`, `content/descriptions/precision/`, and this report.

## Follow-up

Survey-grade GNSS baseline, at its existing ID, changed from `1e-7` to `2.5e-7`.
The [Trimble R12i datasheet](https://trakkitgps.com/wp-content/uploads/2023/09/Trimble_R12i_Datasheet-English-USL.pdf)
states 3 mm + 0.1 ppm horizontal RMS in high-precision static mode. At a stipulated
20 km baseline, the allowance is 5 mm, or 2.5e-7 of the baseline. It is a horizontal
RMS specification, not a guaranteed error bound. Precision coverage is now 12/23.
