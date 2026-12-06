# Length model source review for Meganeura, Giant Siphonophore and Dinkinesh

2026-11-20. Updated the three Length plaques and clarified the siphonophore
and Dinkinesh source traces. The evidence reviewed supports the catalog
measurements. The three items continue to use their existing still visuals.

## Meganeura

The Muséum national d’Histoire naturelle reports an estimated 70 cm wingspan
for the Commentry fossil MNHN-F-R51142. The museum catalog identifies the
specimen as the lectotype. The CC0 Dryad download is reflectance imaging of
the right wings, assembled from photographs under 54 lighting directions.
It reveals preserved veins under changing light and supplies no whole-animal
surface coordinates. [Museum estimate](https://www.mnhn.fr/fr/meganeura-monyi-libellule-geante)
[Specimen record](https://science.mnhn.fr/institution/mnhn/collection/f/item/r51142?listIndex=321)
[Research images and methods](https://doi.org/10.5061/dryad.2547d7wwx)

Oyama, Bardin and Béthoux report studying seven specimens using methods
including surface scanning. They used related fossils to reconstruct the
complete forewing and hindwing, and their abstract supplies no reusable
geometry. The museum documents a life-size reconstruction without
a downloadable mesh or mesh license. A wing-only fossil surface would
depict a fragment of the specimen, and the 70 cm estimate alone cannot
calibrate the missing anatomy. The Length visual is a photograph of the
cited fossil. [Wing reconstruction abstract, pp. 140-141](https://palass.org/sites/default/files/2025-06/annual_meeting_2024_abstracts_programme.pdf#page=142)
[Museum reconstruction](https://isyeb.mnhn.fr/fr/actualites/les-libellules-geantes-du-paleozoique-sont-elles-encore-parmi-nous-4450)
[Fossil photograph](https://commons.wikimedia.org/wiki/File:Meganeura_monyi_MNHN_R51142_1.jpg)

## Giant Siphonophore

The expedition announcement supplied about 150 ft, which converts to
45.72 m. Guinness identifies the estimated section as the outer turn
and gives about 47 m. The plaque now says about 46 m, consistent with
the announcement and the catalog’s 45.7 m conversion. The expedition
report leaves total length unresolved. It records an *Apolemia* sp.
sample during dive S0337 at 627 m and shows the colony in Figure 36.
The cruise archive lists imagery and ROV navigation logs. A single view
or a traced spiral lacks the depth and motion information needed to
recover the stem’s three-dimensional path. [Expedition announcement](https://schmidtocean.org/new-species-discovered-during-exploration-of-abyssal-deep-sea-canyons-off-ningaloo/)
[Final report, Table 6 and Figure 36](https://doi.org/10.5281/zenodo.11087799)
[Cruise data index](https://schmidtocean.org/cruise/illuminating-biodiversity-of-ningaloo-canyons/)
[Outer-turn estimate](https://www.guinnessworldrecords.com/world-records/500063-longest-siphonophore)

The MBARI DeepPIV *Apolemia lanosa* scan captures a different animal off
San Diego under CC BY-NC-SA. The Length visual shows the approximate
measurement on an illustrative spiral. A true-scale model needs
calibrated, synchronized views or measured coordinates of the same
Ningaloo colony. [MBARI scan and terms](https://sketchfab.com/3d-models/deeppiv-3dr-string-siphonophore-apolemia-2b6dca3f92a6462c822bcf70f486092d)

## Dinkinesh

Bierhaus et al. report maximum dimensions of 910 × 870 × 716 m and a
738 m volume-equivalent diameter. Preusker et al. report about 45%
stereo coverage, increasing to about 60% with limb constraints. The
revised solution uses departure light curves and physical constraints
to refine the unseen surface. The plaque now distinguishes the longest
dimension from the diameter of a sphere with the same volume.
[Bierhaus et al. (2025), section 2.2 and Figure 3](https://doi.org/10.3847/PSJ/ae1968)
[Preusker et al. (2024)](https://doi.org/10.5194/epsc2024-963)

Lyster et al. describe downsampling the Lucy shape to 1,266 facets
at roughly 35 m resolution for TEMPEST. The historical TEMPEST STL
matches that facet count and has a volume-equivalent diameter of 737.51
in its file coordinates. Its axis-aligned spans are 840.49 × 888.59 ×
718.49 coordinate units. This is strong evidence that the STL is the
thermal-study derivative. The exact upstream mesh version and frame
are undocumented in the STL. A subsequent commit removed the STL and
its configuration. The conference abstract is CC BY 4.0, while TEMPEST’s
license describes software and documentation. The mesh itself has no
verified CC BY or CC0 grant. [Lyster et al. (2025), The Thermal Model](https://doi.org/10.5194/epsc-dps2025-546)
[Historical STL](https://github.com/duncanLyster/TEMPEST/blob/7df4c88063ebe811cbdd25b97c19f85559607459/data/shape_models/dinkinesh.stl)
[Removal commit](https://github.com/duncanLyster/TEMPEST/commit/2651aa8b236cff2303d90d61cb62c88d523dfe3f)
[TEMPEST license](https://github.com/duncanLyster/TEMPEST/blob/main/LICENSE.md)

Levison et al. identify the Planetary Data System as the intended mesh
archive. The mission index lists Dinkinesh imaging, and NAIF’s public
Lucy DSK directory lists only a Donaldjohanson shape. Dinkinesh needs a
licensed numerical release that documents the coordinate frame and the
surface inferred beyond the image coverage. [Levison et al. data availability statement](https://arxiv.org/html/2406.19337v1)
[PDS mission index](https://pds-smallbodies.astro.umd.edu/data_sb/missions/lucy/index.shtml)
[NAIF Lucy shape kernels](https://naif.jpl.nasa.gov/pub/naif/LUCY/kernels/dsk/)

## Catalog and rebuild

| Item | Previous value | Current value | Basis |
| --- | ---: | ---: | --- |
| Meganeura | 0.7 m | 0.7 m | MNHN estimate of 70 cm across the wings |
| Giant Siphonophore | 45.7 m | 45.7 m | Approximate 150 ft along the outer turn |
| Dinkinesh | 738 m | 738 m | Revised Lucy model’s volume-equivalent diameter |

The scoped rebuild refreshed the Length data and its exported records.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

## Checks

- Node passed all 285 tests. Python ran 185 tests with one existing skip.
- The scoped Length dry run, dataset verification with `--skip-determinism`,
  asset verification, status check and version check passed. Asset verification
  covered 282 registry entries and 292 exact-name matches.
- The three Length frontend exports preserve all 258 display IDs, values
  and ordering. Only the three requested entries changed. Shared JSONL
  changes are confined to their observation, content, writer and subject
  records.
- `node scripts/model_lab.cjs audit` was blocked before rendering. The
  macOS sandbox denied Chromium’s Mach port registration.
