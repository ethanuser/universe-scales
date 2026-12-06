# Length model sourcing for three miniature vertebrates

All three entries retain their photos. MorphoSource lists exact-specimen whole-body data for the frog and bat under noncommercial terms. The hummingbird search yielded specimen records, field measurements and images. Those sources leave the bird’s three-dimensional exterior unresolved.

## Model candidates and reuse rights

Repository metadata checked on 2026-11-20.

| Item | Evidence and remaining requirement |
| --- | --- |
| Paedophryne Amauensis | The MorphoSource taxonomy facet resolves Paluh et al.’s legacy **media group** 35371 into two records for male paratype LSUMZ:Herps:95004. Both the whole-body CT stack `000065301` and its derived STL `000075318` are marked `restricted_download` and `CommercialUseNotPermitted`, with empty CC license fields. The CT record lists 0.00849864 mm spacing on all three axes. The mesh metadata does not specify whether the STL represents skin or skeleton. Blackburn Lab separately shows a view-only skeleton of this specimen on Sketchfab. With a compatible release, check that the surface includes the snout and vent and compare their span to the published **8.00 mm** for this specimen. [Taxonomy query](https://www.morphosource.org/api/media?f.taxonomy_name=Paedophryne%20amauensis), [CT metadata](https://www.morphosource.org/api/media/000065301), [STL metadata](https://www.morphosource.org/api/media/000075318), [Paluh et al., Dataset S1](https://github.com/dpaluh/edentulous_frogs/blob/0a7b9b317ed7534536ab5e07d83a3fb4097842e0/DatasetS1_dentition.xlsx), [Sketchfab skeleton](https://api.sketchfab.com/v3/models/1c5be391573e4753917239ab091f2a2a), [Rittmeyer et al., Table 1](https://doi.org/10.1371/journal.pone.0029797.t001) |
| Bumblebee Bat | MorphoSource’s `000170681` is the whole-body CT series for preserved male USNM 528306 that DigiMorph describes. The repository marks it open for download under noncommercial terms, with no CC license and Smithsonian NMNH as the rights holder. The scan has 1,782 slices, 0.021 mm slice spacing and a 20 mm reconstruction field. The other exact-taxon MorphoSource assets cover a skull, inner ear, wrist or ankle. A compatible release of the full volume would allow an exterior segmentation and a snout-to-rump measurement in the specimen’s preserved pose. [CT metadata](https://www.morphosource.org/api/media/000170681), [Taxonomy query](https://www.morphosource.org/api/media?f.taxonomy_name=Craseonycteris%20thonglongyai), [DigiMorph scan description](https://digimorph.geo.utexas.edu/specimens/Craseonycteris_thonglongyai/whole/) |
| Bee Hummingbird | MorphoSource returned zero media for the scientific name and the *Philodice helenae* and *Calypte helenae* combinations. Sketchfab returned zero results for *Mellisuga helenae* and *zunzuncito*. The Natural History Museum of Denmark’s DiSSCo record describes a preserved skin and reports no attached media. Clark and Kirkconnell measured wing, keel, bill and tail lengths, which do not determine the full shape. The exact-species commercial listing does not establish CC BY or CC0 reuse rights or specimen calibration. A released adult male exterior scan with the bill and tail tips intact would support the Length entry. [MorphoSource taxonomy query](https://www.morphosource.org/api/media?f.taxonomy_name=Mellisuga%20helenae), [DiSSCo record](https://api.dissco.eu/digital-specimen/v1/10.3535/H3S-Y41-XR4), [Field measurements](https://doi.org/10.1080/15594491.2026.2723669), [Commercial listing](https://3dmodels.org/es/3d-models/bee-hummingbird-hd/) |

## Length values and descriptions

| Item | Previous | Current | Evidence |
| --- | ---: | ---: | --- |
| Paedophryne Amauensis | 0.0077 m | 0.0077 m | The original description records 7.7 mm as the mean snout-to-vent length of seven males. The plaque distinguishes that mean from the 8.00 mm individual shown on the 17.91 mm dime. [Rittmeyer et al. (2012), Tables 1 and 5 and dime photograph](https://doi.org/10.1371/journal.pone.0029797) |
| Bumblebee Bat | 0.031 m | 0.031 m | The source now points directly to Hill and Smith’s account. On p. 1 it quotes Wood’s 29–33 mm head-and-body range and gives the 9.0–10.2 mm ear lengths. The listed length is the midpoint of the cited range. [Hill and Smith (1981)](https://zenodo.org/records/14819166) |
| Bee Hummingbird | 0.055 m | 0.055 m | The listed bill-tip-to-tail-tip length is the midpoint of the published adult male 5–6 cm range. The source locator now names Lawrie et al. The plaque cites the 10.6 mm male bill mean and the Cuban flower survey. [Lawrie et al. (2021), p. 45](https://ornneo.ornitologianeotropical.org/index.php/ornneo/article/view/947), [Clark and Kirkconnell (2026)](https://doi.org/10.1080/15594491.2026.2723669), [Dalsgaard et al. (2012)](https://digitalcommons.usf.edu/ornitologia_neotropical/vol23/iss1/14/) |

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

The descriptions and measurement metadata live in `dataset/raw/legacy_yaml/length.yaml` and `dataset/raw/config/legacy_overrides.json`. There is no model asset to rebuild. An openly licensed frog or bat volume would also require a calibration decision if the measured span of its individual specimen differs from the catalog’s representative length.

## Verification

- All 285 Node tests passed. Python ran 185 tests with one existing skip.
- The scoped rebuild dry run, dataset verifier with `--skip-determinism`, status and version checks, and `git diff --check` passed. The two SQLite copies match byte for byte and passed integrity and foreign-key checks.
- Compared with `HEAD`, all 258 Length display IDs and values match. The two frontend YAML copies and the Length bundle differ only on the three named items. Each changed JSONL export has exactly three revised records. The six photo and thumbnail files match `HEAD`.
- The asset verifier passed for 282 self-contained GLBs and 292 exact-name matches. The three species have no registry match. Model Lab audit and coverage both stopped at the existing sandbox denial of Chromium’s Mach port registration, before rendering.
