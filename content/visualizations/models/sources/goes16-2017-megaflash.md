# Longest Lightning Flash

The diagram places the GOES-16 optical footprint of the October 22, 2017
megaflash on a curved Earth reference surface. The amber arc marks the
certified maximum horizontal separation of 829 ± 8 km. In the study this
distance is measured between the energy-weighted centroids of the two
farthest GLM detection groups. It is the surface separation of their mapped
locations. In-cloud altitudes, channel lengths, and the shapes of individual
branches in three dimensions remain outside that measurement.

## Inputs

- [Peterson et al. 2025, figure 1 and record definition](https://doi.org/10.1175/BAMS-D-25-0037.1) and [WMO certification](https://public.wmo.int/news/media-centre/wmo-certifies-megaflash-lightning-record-usa).
- The [NASA NTRS author manuscript](https://ntrs.nasa.gov/api/citations/20250007235/downloads/BAMS-D-25-0037_R2-1.pdf?attachment=true) has SHA-256 `b3d5ea759918d9aee029feed154a74b7705b9ee88af574a27bf91d5513823302`. The embedded figure JPEG on PDF page 4 has SHA-256 `05b6561651eb6215613ea1182acc28588104c178483ea3527ca33b80217c6df0`. [NTRS lists public distribution and possible copyright on portions](https://ntrs.nasa.gov/citations/20250007235). The GLB encodes digitized geographic facts from the NOAA GOES-16 detections with independently drawn symbols. It includes no figure pixels, infrared image, or Earth Networks stroke layer.
- [Natural Earth v5.1.2 1:110m state boundary lines](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_110m_admin_1_states_provinces_lines.geojson) are in the [public domain](https://www.naturalearthdata.com/about/terms-of-use/). SHA-256 `f204e94d5c4d16c6ce4b59ecb50e264bd95c22b9138d8a994c010c222e186aad`.
- The reference sphere uses a mean radius of 6,371.0088 km, the rounded `(2a + b) / 3` from the [WGS 84 ellipsoid](https://earth-info.nga.mil/index.php?dir=wgs84&action=wgs84). The Earth patch shows reference curvature without terrain relief or vertical exaggeration.

## Geometry

The builder reads the figure's longitude and latitude graticule and samples its
green GLM traces in 8 by 7 pixel cells. That is roughly 8 by 9 km at the
center of the map. Cyan marks indicate cells containing at least three green
trace pixels. They show approximate coverage. Overprinted symbols can hide
parts of the optical footprint.

The visible ends of the trace beside the extent arrow digitize to about
32.07° N, 96.26° W and 39.16° N, 93.67° W. Their derived separation is
822.6 km, within the certified uncertainty. The model uses their midpoint and
bearing and marks the certified 829 km on the same great circle. Its two
indicators are about 3.2 km beyond the digitized tips. The go-to view rotates
the map so this arc runs left to right with the northern end on the right.

The viewing window in the tangent plane is 900 by 540 km. The boundary lines,
dots, and endpoints are display marks. Their sizes, colors, and small surface
offsets carry no physical meaning. Each model unit is one kilometer.

## Rebuild

Run from the repository root with the project Python environment and Poppler's
`pdfimages`. The builder downloads and verifies the inputs, or accepts a cache
of the same files via `--inputs DIR`. The finished diagram is CC0 1.0.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --register goes16-2017-megaflash
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --check goes16-2017-megaflash
```
