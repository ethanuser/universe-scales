## 2026-11-19 Density draft (Codex)

- Drafted 30 existing Density plaques and added five gap-fillers: solar wind at Earth,
  air at 85 km, Mars surface air, liquid hydrogen, and the Moon's mean density. Density
  is 35 Drafts out of 45 display items (In progress). All 40 existing display IDs are kept.
- Corrected 13 values. The space entries now distinguish the cosmic mean contribution of
  intergalactic baryons, the local neutral atomic gas in the Milky Way, a room-temperature
  nitrogen benchmark at LHC pressure, and the reference atmosphere at 400 km. Named samples
  or conditions pin the material and body densities. The human entry is one adult female
  cohort from a hydrostatic-weighing study with a lung-air correction.
- Sources and calculations live in `dataset/raw/curated/density.json`. Plaques are in
  `content/descriptions/density/`. A Density-only rebuild and status refresh produced the
  exports. Node 283 pass, Python 178 run with one skip. Dataset, scoped comparison, status
  and version checks pass. Value changes and open questions are in
  `handoff/draft-density-1119/REPORT.md`.
