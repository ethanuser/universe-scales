# Mauna Kea and the deep Pacific floor

The model uses NOAA NCEI's [ETOPO 2022 15-arcsecond Global Relief Model](https://doi.org/10.25921/fd45-gt74),
which combines land elevation and bathymetry from multiple sources. NOAA
dedicates its release under [CC0 1.0](https://www.ngdc.noaa.gov/metadata/published/NOAA/NESDIS/NGDC/MGG/DEM/iso/xml/etopo_2022.xml).
The [release paper](https://doi.org/10.5194/ESSD-17-1835-2025) describes the
gridded product and limits of seafloor coverage.

- [Original surface tile N30W165](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/ETOPO_2022_v1_15s_N30W165_surface.tif).
  SHA-256 `8265ec91d7db7644d227374afe91d23662203a4eb3fd580626b3f7d3d27dc85c`.
- Bundled crop `etopo-mauna-kea-relief.npz`. SHA-256
  `d0fbb019d823ad4c13c4bcef330ccab894479d091a39a3453c53412695559a32`.
  Requested bounds are 155.85–154.60° W and 19.60–20.90° N. The retained
  157 × 152 samples span about 129.7 km east–west and 143.8 km north–south;
  the model keeps about 40 km of that north of the summit row.
- The [USGS height estimate](https://www.usgs.gov/faqs/how-big-are-hawaiian-volcanoes)
  gives about 10,211 m from the deep ocean floor to the summit and about
  6,000 m of that rise beneath sea level.

The mesh joins every second source row and column in the crop and also keeps
the rows and columns of its original highest and lowest cells. A local
equidistant cylindrical projection centered at 155.225° W, 20.25° N uses a
6,378,137 m radius. All axes are in metres and grid elevations are preserved
without vertical exaggeration. The palette changes at sea level. 

The model is a cut-away block through the summit. The grid row holding the
sampled summit becomes the south (front) face, and only rows up to 40 km north
of it are kept, so the face shows the volcano's true-scale profile from the
Hāmākua and Hilo slopes down to the deep Pacific floor to the east. Earth-coloured
walls drop from the terrain edges to a flat base, and a translucent sheet and
water columns mark sea level. The walls, base and water are display geometry;
only the terrain surface carries ETOPO heights.

The gold guide runs 10,211 m, the USGS height, straight down from the sampled
summit (+4,152.57 m) to −6,058.43 m, and the block's base is drawn at that
foot. The base therefore stands for USGS's approximate deep-ocean-floor
reference, not a mapped geological base; the retained seafloor reaches
−5,601.22 m.

The sampled summit is +4,152.57 m and the lowest retained seafloor cell is
−5,763.55 m. Their difference is 9,916.11 m. Grid resolution smooths the
summit, and the lowest crop cell is a regional context point. The USGS estimate
uses an approximate deep ocean floor and the crop does not define a geological
base. The registry uses 10,211 native metres as the reference for the 10,211 m
catalog value, preserving the terrain's true dimensions.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --check
```

To reproduce the crops too, add `--tiles /path/to/tiles` with both original
GeoTIFFs present under the NOAA filenames.
