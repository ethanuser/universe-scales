# Challenger Deep cutaway

The cutaway uses the **western** Challenger Deep bathymetry centered near 11.3299° N, 142.1993° E. Its reference depth of 10,935 m below mean sea level comes from a separate pressure-derived sounding in the **eastern** basin, at approximately 11° 22.4′ N, 142° 35.6′ E. The cutaway illustrates the depth with local terrain from the same trench. [Greenaway et al. (2021), §4.3](https://repository.library.noaa.gov/view/noaa/33477)

- The [Mapzen Terrarium tile](https://elevation-tiles-prod.s3.amazonaws.com/terrarium/10/916/479.png) is pinned at SHA-256 `ef46b63805ea9f4ee55050dfce905e00c23b8e2b7cf8df391776057feca29219`. Credit Mapzen/Terrain Tiles and NOAA NCEI's public-domain ETOPO1 bathymetry. [Tilezen attribution](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)
- The builder samples a roughly 13.5 km square. A localized Gaussian correction moves the deepest sampled point from −10,905 m to −10,935 m for the depth comparison. The same unit scale applies to all axes. The flat sea surface and the 300 m base margin below the deepest point bound the illustration.
- The renderer uses the vertical distance from sea level to that point, excluding the rock below. The more detailed bathymetry used for the eastern-basin survey is described in the paper.

Stage the pinned tile in the builder cache as `tile-10-916-479.png`, then run from the repository root.

```sh
python scripts/build_dem_block.py --lat 11.3299 --lon 142.1993 --zoom 10 \
  --crop-km 13.5 --mode sea --target-extreme -10935 --base-margin 300 \
  --extreme-label "Challenger Deep, about 10.9 km" --tiles-dir /tmp/mariana-tiles \
  --output /tmp/mariana-trench-dem.glb
```
