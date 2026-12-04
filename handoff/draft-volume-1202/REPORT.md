# Volume draft pass, 2026-12-02

Promoted the last displayed Volume stub, Mount Everest envelope volume, to Draft and added Lake Baikal to the gap between Lake Tahoe and the Mediterranean Sea. Draft coverage rose from 56 of 57 to 58 of 58. The Volume display retains all 57 prior observation IDs and names, with Baikal as the single addition.

## Value ledger

| Observation | Previous value | New value | Source and definition |
| --- | ---: | ---: | --- |
| Mount Everest envelope volume | 1.0 × 10¹³ m³ (10,000 km³) | 7.9 × 10¹⁰ m³ (79 km³) | Steven Fry computed 18.84 mi³ by averaging adjacent contour areas inside his mapped footprint and summing the resulting slices above a base at 5,170 m. The input was the Royal Geographical Society’s 1975 1:100,000 Everest-region map. Converting with the international mile (1,609.344 m) gives 78.5285 km³, rounded to 79 km³. The old row's Wikipedia link supplied neither the volume nor the boundary. [Fry, *Summit*, January–February 1987, Figure 2 and Table 5a](https://mountainstatsandmore.com/documents/defining_and_sizing_up_mountains.pdf#page=5) |
| Lake Baikal volume | New entry | 2.36 × 10¹³ m³ (23,600 km³) | The survey team calculated 23,615.4 km³ across all three basins from mapped echo soundings, referenced to a water surface 455.5 m above the Kronstadt gauge datum. Table 3 gives 18.36 km³ for the deepest 42 m of the lake. [Sherstyankin et al. (2006), Tables 1 and 3](https://www.vliz.be/imisdocs/publications/280249.pdf#page=2), [INTAS project morphometry](https://www.lin.irk.ru/intas_eng/morphometry.htm) |

The plaques explain how elevation contours or echo soundings underpin the estimates. The Tahoe comparisons use about 151 km³, the rounded conversion of the USGS's 40 trillion US gallons. [USGS contour guide](https://www.usgs.gov/publications/topographic-maps-tools-planning), [NOAA bathymetry explainer](https://oceanexplorer.noaa.gov/ocean-fact/bathymetry/), [USGS Water Supply Paper 1972](https://pubs.usgs.gov/wsp/1972/report.pdf#page=9).

## Images and models

Everest uses its existing photograph. Baikal uses the existing Length JPEG and thumbnail made from the GLOBathy modeled depth figure, credited as CC BY 4.0 in `images/credits/volume.json`. Its volume comes from the separate Baikal soundings study. This pass contains no GLB or registry work. [GLOBathy, Figure 2 and license](https://www.nature.com/articles/s41597-022-01132-9).

## Rebuild and checks

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension volume
node scripts/build_status.cjs
```

- Node tests passed 326 of 326. Python discovery ran 195 tests with one skip.
- `verify_dataset.py --skip-determinism`, `build_status.cjs --check`, `bump_versions.py --check`, and `git diff --check` passed. `fetch_model_assets.py --verify` verified 292 GLBs and 302 exact-name matches.
- Scoped comparisons verified the source conversions and both drafts in the site YAML, JSON bundle and SQLite, the credited Baikal image pair, the retained IDs and other Volume values, and byte-identical non-Volume observation, content and writer-packet rows.
- The Volume prose audit reports one pre-existing issue, the 29-word Mercury plaque. A scoped rebuild from clean inputs also reproduced the Moon source-class change from `official_dataset` to `secondary_reference` in the generated exports. The latter matches the SQLite classification before and after this job. The rebuild recalculates coverage, selection rationale and nearby references.
- The model lab audit hit the known macOS sandbox permission denial at Chromium's `MachPortRendezvous` launch step. Browser rendering was unverified.

## Open question

A terrain-based check of Fry’s estimate would need to digitize his mapped footprint and reproduce his 5,170 m base. The held 8,000 m summit-cap mesh represents a different volume, about 0.83 km³, and the Length terrain block uses its own crop and base. [Prior summit-cap method](https://doi.org/10.5270/ESA-c5d3d65).
