## 2026-11-25 Correlation drafts and source audit (Codex)

- Drafted all 23 requested Correlation entries, corrected their values and kept their display IDs.
  Added Anscombe’s quartet and Celsius versus Fahrenheit, for 25 of 25 Draft. Twelve labels now
  identify the measured variables or model. Every observation records signed Pearson r and plots
  the magnitude.
- The shoe size and IQ example is an exact zero under a stated independence model. Correlation
  now accepts zero through dataset selection and chart loading, and the picker calls it “No linear
  correlation.” The Saitama umbrella example is weakly negative across months. The ice cream and
  drowning comparison uses U.S. production as a proxy and records the effect of removing the seasonal
  pattern.
- Rebuilt only Correlation. Node 286 pass, Python 189 run with one skip, dataset verifier with
  `--skip-determinism`, and content, status and version checks pass. Source definitions and the
  full value audit are in `handoff/draft-correlation-1126/REPORT.md`.
