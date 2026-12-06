# Precision Draft Pass

## Scope and method

Ran the project's `js/item-status.js` `itemLevel` function on the current
`exports/frontend/precision.yaml`: 23 items are displayed and all 23 were Stub.
The curated file has 25 rows; Pure guess and Back-of-envelope estimate are not
selected for display and were left untouched. Authored five plaques for displayed
items and left the other 18 displayed observations as stubs. No exports were
rebuilt. IDs/subject keys, names, row count, and display eligibility were preserved.

The two human-estimate examples are explicitly illustrative derived scenarios,
not empirical claims about typical human performance. Their assumptions are in
`source_basis` and `derivation_note`; the fractional quantity is explicitly
identified as assumed relative error, not measured uncertainty. The NIST source
linked for these plaques explains measurement uncertainty; it does not purport to
validate the illustrative inputs.

## Corrections and drafted benchmarks

- **Quartz wristwatch monthly rate:** changed `value_base` from `2e-5` to
  `5.787037037037037e-6`. The old input was 60 seconds/month. NIST cites a
  manufacturer's +/-15 seconds/month specification; divided by a stated 30-day
  month, that rate magnitude is 15 / 2,592,000. It is a manufacturer's rate
  specification, not a universal quartz-watch uncertainty. Source:
  https://tf.nist.gov/general/pdf/2276.pdf
- **Cesium fountain clock:** changed `value_base` from `1e-15` to `1.7e-15`,
  matching NIST's reported NIST-F1 fractional frequency uncertainty in 1999.
  The source, model, and historical scope are now explicit; this is not asserted
  as a generic current fountain-clock specification.
  Source: https://www.nist.gov/news-events/news/1999/12/nist-f1-cesium-fountain-clock
- **Rubidium frequency standard:** retained `1e-11`, but specified the quantity
  as typical fractional frequency stability (Allan deviation) at a 1-second
  averaging time, not absolute accuracy or general uncertainty.
  Source: https://www.nist.gov/pml/time-and-frequency-division/popular-links/time-frequency-z/time-and-frequency-z-re-ru
- **Eyeballing a crowd size, Eyeballing the width of a room:** retained values
  0.2 and 0.1 as transparent stipulated scenarios. They are now `derived`;
  assumptions and calculations are recorded in the curated facts. They make no
  population-level claim about crowd counting or visual length estimation.

## Deferred stubs

These remain in the dataset and display-eligible; no rows were dropped. Their
present numbers do not yet have evidence matching the named quantity and a
defined instrument, reading, timebase, study, or permissible error:

- **Weather forecast daily high temperature:** percentage error on Celsius is
  not physically meaningful; needs a named forecast-verification study and a
  temperature scale/metric such as absolute MAE.
- **Consumer blood pressure cuff:** needs a specified device and clinical
  validation result; standard acceptance tolerance is not interchangeable with
  fractional uncertainty of a single reading.
- **Analog bathroom scale; Digital bathroom scale on a 70 kg person; Kitchen
  scale measuring 500 g of flour:** graduations/resolution alone do not establish
  uncertainty or accuracy; need a specified scale and conditions.
- **Digital multimeter on a 5 V USB rail:** needs a model/range specification
  and reading conditions; display resolution is not accuracy.
- **Stopwatch timing a 100 m sprint:** display increment is not timing error;
  a defined instrument and start/stop or official timing method are required.
- **Tape measure on a 2 m board:** graduation is not measurement uncertainty;
  needs a named tape class/specification and use conditions.
- **Car speedometer at highway speed:** needs a defined regulation/test condition
  or measured vehicle result; a general percent claim is unsupported.
- **Machine-shop milled part:** the 10 um on 100 mm example is a tolerance
  scenario, not measurement uncertainty or a supported typical machining result.
- **Micrometer screw gauge on a 10 mm shaft:** the stated 0.1 um is unsupported
  for a generic screw gauge; resolution, accuracy, and calibration uncertainty
  need a named instrument/specification.
- **Surveyor total-station distance measurement:** needs a named instrument's
  distance specification, prism/mode, baseline, and environmental conditions.
- **Civilian GPS on a 100 km trip:** point-position accuracy is not path-length
  error; needs a defined receiver, route, and comparison method.
- **Survey-grade GNSS baseline:** needs a named processing method, baseline,
  observation duration, and reported uncertainty.
- **Semiconductor overlay accuracy:** overlay error requires a named process
  metric and wafer/measurement conditions; wafer diameter is not the denominator.
- **Parts-per-billion laboratory chemical assay:** concentration in ppb is not
  fractional measurement uncertainty; needs a named analyte, method, and study.
- **GPS satellite clock:** needs a defined clock error/stability metric and
  averaging interval; signal-in-space timing performance is not a satellite
  oscillator's generic fractional uncertainty.
- **LIGO strain sensitivity:** strain sensitivity is a frequency-dependent
  noise amplitude spectral density (per square-root hertz), not a plain
  dimensionless fractional uncertainty; requires a frequency band and metric.

## Validation

Strict JSON parsing with duplicate-key detection passed for all 25 curated rows.
Each of the five authored plaques is 55-100 words and independently reaches
Draft under the JavaScript `itemLevel` function when paired with its curated
primary source. `git diff --check` passed. Generated exports were intentionally
not changed.
