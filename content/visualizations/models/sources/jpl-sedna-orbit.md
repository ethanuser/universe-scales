# Sedna Aphelion — model source and limitations

JPL SBDB heliocentric osculating ellipse for Sedna at the pinned 2026 epoch. The ruler runs from the Sun’s focus to aphelion, about 1,011 AU in this solution. The diagram is a two-body snapshot and its Sun and endpoint dots are enlarged location markers.

## Scientific and geometric basis

The pinned source solution is epoch JD 2461200.5 TDB (9 June 2026), a = 543.7195289104732 AU, e = 0.8598824585187618. The aphelion distance Q = a(1 + e) is 1011.254414174674 AU, about 1.512815071e14 m. The builder divides all coordinates by that distance, so the focus-to-aphelion ruler is exactly one model unit. The ellipse describes the orbit fitted at the stated epoch.

## Source, credit and rights

- Source: [https://ssd-api.jpl.nasa.gov/doc/sbdb.html](https://ssd-api.jpl.nasa.gov/doc/sbdb.html)
- Credit: NASA/JPL Solar System Dynamics; diagram by Universe Scales
- Rights: U.S. public-domain NASA media/data; credit the named science teams; [source terms](https://www.nasa.gov/nasa-brand-center/images-and-media/).
- Download: [https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=90377&full-prec=1](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=90377&full-prec=1)
- Original SHA-256: `9073e7e92d11f68758a0275e3b766f857647859d313aa2d2d5c4af488fa17152` (3,255 bytes).
- Additional rights record: [space3d2-rights.md](../licenses/space3d2-rights.md).

## Reproduction and review

Run `./venv/bin/python scripts/build_space3d2_models.py --only orbits` from the repository root. The builder checks the pinned inputs under `content/visualizations/models/sources/space3d2/` before registering both orbit models.

Units and calibration are recorded in the final entry JSON under `handoff/space3d2/`. Original sphere/Roche geometry uses km; small-body meshes retain source km; orbit coordinates preserve their AU relationships before a uniform catalog-reference conversion. Nominal solar radius and AU conversions follow [IAU 2015 B3](https://arxiv.org/html/1510.07674v1) and [JPL constants](https://ssd.jpl.nasa.gov/astro_par.html).

CPU rest and quarter-camera previews are in `handoff/space3d2/previews/`. These are orthographic approximations, not WebGL/material, production explorer, mobile or model-lab approval. See `handoff/space3d2/REPORT.md` for the exact checks and outstanding integration work.
