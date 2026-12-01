## 2026-11-30 images for newly displayed items (Codex)

- Added 63 JPEG image pairs across 13 dimensions. The 24 credited imports include the EHT M87*
  reconstruction, NPS Cape Lookout photo, NASA Ames Cray-2, Met tablet and eight Population Density
  images. The 39 CC0 diagrams cover measurements and derived quantities such as the jerk samples,
  Anscombe's quartet and the cohort rates. Originals are 800 x 500 and thumbnails are 300 px wide.
- `scripts/build_new_item_images.py --check` regenerates the diagrams and verifies the imported
  image hashes offline. Per-dimension manifests in `images/credits/` pin the license, author, URL,
  and input hash for each import. Exact item names and routes were verified for all pairs.
- Image-only change. Node 326 pass, Python 195 run with one skip, and status, version and offline
  asset checks pass. The model lab encountered the documented Chromium sandbox launch restriction.
  See `handoff/new-item-images-1130/REPORT.md` for sources, coverage and rebuild instructions.
