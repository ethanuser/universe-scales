# Danyang-Kunshan Grand Bridge alignment

This is a geographic 3D model of the viaduct's horizontal alignment over the
surrounding landscape. China Railway Engineering Group gives a bridge length
of 164.851 km. China's National Railway Administration describes construction
of the Yangcheng Lake section, where the structure includes distinct beam
and arch spans. [Builder's inventory](https://www.crec.cn/web/cyyfw/jcssjs88/ql/index.html)
[Railway administration project report](https://source.nra.gov.cn/ztzl/hd/cxdh/cxcg/lbj/201705/t20170509_146864.shtml)

## Inputs and rights

- © OpenStreetMap contributors. [Relation 8663896](https://www.openstreetmap.org/relation/8663896),
  version 6, under [ODbL 1.0](../licenses/ODbL-1.0.txt). The full [OSM API extraction](https://api.openstreetmap.org/api/0.6/relation/8663896/full)
  was obtained on 2026-11-19. The ordered, machine-readable
  [track dataset](osm-danyang-kunshan-alignment/tracks.geojson) is distributed
  under ODbL. [Attribution and terms](https://www.openstreetmap.org/copyright)
- Six Copernicus GLO-90 elevation tiles from the 2021 AWS release. Terrain
  produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus
  Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European
  Union and ESA; all rights reserved.
  [Data archive and 2021 release](https://registry.opendata.aws/copernicus-dem/)
  [Licence](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf)
- Selected lake polygons from Natural Earth 1:10m v5.1.2, public domain.
  [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/)

Full download URLs and SHA-256 values for all eight originals and the three
derived inputs are in [provenance.json](osm-danyang-kunshan-alignment/provenance.json).

## Geometry and display

- All 69 railway bridge ways join by shared node IDs into two complete chains,
  with 705 and 555 vertices respectively. Their spherical geodesic sums are
  164.7446 and 164.7423 km, with about 156.94 km between the ends of each.
  The mapped west ends lie near 119.6694° E, 32.0147° N and east ends near
  121.1185° E, 31.3284° N. OSM gives the plan coordinates of the two tracks.
- The open terrain mesh samples the 3-arcsecond elevation product into a
  73 by 129 vertex grid over 119.54° to 121.24° E and 31.18° to 32.11° N.
  It retains DSM heights above the EGM2008 geoid, at a vertical gain of 1.
  A local east/up/south frame on a 6,371.0088 km sphere retains Earth curvature.
  The aperture spans roughly 162 km east-west and 103 km north-south.
- The red line and its pale outline are cartographic symbols, painted onto
  the terrain texture at the original mapped coordinates. The two tracks merge
  visually at this scale. Lake colors are geographic context. Deck height,
  deck width, pier geometry and the layout of individual spans would require
  engineering geometry for the viaduct. The separate straight ruler uses
  164.851 km, the total length published by the builder, and the
  model uses 164.851 coordinate units for that catalog value.

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_danyang_bridge.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_danyang_bridge.py --check
```

Normal builds use the pinned subsets offline. The first command registers
through `scripts/register_model.py` and the second checks byte reproducibility.
To regenerate the subsets from the original checksum-pinned inputs, add
`--prepare /tmp/danyang-kunshan-source`. The OSM API URL supplies a live
snapshot, so an upstream revision requires the cached original XML for this
preparation. The checked-in GeoJSON preserves the two tracks for offline
rebuilds.
