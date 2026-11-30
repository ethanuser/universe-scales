## 2026-11-23 Population Density draft and source audit (Codex)

- Drafted all 28 requested stubs, preserving their display IDs. Added Nunavut, the Falkland
  Islands, Saudi Arabia, the World Bank world aggregate, Indonesia, Gibraltar, New York City and
  the main island of Malé. Population Density is now 36/36 Draft.
- Corrected 27 plotted values. France uses INSEE's census geography, Greenland uses whole land
  including the ice sheet, and Dhaka uses its two city corporations. Mumbai and Manila use
  municipal or statistical city boundaries. Four older duplicates were deprecated in place.
- Rebuilt only Population Density. Node 285 pass, Python 189 run with one skip, dataset verifier
  with `--skip-determinism`, content audit, status and version checks pass. Value changes,
  reference dates and boundary definitions are in `handoff/draft-population-density-1123/REPORT.md`.
