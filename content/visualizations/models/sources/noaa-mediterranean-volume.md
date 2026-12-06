# Mediterranean Sea volume (noaa-mediterranean-volume)

This model shows water above the [NOAA NGDC ETOPO1](https://cwcgom.aoml.noaa.gov/erddap/griddap/etopo180.html) seabed and below mean sea level, not the surrounding terrain. The archived grid is freely redistributable under the conditions in its NOAA metadata. Only submerged grid nodes in the connected Mediterranean basin are retained. Cuts near 6 W at Gibraltar, 40 N east of 26.2 E at the Dardanelles, and 31.1 N east of 31.9 E at Suez approximate the limits named in [IHO S-23 (1953), section 28](https://iho.int/uploads/user/pubs/standards/s-23/S-23_Ed3_1953_EN.pdf). This excludes the Sea of Marmara and Black Sea; no external digitized polygon is used.

Depths are the negative elevations at every twelfth ETOPO1 grid node (0.2 degrees). The boundary of the mesh crosses between sample centers; small islands, narrows, and shorelines are approximate. Disconnected, poorly resolved coastal water is omitted. The upper cap is flat, colored by the underlying depth. The lower surface and connecting sides close the volume. Horizontal coordinates use [Equal Earth](https://doi.org/10.1080/13658816.2018.1504949) on the WGS84 authalic sphere with central meridian 15 E. This preserves area apart from discretization; flattening the Earth's curvature does not preserve every distance. Depths are not exaggerated.

Direct grid integration gives 3.8408 million cubic kilometers; the compact mesh encloses 3.8271 million cubic kilometers before normalization. The [UNEP regional report](https://www.rac-spa.org/sites/default/files/meetings/nfp10/wg_359_inf_10_en.pdf) provides the separate catalog benchmark of 3.708 million cubic kilometers. The explorer applies one uniform length scale to match it: about 1.05% smaller in each direction. Mesh conversion is CC0.

```sh
curl -gfL 'https://cwcgom.aoml.noaa.gov/erddap/griddap/etopo180.csv0?altitude%5B(30):12:(46)%5D%5B(-7):12:(37)%5D' -o /tmp/med-etopo1.csv
./venv/bin/python scripts/build_mediterranean_bathymetry.py /tmp/med-etopo1.csv /tmp/mediterranean.glb
./venv/bin/python scripts/register_model.py handoff/area-volume-1126/mediterranean-volume.entry.json /tmp/mediterranean.glb --dimension volume
```

The converter pins the input by SHA-256. Expected output: 1,048,720 bytes, 35,020 triangles, SHA-256 `e794c114ebeae3ffd64b902d3891dff35d415b556d10990a0a8622a366c65f5a`.
