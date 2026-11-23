# Lake Baikal central basin

NOAA NCEI's [ETOPO 2022 15-arcsecond Global Relief Model](https://doi.org/10.25921/fd45-gt74)
incorporates GEBCO's bathymetry for Lake Baikal. The [release paper](https://doi.org/10.5194/ESSD-17-1835-2025)
describes the lake grid in section 3.1 and Table 3. NOAA dedicates its release
under [CC0 1.0](https://www.ngdc.noaa.gov/metadata/published/NOAA/NESDIS/NGDC/MGG/DEM/iso/xml/etopo_2022.xml).

- [Original surface tile N60E105](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/ETOPO_2022_v1_15s_N60E105_surface.tif).
  SHA-256 `fb76fee09f9b921c1423eb7f74a50824890fd09ed923f35c9b2938bb2fc6a87f`.
- Bundled crop `etopo-baikal-central-basin.npz`. SHA-256
  `ab3c3526bd1b3d31aed08738336ac228a3af0d2f117af0d706ef039f27df7ed7`.
  The 38 × 91 native cell centers span approximately 25.0 km east–west and
  17.2 km north–south. Requested bounds are 107.75–108.13° E and
  53.165–53.325° N.
- The [INTAS morphometric survey](https://lin.irk.ru/intas_eng/morphometry.htm)
  reports a sounding of 1,642 m at 53° 14′ 59″ N, 108° 05′ 11″ E.
  The survey uses a 455.5 m reference lake level.

The mesh joins adjacent source cell centers and translates elevations by
455.5 m so the nominal lake surface is at Y = 0. A local equidistant cylindrical
projection centered at 107.94° E, 53.245° N uses a 6,378,137 m radius.
All axes are in metres, with no vertical exaggeration. Colors encode terrain
height and depth.

The model is a cut-away block. Only the grid rows from the row nearest the
sounding's latitude northward are kept, so the south (front) face is the
basin's true-scale depth profile through the sounding. Earth-coloured walls
drop from the terrain edges to a flat base 1.5 m below the deepest cell
(−1,643.5 m), and a translucent sheet and water columns mark the nominal lake
surface at Y = 0. The walls, base and water are display geometry; only the
terrain surface carries ETOPO heights.

The gold line is a display guide at the published sounding longitude, standing
just in front of the cut face (within half a grid row of the sounding latitude). It
extends 1,642 m down from the nominal surface, with constant screen-width
styling. The nearest ETOPO cell is at −1,184 m elevation, or 1,639.5 m below the
nominal surface. The crop's lowest cell is −1,188 m in the neighboring grid.
The grid and survey use different sampling and the 455.5 m level is a nominal
reference. The guide follows the published sounding and the terrain retains
the original grid heights. The listed depth calibrates model units to metres.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_relief.py --check
```

To reproduce the crops too, add `--tiles /path/to/tiles` with both original
GeoTIFFs present under the NOAA filenames.
