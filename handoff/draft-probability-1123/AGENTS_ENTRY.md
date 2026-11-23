## 2026-11-23 Probability draft and source audit (Codex)

- Probability has 32 Draft entries out of 33 display items. Drafted all 30 requested stubs, and
  added a nonroyal straight flush and 25 consecutive fair-coin heads to fill gaps on the scale.
- Corrected nine values. Shark bites use confirmed fatal unprovoked cases per world population in
  2025, airline fatalities use scheduled passenger boardings in 2018–2022, and lightning uses the
  NWS estimate for fatal and nonfatal casualties. The leap-day model uses the full 400-year
  Gregorian cycle. U.S. driver and blood-type examples and Ashby's interview benchmark have
  scoped labels. All 31 existing display IDs were preserved.
- Rebuilt only Probability. Node 285 pass, Python 185 run with one skip, dataset verifier with
  `--skip-determinism`, status and version checks pass. The content audit cleared all 32 new
  plaques and flagged one pre-existing stub outside the job. See
  `handoff/draft-probability-1123/REPORT.md` for the value audit and source definitions.
