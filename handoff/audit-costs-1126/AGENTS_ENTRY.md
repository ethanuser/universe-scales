## 2026-11-26 Costs rigor and image audit (Codex)

- Rewrote 48 Costs plaques with primary sources, reference periods, and price or valuation
  definitions. All 48 display IDs and names carry forward. The 46 amount changes and four
  conversion-factor changes are in the job report. Both GDP entries use the same 2024 WDI
  table. The net wealth, gross assets, and wealth shares use one 2022 UBS/Credit Suisse basis.
  The 20-cent Zimbabwe example comes from a documented Harare bundle purchase.
- Costs observations moved to `dataset/raw/curated/costs.json`. Legacy YAML supplies the
  dimension and currency definitions. Rebuild only Costs and then run `build_status.cjs`.
- `scripts/build_costs_images.py [--check]` builds 53 CC0 JPEG and thumbnail pairs, including
  the five unit cards. Credits and checksums are in `images/credits/costs.json`.
- Node 285 pass, Python 189 run with one existing skip. Dataset verification without a full
  rebuild, Costs description audit, scoped export comparison, image, status, and version checks pass.
