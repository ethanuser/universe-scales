# Lake Tahoe Water Volume

- **Geometry:** [USGS Digital Data Series 55 bathymetry grid](https://pubs.usgs.gov/dds/dds-55/pacmaps/lt_data.htm), by the Pacific Seafloor Mapping Project. The [survey report](https://pubs.usgs.gov/publication/ofr98509) describes acquisition in August 1998 and the 1,899 m reference lake level. The grid is an elevation raster, not an image or a grid of positive depths.
- **Catalog quantity:** USGS [Water Supply Paper 1972, table 1](https://pubs.usgs.gov/wsp/1972/report.pdf) gives roughly 40 trillion US gallons. The catalog retains its rounded 151 km³ estimate. The 1998 grid and historical estimate are independent.
- **Rights:** [USGS-produced data are in the U.S. public domain](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits). Mesh conversion and depth coloring are CC0. No third-party imagery is included in the mesh.

The 10 m UTM grid covers 465.03 km² and integrates to 154.47 km³ below its
reference level, over valid cells only. Unsurveyed shallows are not filled.
For the web mesh, aggregate depths in 240 m blocks; clip the footprint along
the 50% wet-coverage boundary and drop six disconnected surface triangles.
The surface is capped at water level, with actual depth proportions and a
color ramp showing depth through the cap. The result encloses 154.44 km³
before rendering. The explorer normalizes enclosed volume to 151 km³ using
a uniform factor of about 0.9925, not a separate vertical adjustment.
Do not use its generalized shoreline for navigation.

## Reproduce

```sh
curl -fL https://pubs.usgs.gov/dds/dds-55/pacmaps/exports/lt_bathy.e00.gz -o /tmp/lt_bathy.e00.gz
./venv/bin/python scripts/build_tahoe_bathymetry.py /tmp/lt_bathy.e00.gz /tmp/usgs-lake-tahoe-volume.glb --images /tmp/tahoe-images
node scripts/mesh_volume.mjs /tmp/usgs-lake-tahoe-volume.glb
```

The builder pins the compressed grid hash. The vendored loader audit reports
one connected, consistently oriented shell, with no open edges.
The optional JPEG and thumbnail show the original grid's depth below 1,899 m,
without the explorer's volume scaling or mesh simplification.
