# Length models for Lake Baikal, Mauna Kea and Dinkinesh

2026-11-19. Added two terrain models to the Length explorer and updated all
three descriptions. The catalog keeps the same 258 display IDs and values.

## Lake Baikal Depth

The model shows a 25.0 × 17.2 km crop of ETOPO 2022 lakebed and nearby shore.
The gold vertical guide marks the 1,642 m sounding at the coordinates
published by the INTAS project. Its upper end uses the project's 455.5 m
reference water level. The nearest ETOPO cell gives a depth of 1,639.5 m
relative to that level. The model retains the grid elevations and shows the
independent sounding as a guide. [Survey morphometry](https://lin.irk.ru/intas_eng/morphometry.htm)

The asset is 138,996 bytes and 6,672 triangles including the guide. NOAA
licenses the grid under CC0. [Inputs, coordinates and processing](../../content/visualizations/models/sources/etopo-baikal-central-basin.md)

## Mauna Kea

The 129.7 × 143.8 km crop includes Mauna Kea and the deep Pacific floor. It
keeps the crop's original elevation extremes of +4,152.57 m and −5,763.55 m,
for 9,916.11 m of relief. The USGS lists an approximate 10,211 m summit-to-seafloor
height. The deep ocean floor in the crop supplies regional context. The exact
geological base of the volcano remains undefined. [USGS height estimate](https://www.usgs.gov/faqs/how-big-are-hawaiian-volcanoes)

The asset is 952,076 bytes and 47,112 triangles. Both terrain models preserve
horizontal distances and elevations in metres without vertical exaggeration.
The registry's focus and layout factors fit the wider horizontal geometry
while keeping its scale relative to other items. [Inputs, coordinates and processing](../../content/visualizations/models/sources/etopo-mauna-kea-relief.md)

## Dinkinesh

Dinkinesh remains photo-only. The revised Lucy research shape is based on
stereophotogrammetry for about 60% of the surface and uses light curves and
physical constraints for the rest. The paper establishes the catalog's
738 m volume-equivalent diameter and reports maximum axes of 910 × 870 × 716 m.
It provides orthogonal renderings of the shape. [Bierhaus et al. (2025), section 2.2](https://doi.org/10.3847/PSJ/ae1968)

The downloadable TEMPEST STL has 1,266 facets and a signed-volume equivalent
diameter of about 738 in its coordinates. The repository's modified MIT notice
covers software and documentation. An eligible reuse grant and provenance
for the asteroid mesh itself could not be verified. The public Lucy DSK
listing supplied Donaldjohanson geometry. The two CC BY research deposits
contained simulations and measurement tables without the Lucy Dinkinesh mesh.
[TEMPEST STL](https://github.com/duncanLyster/TEMPEST/blob/7df4c88063ebe811cbdd25b97c19f85559607459/data/shape_models/dinkinesh.stl)
[TEMPEST license](https://github.com/duncanLyster/TEMPEST/blob/7df4c88063ebe811cbdd25b97c19f85559607459/LICENSE.md)
[NAIF Lucy DSKs](https://naif.jpl.nasa.gov/pub/naif/LUCY/kernels/dsk/)
[Zenodo 17514742](https://doi.org/10.5281/zenodo.17514742)
[Zenodo 19695427](https://doi.org/10.5281/zenodo.19695427)

## Catalog and rebuild

The old and new values are identical. Dinkinesh uses 738 m from Bierhaus
et al., Lake Baikal Depth uses 1,642 m from the INTAS sounding, and Mauna Kea
uses 10,211 m from USGS. Updated the three legacy-source descriptions and
replaced the Wikipedia primary sources for Baikal and Dinkinesh. Rebuilt Length
only and refreshed completeness status.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --check
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

Each source note records the GeoTIFF URL and SHA-256. Add
`--tiles /path/to/tiles` to rebuild or verify the bundled crops from the
original downloads.

## Checks and open questions

- Node suite passed all 283 tests. Python ran 180 tests with one existing skip.
  The new regression checks native elevation and horizontal spans against
  source samples, catalog calibration and both endpoints of the Baikal guide.
- The pinned-tile build check reproduced both crops, both GLBs and both
  registry entries. Asset verification passed for 274 registry entries and
  284 exact-name matches. Status and version checks passed.
- The Length dry run and dataset verifier with `--skip-determinism` passed.
  Compared the three frontend exports against HEAD and confirmed that only
  the requested item records changed. The values, identities, order and item
  count match HEAD.
- The vendored GLTFLoader parsed both files. A CPU review showed the original
  relief at rest and side-on. The production radial layout and camera math
  placed both meshes within representative 930 × 710 and 393 × 510 stages.
  The rest widths are 17.05 times the listed depth and 16.43 times the listed
  height. Those widths fit the radial layout allocations of 17.5 and 18 times
  the respective values. The model lab's generic extent threshold would flag
  both because it compares the maximum projected width or height to the value.
- The Chromium model lab `shot`, `explorer` and `audit` commands could not
  start in the macOS sandbox. Chromium's Mach port bootstrap was denied,
  installed Chrome exited during launch and the browser access host was
  unavailable. WebGL appearance and interaction at desktop and phone widths
  remain unverified.
- A future authoritative Dinkinesh release should identify the shape version,
  distinguish the stereo-covered region from the inferred terrain, and grant
  mesh reuse.
