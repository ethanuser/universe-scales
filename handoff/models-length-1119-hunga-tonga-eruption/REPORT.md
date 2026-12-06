# Length models for Hunga Tonga and Danyang-Kunshan

The Length explorer now has two reproducible, true-scale geographic models.
Mammoth Cave remains photo-only.

## Delivered models

| Item and asset | What the model shows | Size |
| --- | --- | --- |
| Hunga Tonga Eruption Plume, `nasa-hunga-plume-top.glb` | NASA stereo cloud-top heights near 04:37 UTC on 15 January 2022 in a 64 km window. The model shows 443 native-cell triangles and 53 isolated retrievals. A guide spans sea level to the highest retained sample, at 58.357 km. Historical NOAA ETOPO1 bathymetry provides context. [Source note and rebuild](../../content/visualizations/models/sources/nasa-hunga-plume-top.md) | 222,548 bytes, 8,635 triangles |
| Danyang-Kunshan Grand Bridge, `osm-danyang-kunshan-alignment.glb` | Two complete OSM track chains over 1× Copernicus GLO-90 relief. The chains run 164.7446 and 164.7423 km in plan. The red trace depicts alignment. The independent ruler shows the 164.851 km published bridge length. [Source note and rebuild](../../content/visualizations/models/sources/osm-danyang-kunshan-alignment.md) | 679,888 bytes, 18,468 triangles |

The Hunga view covers the observed top near the peak and leaves unsupported
cells open. The bridge view has true-scale geographic coordinates and
unexaggerated terrain. Bridge deck heights, pier geometry and the distribution
of span types require engineering data beyond the available route and section
descriptions. Each GLB is built offline from bundled numerical inputs pinned to
source URLs and hashes. The bridge's derived OSM track GeoJSON remains under
ODbL 1.0 and is distributed alongside the model.

From the repository root, build and register with the shared Python environment.
Append `--check` to build into a temporary directory and compare GLB bytes.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_hunga_plume.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_danyang_bridge.py
```

## Dataset changes

| Item | Old value | New value | Source |
| --- | ---: | ---: | --- |
| Danyang-Kunshan Grand Bridge | 164,800 m | 164,851 m | [China Railway Engineering Group bridge inventory](https://www.crec.cn/web/cyyfw/jcssjs88/ql/index.html) |

Hunga retains its rounded 58,000 m above-sea-level value, sourced to
[Van Eaton et al. (2023)](https://doi.org/10.1029/2022GL102341). Mammoth Cave's
685,000 m is the surveyed total in the [NPS inventory](https://www.nps.gov/maca/learn/management/statistics.htm).
Rewrote only the Hunga and bridge descriptions, in the legacy Length source.
The Length-only rebuild retains all 258 display IDs. The two original items
are the only changed observations. Chicxulub and the Karman Line writer
packets received the updated bridge value in their nearby-item lists.

## Mammoth Cave

The 685 km measures accumulated passage length across a branching survey
network. A reusable model would need enough passage coordinates and
elevations to represent that inventory. The Cave Research Foundation documents
a master cartographic archive held with the park. The NPS visitor map is
an illustrated navigation aid. The park film shows extensive survey data and
includes a scan of a short tour section, but the reviewed sources supplied no
reusable full network. Surface geology and entrance scans cover different
features. [Cave Research Foundation archive](https://cave-research.org/eastern/)
[NPS mapping](https://www.nps.gov/maca/learn/cave-mapping.htm)
[NPS visitor map](https://www.nps.gov/maca/planyourvisit/mammoth-cave-map-guide.htm/index.htm)
[Park film and lidar project](https://argentineproductions.com/project/maca/)

## Checks

- Node tests passed, 283 of 283. Python discovery ran 181 tests with one
  existing skip. The new tests check every cloud sample, face locality, the
  altitude guide, the two bridge path lengths and exact model units.
- Both builders reproduced the registered GLB bytes. Bridge preparation
  reproduced all three bundled subsets from the checksum-pinned originals.
  The NASA NetCDF checksum matched the existing input manifest.
- Asset verification passed for 274 self-contained GLBs and 284 exact-name
  matches. Dataset verification with `--skip-determinism`, the Length export
  scope comparison, completeness, version checks and `git diff --check` passed.
- The vendored Three.js GLTFLoader parsed both assets and reported normalized
  rest extents of 1.267× for the plume and 1.002× for the bridge. CPU previews
  of both models were inspected at rest and with a quarter turn. These
  checks cover geometry, orthographic framing and the bridge's texture.
- `node scripts/model_lab.cjs shot` and `audit` both failed before page load
  with the macOS Chromium `MachPortRendezvous` permission error. The Chrome
  computer-use fallback was also unavailable. Production WebGL, browser
  labels and mobile framing remain unverified.

## Open questions

- Could the park or Cave Research Foundation supply a publishable 3D passage
  network whose survey total and date match the catalog?
- Is a reusable as-built deck profile or span schedule available for the
  full Danyang-Kunshan structure? The present model establishes the route.
