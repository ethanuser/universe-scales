# Halley's Comet Orbit — model source and limitations

JPL SBDB heliocentric osculating ellipse for 1P/Halley, at the returned 1968 epoch; the ruler measures the entire major axis, not a Sun-to-comet radius or traveled path. Faint Earth/Jupiter ellipses are JPL J2000 reference orbits for context. This is a static two-body orbital diagram, not a current comet position or a full N-body trajectory. The Sun and endpoint dots are enlarged location markers, not true body diameters.

## Scientific and geometric basis

The pinned API response gives epoch JD 2439875.5 TDB (20 January 1968), a = 17.92863504856923 AU, e = 0.9679359956953211, and full orientation elements. The major axis is 2a, about 35.85727 AU or 5.364171255647e12 m. The builder divides all coordinates by that span, making the perihelion-to-aphelion ruler exactly one model unit. The Sun is at the focus. The Earth–Moon barycenter and Jupiter reference ellipses use J2000 elements from [JPL Table 1](https://ssd.jpl.nasa.gov/planets/approx_pos.html).

## Source, credit and rights

- Source: [https://ssd-api.jpl.nasa.gov/doc/sbdb.html](https://ssd-api.jpl.nasa.gov/doc/sbdb.html)
- Credit: NASA/JPL Solar System Dynamics; diagram by Universe Scales
- Rights: U.S. public-domain NASA media/data; credit the named science teams; [source terms](https://www.nasa.gov/nasa-brand-center/images-and-media/).
- Download: [https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=1P&full-prec=1](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=1P&full-prec=1)
- Original SHA-256: `69353b4bb9ea975e250afa996b3da776b7db17096b534065982a872ff85bde54` (4,092 bytes).
- Additional rights record: [space3d2-rights.md](../licenses/space3d2-rights.md).

## Reproduction and review

Run `./venv/bin/python scripts/build_space3d2_models.py --only orbits` from the repository root. The builder checks the pinned inputs under `content/visualizations/models/sources/space3d2/` before registering both orbit models.

Units and calibration are recorded in the final entry JSON under `handoff/space3d2/`. Original sphere/Roche geometry uses km; small-body meshes retain source km; orbit coordinates preserve their AU relationships before a uniform catalog-reference conversion. Nominal solar radius and AU conversions follow [IAU 2015 B3](https://arxiv.org/html/1510.07674v1) and [JPL constants](https://ssd.jpl.nasa.gov/astro_par.html).

CPU rest and quarter-camera previews are in `handoff/space3d2/previews/`. These are orthographic approximations, not WebGL/material, production explorer, mobile or model-lab approval. See `handoff/space3d2/REPORT.md` for the exact checks and outstanding integration work.
