# Precision description draft, 2026-11-27

## Integration follow-up

This is the initial draft ledger. The integration pass replaced both bathroom-scale figures
with mean bias at the same certified 25 kg load; substituted the NIST lead reference material
and its expanded uncertainty for the generic ppb assay; and renamed the NIST Class III tolerance
to avoid calling it a kitchen scale. It also added the measured 40-yard sprint timing bias,
ASML's matched-machine overlay specification relative to the long side of its exposure field,
and the published NIST calibration budget for a 100 mm gauge block. The unsupported consumer
blood pressure entry remains a legacy stub. The guessed room-width and crowd-count values are
still explicitly illustrative.

## Scope and outcome

Added 13 substantive description drafts for the 13 previously undescribed Precision entries. The prior 12 description files and all 25 raw records remain; every `subject_key` is unchanged. Four source/value records were corrected using official specifications or published verification data. Other illustrative values are explicitly labeled as assumptions or resolution comparisons, not as empirical accuracy claims. No shared exports, configuration, models, or other dimensions were rebuilt or edited for this task.

## Value changes and sources

| Item | Old value | New value | Basis and source |
|---|---:|---:|---|
| Weather forecast daily high temperature | 0.03 (unsupported generic fraction) | 0.005306 | NWS Norman daily-high forecast mean absolute error of 2.80 °F, normalized to an explicit 293.15 K absolute-temperature reference: 1.5556 K / 293.15 K. This is a deliberately stated catalog normalization, not a standard weather-skill metric. [NSSL/NOAA verification tables](https://www.nssl.noaa.gov/users/brooks/public_html/ntv/tables.html); the [study description and sample definition](https://www.nssl.noaa.gov/users/brooks/public_html/ntv/notable.html). |
| Kitchen scale measuring 500 g of flour | 0.002 (1 g display step / 500 g, mislabeled as uncertainty) | 0.001 | Class III commercial-scale acceptance tolerance: at 500 e, ±0.5 e; with an explicitly stipulated e = 1 g, ±0.5 g / 500 g. This is not a kitchen-scale result. [NIST Handbook 44 (2026), §2.20, T.N.3.1–3.2 and Table 6](https://www.nist.gov/system/files/documents/2026/01/02/2026-HB-44-Full_Document-20260102.pdf). |
| Car speedometer at highway speed | 0.02 (unsupported generic claim) | 0.14 | UN Regulation No. 39 category M/N envelope at a stipulated 100 km/h test speed: maximum indicated overread = 0.1 × 100 + 4 = 14 km/h. The 100 km/h test point is 80% of a stipulated 125 km/h design maximum. This is a type-approval limit, not a test of an individual car or legal advice. [Official EU publication of UN Regulation No. 39](https://eur-lex.europa.eu/eli/reg/2025/1902/oj). |
| GPS satellite clock | 1e-14 (unsourced generic clock claim) | 6e-15 | Published long-term analysis of GPS Block IIF onboard rubidium clocks reports fractional frequency stability of 6.0e-15 at τ = 86,400 s. This is stability, not time error or clock accuracy. [Wang et al., *Analysis of the Long-term Performance of GPS Block IIF Satellite Atomic Clocks*](https://www.pmo.cas.cn/xscbw/twxb/xbll/2003_2018/2017_58/2017_58_3/201706/P020170612557958213062.pdf). |

Each changed record uses the existing `official_dataset` source enum and identifies its source locator, measurement, and relevant condition. The GPS record's source unit now says fractional frequency stability. The weather ratio uses kelvin because temperature ratios require an absolute-temperature scale; the plaque warns that this normalization is not conventional forecast verification.

## Other drafts

No numerical value change was made to these entries; each plaque describes its value as a stipulated illustration or a resolution comparison, not an empirical performance result: Pure guess (1), Back-of-envelope estimate (0.5), Eyeballing a crowd size (0.2), Eyeballing the width of a room (0.1), Consumer blood pressure cuff (0.02), Analog bathroom scale (0.01), Digital bathroom scale on a 70 kg person (0.0014), Digital multimeter on a 5 V USB rail (0.0007), Stopwatch timing a 100 m sprint (0.001), Tape measure on a 2 m board (0.000434), Machine-shop milled part (0.0001), Micrometer screw gauge on a 10 mm shaft (0.0001), Surveyor total-station distance measurement (0.0000115), Civilian GPS on a 100 km trip (0.00003), Survey-grade GNSS baseline (2.5e-7), Semiconductor overlay accuracy (1e-7), Parts-per-billion laboratory chemical assay (1e-9), Rubidium frequency standard (1e-11), Cesium fountain clock (1.7e-15), and LIGO strain sensitivity (1e-21).

In particular, LIGO sensitivity is not described as measurement accuracy; rubidium stability is not called absolute accuracy; a digital scale increment is identified as resolution, not accuracy or repeatability; and the room/crowd, stopwatch, machining, and overlay values are marked illustrative rather than observed. No clinical guidance, setup directions, or clinical claims were added. No new absolute-temperature item was added; the weather value's Kelvin normalization is explicitly qualified as a reference convention.

## Terminology used

- **Sensitivity** is the ability to respond to a signal, not the error in a reported measurement (as with the LIGO strain anchor).
- **Accuracy** is closeness to a reference value; an instrument's stated maximum permissible error is a limit under specified conditions, not a measured error on every reading.
- **Uncertainty** quantifies the doubt associated with a result; a convenient fraction or display step is not automatically an uncertainty estimate.
- **Repeatability** describes agreement among repeated results under the same stated conditions; it is separate from display resolution and accuracy.
- **Resolution** is the smallest displayed or discernible increment, not evidence that the result is accurate to that increment.
- **Confidence** belongs to a statistical interval or procedure with stated assumptions and coverage; it is not a synonym for accuracy or a guarantee about one result.

## Validation

- Raw JSON parses; record count is 25 before and after.
- All 25 Precision entries have description files; the 13 new description bodies each exceed 200 characters.
- All `subject_key` values and ordering match `HEAD`.
- No dataset rebuild or commit was made. Other concurrent worktree edits outside the permitted Precision paths were left untouched.
