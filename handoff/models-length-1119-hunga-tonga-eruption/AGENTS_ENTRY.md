## 2026-11-19 Hunga Tonga cloud top and Danyang-Kunshan alignment (Codex)

- **Hunga Tonga** now uses `nasa-hunga-plume-top`. The existing pinned
  `terrain3d2/hunga-tonga` subset supplies 449 NASA stereo retrievals near
  04:37 UTC, with NOAA ETOPO1 below. The builder connects valid neighbors in
  each native cell and uses points only for isolated samples. The scale guide
  runs from sea level to 58.357 km, labeled with the paper's rounded 58 km.
  The old `terrain3d2-hunga-tonga` candidate stays out of the registry.
- **Danyang-Kunshan** was found through the OSM API, relation 8663896 v6.
  Its 69 ways form two complete tracks around 164.74 km each. The model renders
  the plan alignment onto Copernicus GLO-90 terrain at 1× and includes a
  straight ruler for the builder's 164.851 km figure. The source note documents
  ODbL inputs and the limits on deck and pier geometry.
- **Mammoth Cave** stays photo-only. NPS reports 685 km of surveyed passages.
  The full reusable 3D survey behind the park's published maps and film was
  unavailable.
- Rebuilt Length only. The bridge value changed from 164,800 to 164,851 m.
  Display IDs are stable. Offline builders `build_hunga_plume.py` and
  `build_danyang_bridge.py` support `--check`. Node, Python, asset, dataset
  and loader checks passed. The macOS sandbox blocked Chromium at launch
  before production WebGL review.
