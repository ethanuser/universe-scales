# Intensity Draft Pass

## Scope

The current `exports/frontend/intensity.yaml`, evaluated with
`js/item-status.js` `itemLevel`, has 14 displayed stubs. Drafted the six ordinary
astronomical irradiance entries plus Planck intensity. The two laser scenarios,
Schwinger critical intensity, and all four collapse-threshold entries were not
edited. No generated exports were rebuilt, and no changes were staged.

## Source and value ledger

- **Full moon at Earth's surface:** retained the rounded `0.001 W/m^2` value.
  NASA/TM-2005-213988 describes full-moon light as order 10^-6 of its 1371 W/m^2
  solar reference and estimates 34% and 61% integrated atmospheric losses for
  clear-sky ground tests at effective air masses 1.34 and 2.40. Those inputs imply
  about 0.54-0.90 mW/m^2; metadata now states this range and that the catalog
  value is a representative rounded scale, not a universal reading.
- **Sunlight at Pluto orbit:** updated `0.87` to `0.8731055076807612 W/m^2`, using
  the exact IAU nominal 1361 W/m^2 at 1 au and NASA's J2000 Pluto semimajor axis
  39.48168677 au with inverse-square scaling. It is the semimajor-axis value,
  not an orbital average; Pluto's eccentricity causes substantial annual
  variation.
- **Earth-surface reference:** renamed “Noon sunlight at Earth's surface” to
  “ASTM G173 AM1.5 global reference irradiance” because the 1000 W/m^2 value is
  not a noon observation. ASTM G173's hemispherical global spectrum integrates
  to 1000.4 W/m^2 on a sun-facing 37-degree tilted surface; the catalog value
  rounds that fixed reference. Direct-normal spectrum is 900.1 W/m^2.
- **Solar constant at Earth orbit:** retained 1361 W/m^2 and replaced the
  secondary source with IAU Resolution B3, which adopts it exactly as a nominal
  conversion constant. Notes distinguish that convention from the small
  time-varying measured TSI monitored by TSIS-1.
- **Sunlight at Mercury orbit:** updated `9083.8` to `9082.667600845942 W/m^2`,
  using JPL's J2000 semimajor axis 0.38709927 au and the same exact IAU nominal
  irradiance. The notes specify semimajor-axis flux, not perihelion maximum or
  annual mean.
- **Solar photosphere surface flux:** corrected `63300000` to
  `62938592.46828887 W/m^2`, the result of CODATA's exact Stefan-Boltzmann
  constant times the IAU nominal 5772 K effective temperature to the fourth
  power. The old value was inconsistent with its stated temperature. The
  description and metadata identify this as effective blackbody flux, not a
  local photospheric measurement.
- **Planck intensity:** retained `1.3889225061773014e122 W/m^2`; sourced the
  defining constants to CODATA 2022 and specified `P_P/l_P^2` with reduced
  Planck length `l_P = sqrt(hbar G/c^3)`. The report and metadata note the
  spherical-area alternative `P_P/(4 pi l_P^2)`, smaller by exactly `4 pi`, and
  state that this is a constructed scale rather than a measured physical flux.

## Validation

All seven plaques are 55-100 words and reach Draft under `itemLevel` with their
curated primary sources. Strict JSON duplicate-key parsing, preservation of all
14 displayed identities, and `git diff --check` passed. The seven protected
laser/Schwinger/collapse rows were compared against `HEAD` and are unchanged.
