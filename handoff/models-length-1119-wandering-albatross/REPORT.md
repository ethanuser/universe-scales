# Length models for Wandering Albatross and Giant Pacific Octopus

Added two rotatable Length models. Both are dimensioned illustrations with
their measured span encoded directly in metres. The explorer identifies
which features are approximations. Giant Siphonophore remains photo-only.

## Values and descriptions

| Item | Previous value | Delivered value | Basis |
| --- | ---: | ---: | --- |
| Wandering Albatross | 3.7 m | 3.63 m | Wingtip-to-wingtip measurement reported for the male caught by the USNS *Eltanin* party in the Tasman Sea in 1965. [Record](https://www.guinnessworldrecords.com/world-records/69469-largest-wingspan-of-any-living-species-of-bird) |
| Giant Pacific Octopus | 4.3 m | 4.3 m | Upper end of Seattle Aquarium's 12–14 ft relaxed tip-to-tip range. Fourteen feet converts to 4.2672 m and rounds to 4.3 m. [Aquarium](https://www.seattleaquarium.org/animal/giant-pacific-octopus/) |
| Giant Siphonophore | 45.7 m | 47 m | The earlier listing converted a preliminary 150 ft announcement. The expedition overview's p. 62 gives the specific 47 m estimate along the outer turn of the spiral, inferred from an approximately 15 m diameter. [Expedition overview](https://tos.org/oceanography/assets/docs/34-1_ocean_exploration.pdf#page=66) |

Only Length was rebuilt. All 258 displayed IDs and the order of the items
were preserved. Exactly these three observations changed. The updated plaques
distinguish albatross wingspan from body length, octopus arm span from mantle
length, and siphonophore outer-turn length from full colony length.

## Models and reproducibility

- **Wandering Albatross**, 549,684 bytes and 28,256 triangles, CC BY 4.0.
  The wing outline comes from an open aerodynamic plan view, with chord
  widths fitted to the aspect ratio from measured Crozet birds. The torso
  and bill are constrained by measurements from Crozet and a Smithsonian
  field specimen. The loft, pose, and plumage approximate an adult male
  at the recorded span. [Model source note](../../content/visualizations/models/sources/measured-wandering-albatross.md).
- **Giant Pacific Octopus**, 1,300,040 bytes and 59,360 triangles, CC0.
  The two second-arm tips are 4.3 m apart. FAO's species description guides
  the arm-length ordering and the mantle and web proportions. The pose and
  small-scale contours are illustrative. The earlier preserved, folded CC0
  scan stays archived because the physical span of that specimen is unknown.
  [Model source note](../../content/visualizations/models/sources/measured-giant-pacific-octopus.md).

Both builds run offline against measurements transcribed in the builder.
The source notes pin the consulted geometry inputs and document the
illustrative choices.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py --check
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

## Giant Siphonophore

The outer-turn estimate constrains arc length and gives an approximate
diameter. The footage shows an irregular, moving spiral, and the final cruise
report still lists measurement as unfinished. The published data reviewed
here supply no calibrated full-colony centerline or anatomy for the Ningaloo
individual. The separate MBARI DeepPIV scans are from other observations.
Its *Praya dubia* and *Apolemia* scan examples also carry BY-NC-SA terms.
[Final cruise report](https://doi.org/10.5281/zenodo.11087799),
[MBARI Apolemia scan metadata](https://api.sketchfab.com/v3/models/2b6dca3f92a6462c822bcf70f486092d),
[MBARI Praya scan metadata](https://api.sketchfab.com/v3/models/1b68540b71fc435c92614963a022a00c).

## Checks

- Node suite passed, 283 tests.
- Python suite passed, 178 tests run with one existing skip.
- Scoped Length rebuild and dry run, dataset verification with
  `--skip-determinism`, status and version checks, and `git diff --check` passed.
- The content audit flagged the same three entries before and after the
  rebuild: Carbon Atom, Human Platelet and Very Large Telescope Mirror.
- The asset audit verified 274 self-contained GLBs and 284 exact-name matches.
  Both new GLBs reproduced byte for byte and matched the Length values.
- The vendored production GLTFLoader parsed both GLBs headlessly in Node.
  The orthographic rest projection is 1.000× the catalog span for both.
  CPU previews were inspected at rest, at an oblique angle, and from below.
- `model_lab.cjs shot` and `audit` stopped at the existing macOS
  MachPortRendezvous bootstrap permission error. Desktop and mobile WebGL
  rendering remain unverified in this worktree.

## Open questions

A calibrated full-colony reconstruction or synchronized camera views from
the Ningaloo dive could support a later siphonophore model. A whole spread-wing
albatross scan or a calibrated spread-arm octopus scan would support
specimen-specific detail beyond the current illustrations.
