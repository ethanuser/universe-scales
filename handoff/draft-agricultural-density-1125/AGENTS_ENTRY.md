## 2026-11-25 Agricultural Density draft (Codex)

- Promoted all 24 country stubs and added Greece, Thailand, South Korea, Ecuador and Singapore.
  Agricultural Density is 29/29 Draft. The existing display IDs are preserved, and five
  unsupported duplicate seeds are deprecated.
- Recalculated 23 values using 2024 ILO modelled agriculture, forestry and fishing employment
  and FAOSTAT arable hectares via World Development Indicators. Australia verifies at 1.00.
  The chart units now say agricultural-sector workers and the dimension introduction explains
  which land uses enter the denominator. Source rows and old-to-new values are in
  `handoff/draft-agricultural-density-1125/REPORT.md`.
- Scoped rebuild, value and scope checks, content audit, status, versions and dataset verifier
  passed. Node 285 pass. Python 189 run with one skip.
