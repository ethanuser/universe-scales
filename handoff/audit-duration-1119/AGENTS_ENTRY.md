## 2026-11-19 Duration rigor audit (Codex)

- Reviewed all 60 Duration observations. Fifty sourced records now live in
  `dataset/raw/curated/duration.json` with 50 rewritten plaques. Duration has 48
  selectable items, down from 50. Nuclear Reaction, Human Pregnancy and Tree Lifetime
  now display under their existing IDs. Ten unsupported values remain excluded.
  Two model-dependent black-hole lifetime estimates were sourced and stay hidden.
- The Planck time is a natural unit, the electron period belongs to Bohr's
  historical model, and the charged pion has a specified mean lifetime. The
  human-hours estimate integrates PRB population benchmarks through 2022. Time
  conversions use the SI second, fixed Julian years, and the mean Gregorian month.
- Replaced 48 image pairs with 41 CC0 diagrams and seven credited images.
  `scripts/build_duration_images.py --check` verifies diagram output and
  image hashes against `images/credits/duration.json`. Image sources and rebuild
  instructions are in the report.
- Rebuilt only Duration. All observation IDs were preserved. The full value
  and unit-factor change log, checks and open questions are in
  `handoff/audit-duration-1119/REPORT.md`.
- Desktop and phone-width Chromium checks loaded the revised data and thumbnails.
  The phone test exposed the existing chart zoom filter's undefined
  `isTouchPointer` and top-edge tooltip clipping. Both are recorded in the report.
