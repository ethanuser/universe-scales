# Length models for three miniature vertebrates

Paedophryne Amauensis, Bumblebee Bat and Bee Hummingbird retain their photos. The available material did not establish a downloadable, openly licensed whole-body surface for any of the three. The Length entries now cite published measurements and explain what each length measures.

## Model sourcing

| Item | Evidence and remaining requirement |
| --- | --- |
| Paedophryne Amauensis | Blackburn Lab's CT-derived skeleton of paratype LSUMZ 95004 is view-only, with no reuse license shown. Paluh et al.'s dataset lists exact MorphoSource media record 35371 for the same specimen. The record returned a browser challenge, so its media type, completeness, download access and license could not be verified. The Florida Museum's general policy restricts its data to noncommercial use. An admissibly licensed scan would also need a way to locate the vent and calibrate the specimen's 8.00 mm snout-to-vent length. The 7.7 mm display value is the male series mean. [Blackburn Lab model metadata](https://api.sketchfab.com/v3/models/1c5be391573e4753917239ab091f2a2a), [Paluh et al. dataset](https://github.com/dpaluh/edentulous_frogs/blob/0a7b9b317ed7534536ab5e07d83a3fb4097842e0/DatasetS1_dentition.xlsx), [MorphoSource record](https://www.morphosource.org/Detail/MediaDetail/Show/media_id/35371), [Florida Museum policy](https://www.floridamuseum.ufl.edu/digital-lab/digital-data-policies/morphosource-digital-data-policy/) |
| Bumblebee Bat | DigiMorph identifies a whole-specimen scan of USNM 528306 with 0.021 mm coronal slice spacing and a 20 mm reconstruction field. It lists both STL and CT data as unavailable and restricts reuse of its display media. The Natural History Museum photogrammetry in Giacomini's study concerns skull shape. A full exterior volume or mesh with documented snout-to-rump calibration and redistribution rights is still needed. [DigiMorph whole specimen](https://digimorph.geo.utexas.edu/specimens/Craseonycteris_thonglongyai/whole/), [DigiMorph terms](https://digimorph.geo.utexas.edu/aboutdigimorph.phtml), [Giacomini thesis, Appendix G](https://researchonline.ljmu.ac.uk/id/eprint/12640/1/2020giacominiphd.pdf) |
| Bee Hummingbird | The Natural History Museum of Denmark's CC0 digital specimen is a catalog transcription with no attached geometry in the DiSSCo record. The exact-species commercial mesh is sold under terms that prohibit standalone redistribution. Searches by scientific name, taxonomic synonyms and common name did not yield an admissible adult male body surface including bill and tail. [DiSSCo specimen metadata](https://api.dissco.eu/digital-specimen/v1/10.3535/H3S-Y41-XR4), [Commercial model and license](https://3dexport.com/3d-model-hummingbird-156651) |

## Length values and descriptions

| Item | Previous value | Current value | Basis |
| --- | ---: | ---: | --- |
| Paedophryne Amauensis | 0.0077 m | 0.0077 m | Reported 7.7 mm mean snout-to-vent length for seven males. Table 1 lists individual measurements and Table 5 reports the mean. [Rittmeyer et al. (2012)](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0029797) |
| Bumblebee Bat | 0.031 m | 0.031 m | Midpoint of the 29–33 mm head-and-body range in Hill and Smith, p. 2, citing Wood (1976). [Hill and Smith (1981)](https://zenodo.org/records/14819166) |
| Bee Hummingbird | 0.055 m | 0.055 m | Midpoint of the 5–6 cm male overall length range in the introduction. [Lawrie et al. (2021), p. 45](https://ornneo.ornitologianeotropical.org/index.php/ornneo/article/download/947/pdf/0) |

- The frog plaque uses the original description's dime photograph and call observations. The photo specimen is 8.00 mm long and the dime is 17.91 mm across. [Rittmeyer et al., Table 1 and Figure 2](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0029797)
- The bat plaque uses Hill and Smith's ear measurements and field observations of dusk emergence and insect hunting. [Hill and Smith](https://zenodo.org/records/14819166), [Pereira et al.](https://doi.org/10.1017/S0030605306001268), [Surlykke et al.](https://marinebioacoustics.wordpress.com/wp-content/uploads/2018/11/27-surlykke-et-al-1993-hog-nosed-bat-thailand.pdf)
- The hummingbird plaque uses a male bill mean of 10.6 mm and surveys of flowers visited by the bird and by insects. [Clark and Kirkconnell](https://doi.org/10.1080/15594491.2026.2723669), [Dalsgaard et al.](https://digitalcommons.usf.edu/ornitologia_neotropical/vol23/iss1/14/)

## Rebuild

The changes are in `dataset/raw/legacy_yaml/length.yaml` and `dataset/raw/config/legacy_overrides.json`.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

No new model build is required. The main open questions are whether MorphoSource 35371 includes a licensed full-body volume, whether the DigiMorph volume can be released under CC BY or CC0, and whether a museum holds a digitized adult male bee hummingbird with a scale reference and open media rights.

## Verification

- Node tests passed (283). Python ran 178 tests with one existing skip.
- The scoped Length dry run, dataset verification with `--skip-determinism`, completeness and version checks, and `git diff --check` all passed. The canonical and exported SQLite files matched byte for byte and passed integrity and foreign-key checks.
- Compared against `HEAD`, all 258 Length display IDs and values match. Only these three entries differ in the frontend and corpus exports. All three original photos and thumbnails are present.
- The model asset verifier passed for 272 self-contained GLBs and 282 exact-name matches. Model Lab coverage and audit stopped when the sandbox denied Chromium's Mach port registration, so browser rendering was unverified.
