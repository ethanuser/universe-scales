# Length insect models

Added two specimen-based GLBs and updated the sources and descriptions for all three Length items. The models match the listed body length or wingspan. The model notes identify the approximate depth and pose assumptions. Length model coverage is 239 of 258.

## Values and evidence

| Item | Previous | Current | Basis |
| --- | ---: | ---: | --- |
| Titan Beetle | 0.170 m | 0.155 m | Body length of the male photographed for Figure S1, measured in sections 2.1 and 3.1. The model uses this individual. [Kodrík et al., 2020](https://doi.org/10.3390/insects11020120) |
| Queen Alexandra's Birdwing | 0.260 m | 0.260 m | Representative tip-to-tip span for a large female. [Ackery, 1997, p. 11](https://natsca.org/files/publications/The_Biology_Curator_Issue_08.pdf#page=11) |
| Meganeura | 0.700 m | 0.700 m | Estimated span for *Meganeura monyi* from Commentry, France. The description now compares it with the birdwing correctly. [MNHN specimen MNHN-F-R51142](https://www.mnhn.fr/fr/meganeura-monyi-libellule-geante) |

The raw Length YAML holds the edited plaques and source URLs. The legacy overrides record the original units, conversions and source locators. The scoped Length rebuild preserves all 258 display IDs and updates context in two writer packets that reference the beetle value.

## Models

- `titan-beetle-morphology.glb` is 554,564 bytes with 20,624 triangles. The body and appendages follow the photographed outlines of the measured male. The source provides the 155 mm body length and views of the dorsal, ventral and front surfaces. The rounded cross-sections and appendage depths are approximate. [Source note](../../content/visualizations/models/sources/titan-beetle-morphology.md)
- `queen-alexandra-birdwing-specimen.glb` is 659,664 bytes with 15,700 triangles. It uses both sides of NHMUK013602433, including the distinct underside markings. The photographs give a projected span near 21 cm. The mesh uniformly scales those proportions to the independently reported 26 cm span. The body depth and the small offset between wing layers are illustrative. [Source note](../../content/visualizations/models/sources/queen-alexandra-birdwing-specimen.md)

Both models include CC BY 4.0 attribution. Each source note lists the pinned original files, the measurements and the reconstruction method. The builder registers through `scripts/register_model.py`. The tested toolchain was Python 3.13.5, NumPy 2.5.3, Pillow 12.3.0, SciPy 1.18.1 and Poppler 26.10.0. Run it from the repository root with Poppler `pdfimages` on `PATH`.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --check
```

## Meganeura

Meganeura keeps its photo. The Commentry material preserves incomplete wings and body fragments, so the museum’s 70 cm estimate anchors one length. The 2024 research abstract describes a new reconstruction using seven specimens and morphometrics, but gives no reusable full-wing geometry. The older Brongniart wing reconstruction was criticized in Carpenter’s redescription. The Cardiff and Paris museum replicas are documented, but no downloadable CC0 or CC BY mesh was found. Downloadable Sketchfab candidates include commercial-model reuploads and meshes without a source for their anatomy. [MNHN catalog and Carpenter reference](https://science.mnhn.fr/institution/mnhn/collection/f/item/r51142?listIndex=321) [Oyama et al., 2024 meeting abstract](https://palass.org/sites/default/files/2025-06/annual_meeting_2024_abstracts_programme.pdf#page=142) [Cardiff reconstruction](https://blogs.cardiff.ac.uk/bioimaging/in-focus-winging-it-in-paleobiology-strange-tails-from-a-strange-time/) [MNHN reconstruction](https://isyeb.mnhn.fr/fr/actualites/les-libellules-geantes-du-paleozoique-sont-elles-encore-parmi-nous-4450)

The open question is whether the recent specimen scans and reconstructed wing outlines will be released with reuse rights. A calibrated lateral or 3D specimen series would also improve depth for either living insect, particularly a measured 26 cm birdwing.

## Verification

- Node suite passed all 283 tests. Python ran 180 tests with one existing skip, including two new tests of actual GLB extents and registry calibration.
- `build_specimen_insect_models.py --check` rebuilt both GLBs byte for byte after fetching the pinned originals into an empty cache. `fetch_model_assets.py --verify` passed for 274 GLBs and 284 exact-name matches.
- Scoped Length rebuild and dry run passed. `verify_dataset.py --skip-determinism` passed. SQLite copies match and pass integrity and foreign key checks. Only the three named observations and their content changed, with two derived writer packet neighbor references refreshed. `build_status.cjs --check`, `bump_versions.py --check` and `git diff --check` passed.
- Full Length model lab audit loaded 239 models with no page errors. The 11 warnings match the baseline from HEAD exactly. Review loaded both new assets at rest and through rotation. The resting whole-mesh extent is 1.16 times the listed body length for Titan Beetle because the antennae protrude, and 1.00 times the listed span for the birdwing. Production explorer checks passed at 1,280 px and 393 px with the centimeter ruler. The desktop sandbox required the temporary single-process ANGLE Chromium launcher.
