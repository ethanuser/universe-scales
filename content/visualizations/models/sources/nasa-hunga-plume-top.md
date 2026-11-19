# Hunga Tonga plume cloud top

The 3D surface shows the top of the Hunga Tonga-Hunga Haʻapai eruption cloud in
a 64 km by 64 km window centered at 175.40° W, 20.64° S. GOES-17 and Himawari-8
stereo imagery provides the heights. The file's nominal time is 04:30 UTC on
15 January 2022 and its image lines were acquired from 04:36:44 to 04:37:32 UTC.
The published study places the top at about 58 km above sea level by 04:37.
[NASA Langley data archive](https://science-data.larc.nasa.gov/LaRC-SD-Publications/2022-11-22-001-KMB/)
[Van Eaton et al. (2023)](https://doi.org/10.1029/2022GL102341)

## Inputs and rights

- Kristopher Bedka and Konstantin Khlopenkov, NASA Langley Research Center,
  [stereo cloud-top retrievals](https://science-data.larc.nasa.gov/LaRC-SD-Publications/2022-11-22-001-KMB/data/A2022015.0430.stereo_CTH.nc).
  The NetCDF metadata allows unrestricted access and use. SHA-256
  `138c5c1b5bc88ef2c15d126d1bfa72ecaf932e3e2c3fe841a01ea3f3b24eb84b`.
- NOAA [ETOPO1](https://www.ncei.noaa.gov/products/etopo-global-relief-model)
  historical, public-domain relief at one arc-minute native spacing. The
  existing 65 by 65 interpolated subset uses the NOAA GeoTIFF export recorded
  in the [input manifest](terrain3d2/hunga-tonga/provenance.json). The manifest
  records the full request URL, downloaded GeoTIFF checksum and the vendored
  `data.npz` checksum.

## Geometry and display

The builder uses the pinned native retrieval grid from the earlier terrain
work. It keeps the 449 finite positive-height samples with a quality rating
of at least 1. They range from 32.503 to 58.357 km altitude on the roughly 2 km
native grid. The builder connects three or four valid samples in each native
cell and draws isolated samples as small points. Holes and the crop edge
reflect data coverage. The color ramp encodes altitude, and the rendering
represents the retrieved cloud top during this snapshot.

Latitude and longitude become local east and south distances on a sphere of
radius 6,378,137 m. Both heights and horizontal coordinates use metres with
gain 1. The cloud reaches 58,357 m above the local sea-level datum in the
selected data. The orange guide runs from 0 m to that maximum and displays
the study's rounded 58 km. The historical ocean-floor surface is separate
context. Neither surface has sides or thickness. The viewer uses 58,000 model
metres per 58,000 catalog metres.

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_hunga_plume.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_hunga_plume.py --check
```

The first command builds offline from the checked-in numeric subset and
registers the GLB through `scripts/register_model.py`. The second compares a
fresh build with the registered bytes. The source subset preparation is in
`prepare("hunga-tonga", cache)` in `scripts/build_terrain3d2_models.py` and
requires netCDF4 and the originals pinned in the manifest.
