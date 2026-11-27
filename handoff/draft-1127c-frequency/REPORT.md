# Frequency audit, 2026-11-27

This independent pass reviewed ten existing weak Frequency observations in the authoritative curated JSON. It added no observations and kept the existing subject keys. Seven remain displayed with clarified evidence or interpretation; three ambiguous points remain in raw data but are no longer displayed. These are drafts, not owner-reviewed plaques.

## Revised anchors

- **Halley's Comet return:** replaced Wikipedia with NASA's stated average 76 Earth-year orbit and recalculated the recurrence as one orbit per 76 Julian years, 4.1695 × 10^-10 Hz. The note distinguishes orbital recurrence from instantaneous orbital speed.
- **Bluetooth channel:** identifies the exact Bluetooth LE primary advertising channel 37 center (2,402 MHz), rather than implying that one frequency describes all Bluetooth traffic.
- **Microwave oven:** clarifies that 2,450 MHz is the center of a regulated ISM band with ±50 MHz allowance, not an exact oscillator measurement from every oven.
- **60 GHz wireless link:** replaces a generic band example with the published outdoor-link study's IEEE 802.11ad channel 2 at 60.48 GHz; 2.16 GHz is the channel bandwidth, not its center frequency.
- **Red, green, and blue examples:** link NASA's approximate named wavelength points (650, 550, and 450 nm) and state `f = c/λ` with the exact SI speed of light. Recalculated and rounded the corresponding frequencies to 461, 545, and 666 THz.

## Raw-only observations

- **Inverse age of the universe:** retains its Planck age and reciprocal in raw data but is no longer eligible for display. It is an inverse duration; no repeating event occurs once per universe-age.
- **FM radio station:** retains the 88 MHz point, but recasts it as the lower edge of the U.S. FM allocation. That is not an identified station or carrier frequency, so it is not displayed under this label.
- **Wi-Fi 5 gigahertz band:** retains the nominal 5 GHz value, but the label denotes multiple U-NII ranges rather than a single channel center or oscillator, so it is not displayed as one frequency.

No values or records were deleted. The remaining Frequency data, labels, and earlier corrections in `handoff/draft-frequency-1119/REPORT.md` were not revised in this pass. No legacy YAML existed for this dimension; `dataset/raw/curated/frequency.json` is the active authoring file. No shared configuration, generated exports, tests, or Git metadata were edited; no rebuild was run.

## Sources consulted

- [NASA, 1P/Halley](https://science.nasa.gov/solar-system/comets/1p-halley/)
- [Bluetooth Core Specification v7.0, Low Energy Link Layer](https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core_v7.0/out/en/low-energy-controller/linklayer-ll--specification.html)
- [U.S. regulation, ISM frequencies, 47 CFR §18.301](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-18/subpart-C/section-18.301)
- [Published IEEE 802.11ad outdoor-link study](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2022RS007519)
- [NASA, The Electromagnetic Spectrum: The Big Picture](https://assets.science.nasa.gov/content/dam/science/psd/solar/2023/09/e/Electromagnetic_Math.pdf)
- [U.S. FM allocation, 47 CFR §73.201](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-C/part-73/subpart-B/section-73.201)
- [U.S. U-NII rules, 47 CFR §15.407](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-E/section-15.407)
- [SI defining constants, BIPM](https://www.bipm.org/en/measurement-units/si-defining-constants)
