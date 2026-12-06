## 2026-11-19 Baikal and Mauna Kea Length terrain (Codex)

- Registered CC0 ETOPO 2022 crops for Lake Baikal Depth and Mauna Kea, in
  metres with native heights. Baikal's gold guide spans the INTAS 1,642 m
  sounding at its published coordinates and uses the 455.5 m survey lake
  level. The nearest NOAA cell gives 1,639.5 m relative to that level. Mauna
  Kea's terrain covers 9,916.11 m of regional relief versus the approximate
  10,211 m USGS catalog height. The deep cell does not define a volcano base.
- `scripts/build_length_relief.py --register` builds from pinned crops.
  `--check` verifies both GLBs and mappings. Add `--tiles DIR` to reproduce
  the crops from the NOAA GeoTIFFs. Both are under 1 MB. Notes and hashes are
  in `sources/etopo-baikal-central-basin.md` and `sources/etopo-mauna-kea-relief.md`.
- The horizontal footprints exceed the vertical quantities. Registry framing
  preserves native scale and fits both widths in computed desktop and phone
  radial layouts. The vendored loader and CPU previews passed. Chromium
  launch was blocked by the sandbox, so production screenshots are pending.
- Dinkinesh stays photo-only. The revised Lucy paper supports the 738 m
  equivalent diameter, but TEMPEST's bundled shape has no verified compatible
  mesh grant. Updated all three plaques, switched Dinkinesh and Baikal to
  primary sources, and rebuilt only Length. IDs, counts and values match HEAD.
