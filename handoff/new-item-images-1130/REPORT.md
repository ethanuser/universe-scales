# New catalog images

Added an 800 × 500 JPEG and a 300 × 188 JPEG thumbnail for every displayed item in the brief. The 63 originals total 4.26 MB and the 63 thumbnails total 0.71 MB.

| Dimension | Sourced images | CC0 diagrams |
| --- | ---: | ---: |
| Absorbed Dose | 0 | 2 |
| Agricultural Density | 3 | 2 |
| Angle | 1 | 5 |
| Charge | 0 | 3 |
| Correlation | 0 | 2 |
| Disease Rarity | 0 | 2 |
| Event Rate | 3 | 4 |
| FLOPS | 3 | 1 |
| Historical Time | 4 | 4 |
| Jerk | 2 | 10 |
| Odor Concentration | 0 | 2 |
| Population Density | 8 | 0 |
| Specific Heat | 0 | 2 |
| **Total** | **24** | **39** |

The changes are limited to images, credits, the image builder and its typeface, and this handoff. Zero catalog value edits. The images use existing item names and IDs, so this pass requires zero dimension rebuilds or model registrations.

## Sources and interpretation

The per-dimension files in [images/credits](../../images/credits/) list every item, author, source URL, license, transformation and pair of output SHA-256 hashes. Imported photos and scientific imagery also have the exact download URL and input SHA-256. The diagrams cite their catalog measurement sources and use the same observations and rounding as the plaques.

- The M87* image uses the EHT reconstruction from the 2017 observations with a tighter crop and visible EHT Collaboration credit. The aberration and parallax cards exaggerate the viewing angles for legibility. [EHT release image](https://www.eso.org/public/images/eso1907a/)
- The agricultural and population photographs give geographic context. The agricultural ratio cards for Ecuador and Singapore plot the employment and arable-land inputs. The population cards for Indonesia, Nunavut, and Saudi Arabia show Jakarta, Iqaluit, and Riyadh respectively. [ILO modelled estimates](https://ilostat.ilo.org/databases/iloest/) [FAOSTAT arable land via the World Bank](https://data.worldbank.org/indicator/AG.LND.ARBL.HA)
- The Met tablet is a surviving example from about 3100–2900 BCE. The catalog dates the appearance of earlier writing to about 3300 BCE. Astrolabe Glacier is a modern East Antarctic outlet, and the Upper Michigan banded iron specimen illustrates the rock type. The Wonderwerk, Messinian and Sturtian cards show schematic evidence and mechanisms. [Met collection record](https://www.metmuseum.org/art/collection/search/327385) [NASA Astrolabe Glacier image](https://science.nasa.gov/earth/earth-observatory/astrolabe-glacier-and-unbalanced-ice-49860/) [Banded iron photograph](https://commons.wikimedia.org/wiki/File:MichiganBIF.jpg)
- Time-series cards for Jerk mark the rounded readings used in the catalog derivations. The lines between readings show the sampled change. The lane-change path and PX4 acceleration ramp are schematic. The Balder and N700 photos depict the coaster and train type. [Balder photo](https://commons.wikimedia.org/wiki/File:Balder_on_Liseberg.jpg) [N700 photo](https://commons.wikimedia.org/wiki/File:Shinkansen_N700.jpg)
- The Roadrunner photo shows team members in front of part of the installation and retains the source's original lettering. The Cray-2 image shows the NASA Ames machine from the benchmark record. [Roadrunner photo](https://commons.wikimedia.org/wiki/File:CSC_FF.jpg) [Cray-2 photo](https://commons.wikimedia.org/wiki/File:Cray_2_Supercomputer_-_AC87-0093-3.jpg)

## Rebuild

Run from the worktree root with the project venv. The normal build fetches missing photo inputs into a SHA-256-keyed cache under `/tmp/universe-scales-new-item-inputs`. Pass `--cache PATH` to use a different location. The offline check regenerates the CC0 diagrams and verifies the imported image hashes.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_new_item_images.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_new_item_images.py --check
```

The builder was checked with Pillow 12.3.0. It uses the checked-in Inter 4.1 subset at optical size 14 and weight 400 so the math symbols and unit labels render consistently. The upstream TTF SHA-256 is `4989b125924991b90d05b2d16e0e388c48f7d5bb8b30539bbf9c755278d0ccaf`. The subset and SIL Open Font License are in [scripts/assets/new_item_images](../../scripts/assets/new_item_images/). [Upstream Inter 4.1 font](https://raw.githubusercontent.com/rsms/inter/v4.1/docs/font-files/InterVariable.ttf)

## Checks

- Matched all 63 brief entries to displayed names and one credit record each. Exercised the site's thumbnail and full-image lookup for all 63 items against a local static server. All 126 HTTP HEAD requests resolved to the expected JPEGs.
- Decoded all 126 JPEGs, checked their dimensions and hashes, and reviewed every thumbnail in contact sheets at its native width. The largest original is 216 KB and the largest thumbnail is 26 KB.
- The offline image builder check passed for all 63 pairs. The Node suite passed all 326 tests. The Python suite ran 195 tests with one skip.
- The status build and its check passed. The version bump and version check passed with zero rewritten references. The offline asset verifier passed for 292 GLBs and 302 registry matches.
- The model lab audit was attempted. Chromium hit the documented macOS sandbox restriction at Mach-port registration and exited before rendering.

## Open questions

- The ASCI Red image is a Linpack milestone diagram. The Sandia archive has an identifiable photograph, and its reuse terms still need verification before it can replace the diagram. [Sandia archive](https://www.sandia.gov/labnews/2024/10/31/sandias-heritage-in-advanced-simulation-and-computing/)
- An openly licensed image of the REFLECT test flight or its specific Airdos T4 installation would be useful alongside the dose diagram. The paper supplies the cruise interval and silicon dose rate used here. [REFLECT detector comparison](https://doi.org/10.1016/j.radmeas.2020.106433)
