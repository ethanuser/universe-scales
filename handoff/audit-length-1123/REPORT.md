# Length rigor audit

The audit covers the 258 displayed Length observations, including Draft and Developed entries. Across all attempts in this worktree, 63 plaques were revised, 91 main measurement links were replaced, and 97 measurement qualifier sets were revised. The count of displayed observations citing Wikipedia as their main measurement source went from 87 to zero. Display names, IDs and unit conversions are preserved. The pass focused on weak links, mismatched measurement definitions, and image provenance. The Length pipeline was rebuilt on its own.

## Value changes

All values are in meters.

| Item | Previous | Revised | Basis |
| --- | ---: | ---: | --- |
| Tardigrade | 0.000500 | 0.000152 | Body length of the fixed, dried *Hypsibius exemplaris* specimen in the explorer's nano-CT reconstruction, excluding the last pair of legs. [Gross et al., specimen preparation and dimensions](https://doi.org/10.1186/s40851-019-0130-6) |
| Ever Given | 399.94 | 399.98 | Length overall as recorded in the vessel certificates and class records. The original model already uses this length. [Panama Maritime Authority investigation R-026-2021-DIAM, Table 1](https://gcaptain.com/wp-content/uploads/2023/07/Final-Investigation-Report-Ever-Given-23-March-2021.pdf) |
| Mount Thor Cliff | 1,200 | 1,250 | Approximate height of the main west face, as reported by climbers of the adjoining flank. The terrain uses the same scale in all axes. [Absolute End expedition report](https://publications.americanalpineclub.org/articles/12200325300/North-America-Canada-Baffin-Island-Mt-Thor-Absolute-End) |
| Panama Canal | 82,000 | 80,000 | Canal Authority's approximate Atlantic-to-Pacific navigation distance. [Panama Canal Authority](https://pancanal.com/en/history-of-the-panama-canal/) |
| Earth's Inner Core | 2,442,000 | 2,443,000 | Twice the Preliminary Reference Earth Model's solid inner-core radius of 1,221.5 km. The registered cutaway already uses this diameter. [Dziewonski and Anderson, PREM](https://doi.org/10.1016/0031-9201(81)90046-7) |
| Contiguous US Longest Distance | 4,509,000 | 4,417,216 | Longest tested great circle inside the 1:10m boundary between sampled Washington and Florida endpoints, rounded to the nearest meter for calibration. [Natural Earth boundary data](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/), [method and endpoints](../../content/visualizations/models/sources/route-models.md#contiguous-us-great-circle) |

## Measurement definitions and sources

- The 45 µm cone measurement is the foveal outer segment in the human microscopy study. The gold portion of the illustration now sets the scale. The rest of the cell is illustrative. [Anderson and Fisher](https://labs.mcdb.ucsb.edu/fisher/steven/pubs/Anderson%26Fisher-1979.pdf), [model note](../../content/visualizations/models/sources/bio3d2-cone.md)
- Water's 2.75 Å is an effective diameter in a liquid-water model. A gas-phase bond diagram illustrates molecular geometry separately. The glucose and small-protein plaques identify specific structural examples, one alpha-D-glucopyranose conformer and sperm whale myoglobin. [Effective water diameter, Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC4265039/), [PubChem CID 79025](https://pubchem.ncbi.nlm.nih.gov/compound/79025), [PDB 1MBN](https://www.rcsb.org/structure/1MBN)
- Orion Arm and Large Magellanic Cloud use stated map windows of about 3,500 and 32,000 light-years respectively. For Alpha Centauri A–B, twice the Mt John team's 23.4 au semimajor axis gives the existing catalog value. The model uses elements from an independent fit with a diameter about 1.6% greater. [Edenhofer et al. dust reconstruction](https://arxiv.org/abs/2308.01295), [van der Marel star counts](https://arxiv.org/abs/astro-ph/0105340), [Mt John project](https://spcs.canterbury.ac.nz/~physacp/alphacen.html), [model fit](https://arxiv.org/abs/1601.01636)
- Other updates identify the date of Jupiter's Great Red Spot width, the F ring convention for Saturn's rings, and which part of the old Oort Cloud estimate supplies the diameter. Source figures and locators live in the Length overrides and generated traces. [Juno](https://www.nasa.gov/image-article/jupiters-great-red-spot-swallows-earth/), [NASA PDS ring data](https://pds-rings.seti.org/saturn/saturn_rings_table.html), [NASA Oort Cloud overview](https://science.nasa.gov/solar-system/oort-cloud/facts/)

## Images and models

- Rebuilt 65 full-size JPEGs and thumbnails, comprising 37 explanatory illustrations and 28 credited imports. Examples include a scale comparison for the Burj Khalifa, an open-wing monarch, bare actin, a ground-state hydrogen density diagram, the actual traced rat neuron, and distance diagrams with enlarged body glyphs. The Oort Cloud diagram shows the selected outer diameter of 200,000 au. Original art, import licenses and attributions are in the [Length credit register](../../images/credits/length.json). Download URLs and SHA-256 digests live in [the image manifest](image_inputs.json). The two renders use repository GLBs pinned in the image builder. Removed two unused, uncredited image pairs for the older Light Years and Neutrino names. Their displayed successors have credited assets.
- Rebuilt the 485 kB contiguous U.S. route GLB with its corrected ruler and a vertical gain of one. The pinned route, base-map data and tile digests are documented in [the route model note](../../content/visualizations/models/sources/route-models.md#contiguous-us-great-circle). The draw width and lift of the path make it legible above the terrain. An offline regression ties the ruler and catalog value to the calculated geodesic.
- The cone redesign changes which segment calibrates the existing mesh. The surveyed Mount Thor terrain and the Panama Canal terrain keep their original vertices. Both registry references now match the current catalog. Tardigrade, Ever Given and inner-core geometry already matched the corrected measurements.

## Rebuild

Run from the worktree root with the project Python interpreter at
`/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python`.

```sh
python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python handoff/audit-length-1123/rebuild_images.py
python handoff/audit-length-1123/rebuild_images.py --check
python scripts/build_route_models.py usgc \
  --geometry content/visualizations/models/sources/routes/contiguous-us-great-circle.geojson \
  --land content/visualizations/land.geojson \
  --cache /tmp/us-route-tiles --output /tmp/us-route-build
cmp /tmp/us-route-build/contiguous-us-great-circle.glb content/visualizations/models/contiguous-us-great-circle.glb
python3 scripts/bump_versions.py
```

## Checks

- Node passed 285 tests. Python ran 190 tests with one existing skip. The cone and tardigrade handoff fixtures were synchronized with their registry entries to fix the initial Python failure.
- Dataset verification with `--skip-determinism`, Length rebuild dry run, completeness and version checks passed. The two frontend YAML copies match. SQLite passed integrity and foreign-key checks. The three shared observation and writer exports each preserve 2,285 non-Length rows byte for byte. The Length content audit counted 29 plaques below its 55-word threshold. Each spans 47–54 words.
- Model asset verification passed for 283 GLBs and 293 exact-name matches. The route and cone builders reproduced the GLBs byte for byte. CPU previews showed the route, ruler and cone segment. The production-browser lab stopped at Chromium launch because macOS denied Mach-port registration, so production WebGL rendering remains unverified.
- All JPEG pairs and credits reproduced. Thumbnail review caught unsupported dash and exponent glyphs, a closed-wing monarch and a low-visibility tower photo. These were corrected.

## Open questions

- The contiguous U.S. path is a sampled result using generalized shorelines. Higher-resolution endpoints and a definition of inclusions such as estuaries and tidal flats would support a more precise geographic claim.
- The Panama Canal terrain still has its documented pre-existing 8× height exaggeration. The authority measurement follows the navigation route and differs from the length of the scene's straight chord.
- The visual protein example is insulin while the length reference uses myoglobin. Several other older visuals represent a particular specimen or convention independently of the main marker. Definitions and provenance have been clarified where those differences were identified.
- Measurement sources now use papers, public data, technical bodies and institutional records. A few approximate or historical values still depend on institutional summaries, especially where multiple definitions are in use.
