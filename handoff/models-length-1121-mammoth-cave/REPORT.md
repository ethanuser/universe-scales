# Length models for Mammoth Cave, Magellanic Stream and Putative Giant Arc

## Putative Giant Arc

Registered `lopez-giant-arc-absorbers.glb`, a 2,708-byte 3D point cloud of the
44 main and 11 secondary magnesium absorbers plotted by Lopez et al. The
builder extracts membership markers from the CC BY 4.0 accepted manuscript
and cross-matches them to the public JHU-SDSS DR7 and DR12 catalogs. One
sightline had two candidate redshifts. Only one reproduced the published
groups at the 95 Mpc linking distance. The model applies the discovery paper's
cosmology to the absorber redshifts, keeps one comoving Mpc per GLB unit on all
axes and draws the two groups in blue and amber. The outermost point pair is
886 Mpc apart. The ruler continues to use the discovery team's rounded sky
span of 3.3 billion light-years. The model note and plaque explain the
reported selection and the uncertainty over its physical association.
[Discovery paper](https://doi.org/10.1093/mnras/stac2204)
[CC BY manuscript](https://knowledge.lancashire.ac.uk/id/eprint/43480/)
[Absorber catalogs](https://www.guangtunbenzhu.com/jhu-sdss-metal-absorber-catalog)
[Reported rounded size](https://aas.org/sites/default/files/2024-01/AAS243_Thu2_AlexiaLopez.pdf)
[Simulation comparison](https://doi.org/10.1093/mnrasl/slaf021)

The [source note](../../content/visualizations/models/sources/lopez-giant-arc-absorbers.md)
records input URLs, hashes, credits, the catalog cross-match and the source of
every dimension. Rebuild offline from the bundled 55-row CSV with
`/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_giant_arc_model.py --register`.
Use `--check` in place of `--register` to compare GLB bytes, and
`--prepare-source /tmp/universe-giant-arc-inputs` with Astropy and PyMuPDF to
regenerate the CSV from the three pinned downloads.

## Mammoth Cave

The photograph remains the visualization. NPS lists 685 km of cumulative
passage length and 121 m of total relief. Its surveying notes describe a
station-to-station network, and the Cave Research Foundation documents a master
cartographic archive held with the park. The public mapping instructions and
visitor map describe or illustrate the survey. The public NPS GIS and PANGAEA
products supply surface geology and groundwater contours. None of the accessible
sources reviewed supplied an openly reusable three-dimensional passage network
covering the listed inventory.
[NPS Park Statistics](https://www.nps.gov/maca/learn/management/statistics.htm)
[NPS mapping method](https://www.nps.gov/maca/learn/cave-mapping.htm)
[Cave Research Foundation archive](https://cave-research.org/eastern/)
[NPS geologic GIS](https://catalog.data.gov/dataset/digital-geologic-gis-map-of-mammoth-cave-national-park-and-vicinity-kentucky-nps-grd-gri-m)
[PANGAEA groundwater data](https://doi.pangaea.de/10.1594/PANGAEA.931870)

## Magellanic Stream

The image remains the visualization. Nidever et al. mapped the trailing gas
over at least about 140 degrees of sky. Radio velocity provides its motion along
the line of sight. Mishra et al. obtained lower distance bounds in two regions,
and the 2026 FAST study resolves a small H I field in angle and velocity while
still treating distance as a parameter. Recent stellar candidates extend sampling
of the possible stellar counterpart. None of these datasets recover distances
along the full gaseous tail. Repaired the Markdown override that still showed
the older combined estimate for the stream and its Leading Arm. The live plaque
now matches the adopted 140-degree, 55 kpc illustrative arc of about 440,000
light-years and explains the distance limits.
[Nidever et al. (2010)](https://doi.org/10.1088/0004-637X/723/2/1618)
[Mishra et al. (2025)](https://arxiv.org/abs/2503.14368)
[Xiao et al. (2026)](https://arxiv.org/abs/2609.06090)
[Cavieres et al. (2026)](https://arxiv.org/abs/2611.15301)

## Dataset and checks

- Rebuilt Length only. All 258 display IDs and numeric values were preserved.
  The exported item comparison found changes only to the Magellanic Stream and
  Putative Giant Arc plaques. The registry comparison found one added entry.
- Node tests passed 285 of 285. Python discovery ran 187 tests with one existing
  skip and reported existing resource warnings in the neuron builder. The new
  tests check the two candidate groups, reject the alternate redshift at the
  ambiguous sightline and compare all GLB pair distances to an independent
  cosmological distance integration.
- The input CSV reproduced byte-for-byte from fresh checksum-verified downloads,
  and the offline GLB rebuild matched the registered bytes. Asset
  verification passed for 283 self-contained GLBs and 293 exact-name matches.
  Dataset verification with `--skip-determinism`, completeness, asset version
  and `git diff --check` passed.
- The production Three.js loader parsed both point clouds and applied the site's
  point sprites in Node. The rest-view width is 0.857 of the catalog ruler. CPU
  previews inspected at rest and a quarter turn show the groups and radial depth.
- Model lab `shot`, `audit` and `coverage` were blocked before page load by the
  macOS Chromium `MachPortRendezvous` permission error. Browser access was
  unavailable and the native Chrome fallback was denied. Production WebGL and
  mobile framing still need visual review.

## Open questions

- Can NPS or the Cave Research Foundation release a passage network with
  elevations and a documented total that matches the catalog inventory?
- Future gas distance constraints along more of the Magellanic Stream could
  support a spatial estimate of its full length.
- An author-released Giant Arc membership table could independently confirm the
  reconstruction of the published selection.
