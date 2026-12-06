## 2026-11-19 Current descriptions and source audit (Codex)

- Drafted all 30 requested Current entries using original experiments, device specifications,
  and USB-IF documents. Nine values changed, including the capacitor leakage ceiling, wild-type
  mouse rod dark current, Purkinje-cell spike sodium current, and hearing aid draw. The report
  gives the old and new values, measurement conditions, and source locators.
- The 3 A USB-C entry now says “USB-C advertised 3 amp current.” USB-IF distinguishes that
  optional five-volt advertisement from Default USB Power. The observation ID and subject key
  are the same, and the old label is a catalog alias.
- Added four reference cases for sparse parts of the scale, including a single-electron pump, low-power
  voltage regulator, GFCI trip threshold, and current near complex sunspots. Current is 34/44
  drafted. Only Current was rebuilt. All 40 previous display IDs are present.
- Node (283 pass), Python (178 run, one existing skip), scoped dataset validation, completeness
  and asset-version checks passed. The prose audit found only the 10 untouched stubs.
  Rebuild commands and verification details are in `handoff/draft-current-1119/REPORT.md`.
