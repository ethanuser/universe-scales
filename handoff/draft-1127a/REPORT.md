# 2026-11-27 scientific source and description pass

Base: the GNSS checkpoint at `158572f`. This pass updates 12 dimensions:
Absorbed Dose, Disease Rarity, Effect Size, Entropy, Intensity, Mass, Micromorts,
Precision, Pressure, QALYs, Sound Intensity, and Utility. This includes
the separate follow-up on Mass, whose displayed draft count was already complete.

## Coverage and curation

Displayed draft coverage moved from 1,989/2,390 (83.2%) to 2,036/2,345 (86.8%);
44/63 dimensions have no displayed stubs, up from 37/63. No owner review flags changed.
The denominator dropped: weak or redundant examples were hidden, not counted as new
drafts. Existing raw observations and subject keys remain; newly drafted duplicates
in Disease Rarity were reconciled onto the corresponding existing keys. No queued
worktree was merged.

- [Disease Rarity ledger](../draft-1127a-disease-rarity/REPORT.md): 18 of 31 displayed
  entries drafted. Named geography, years, ages, diagnostic definitions and denominators.
- [Effect Size ledger](../draft-1127a-effect-size/REPORT.md): six selected study findings;
  raw conventions and unsupported records are not empirical findings.
- [QALYs and Utility ledger](../draft-1127a-health-weights/REPORT.md): four named economic
  evaluations and a unit definition, plus six one-year profiles with documented English
  population weights. Arithmetic duplicates and generic disease weights remain raw.
- [Mass ledger](../draft-1127a-mass/REPORT.md): nine source and plaque revisions, including
  explicit curb, takeoff, structural, cohort, and reconstructed masses.
- [Micromorts ledger](../draft-1127a-micromorts/REPORT.md): two historical denominators and
  four unsupported observations moved off-display.
- [Precision ledger](../draft-1127a-precision/REPORT.md): trace lead certificate,
  manufacturer overlay, physical calibration, measured timing/scale bias, and named
  instrument specifications. Long explanatory copy does not certify a guessed value.

## Measurement and media ledger

- **Absorbed Dose (12 plaques):** historical backscatter skin 40.4 nGy ([AAPM 217](https://www.aapm.org/pubs/reports/rpt_217.pdf));
  four-bitewing oral mucosa 164 µGy ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5124795/));
  modeled PA chest lung 46 µGy ([UK survey](https://www.gov.uk/government/uploads/system/uploads/attachment_data/file/340147/HPA-CRCE-028_for_website.pdf));
  mammographic gland 3.03 mGy ([survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC4985221/));
  outdoor terrestrial gamma 0.43 mGy per stipulated year in air ([UNSCEAR](https://www.unscear.org/unscear/uploads/documents/publications/UNSCEAR_2024_Annex-B.pdf));
  abdominal CT liver 12.01 mGy and head CT cerebrum 31.18 mGy ([cadaver study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7940429/));
  coronary angioplasty mean peak skin 1.14 Gy ([study](https://doi.org/10.1093/rpd/ncw286));
  Chornobyl mean reconstructed bone marrow 92 mGy ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4557628/));
  START-B comparator 2 Gy per fraction ([trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC2277488/));
  two [U.S. regulatory ceilings](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-179/subpart-B/section-179.26).
  These are absorber-specific comparisons, not effective dose or personal risk.
- **Entropy:** egg-white lysozyme folding magnitudes 1,830 J/K per mole and 3.04e-21 J/K
  per molecule preserve the negative signed change; [calorimetry](https://pmc.ncbi.nlm.nih.gov/articles/PMC9680786/).
  Evaluated salt entropy of solution 43.25 J/K uses crystalline NaCl and the dilute
  standard state; a vague duplicate remains raw. Two heat transfer examples specify
  a 298.15 K reservoir, not total entropy production. The lysozyme image is PDBe 1LYZ,
  a representative folded structure rather than an image of the calorimetry.
- **Intensity:** four new documented entries: Sirius A received irradiance 1.141e-7 W/m²,
  one-sided CMB irradiance 3.129e-6 W/m², Earth CERES outgoing longwave 240.2 W/m²,
  and Sirius B modeled surface exitance 2.28e10 W/m². Seven speculative or misleading
  old benchmarks are off-display. Credits accompany all four new image pairs.
- **Pressure:** 13 revised existing benchmarks. Examples include 740 Pa from Curiosity
  in Gale Crater, 33.7 kPa from an Everest summit reading, 9.07 MPa from Venera 13,
  363.8521 GPa from the PREM center row and 23.49 PPa from the Model S center row.
  The generic black-hole number is off-display because it had no defined material or model.
- **Sound Intensity:** the historical NASA turbofan test and Artemis I station measurements
  report sound-pressure levels; display intensities are plane-wave equivalents. Artemis I
  uses 136.1 dB, the one-second maximum at 1.48 km ([station study](https://doi.org/10.1121/10.0016878)).
  Its original and thumbnail come from the same launch, and the six-second NASA broadcast
  clip is not microphone-station audio. `scripts/fetch_audio_assets.py --audit` verifies 21
  matched entries/20 unique clips; seven non-reference entries have no approved recording.

## Checks

Scoped rebuilds update JSON, frontend YAML, SQLite and dimension status. Formula tests
check the unit conversions, reference denominators and sound/asset match. Chromium
renders representative entries and decodes the paired images and Artemis WAV.
Some legacy illustrations still do not match their benchmark scope; they were not
copied into newly named records without a defensible match. No models changed.
