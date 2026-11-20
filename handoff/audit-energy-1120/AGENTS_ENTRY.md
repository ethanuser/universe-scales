## 2026-11-19 Energy source and image audit (Codex)

- Energy now has 56 sourced plaques and 14 verified unit factors. The structured facts, source
  locators and derivations are in `dataset/raw/curated/energy.json`. The legacy Energy YAML
  supplies dimension and unit metadata. Rebuild only Energy, then run `node scripts/build_status.cjs`.
- All 50 former display IDs and names are retained. ATP Hydrolysis and five Energy examples from
  the old fallback YAML now appear in both exports. The report lists old canonical values, old
  fallback values and new values. The AI response uses the published Gemini Apps benchmark
  under its original deep-link label. Bus Stop Recovery measures energy available before losses.
- `scripts/build_energy_images.py --cache-dir <dir> [--check]` builds 63 credited image pairs with
  Pillow and ImageMagick. The six archival sources and Lucide/Feather inputs are SHA-pinned.
  Credits: `images/credits/energy.json`.
- Dataset verification, the 56-plaque content audit, 283 Node tests, 178 Python tests with one
  existing skip, and status/version/asset checks pass. Both Energy YAML routes and all 126 JPEG
  routes served successfully. The browser sandbox prevented live rendering checks.
