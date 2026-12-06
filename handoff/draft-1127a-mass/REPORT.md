# Mass source audit and draft, 2026-11-27

## Scope

Reviewed and revised nine currently displayed, familiar, nonviolent Mass entries outside the source-corrected subset in `handoff/bulk-1126/REPORT.md`. All nine remain display-eligible. Names and `subject_key` IDs are unchanged; no raw entry was deleted. Raw edits are confined to these nine records in `dataset/raw/curated/mass.json`; plaque edits are confined to the corresponding files in `content/descriptions/mass/`. No shared config, legacy content, export, model, or other dimension was changed. No rebuild or commit was made.

## Values and evidence

| Item | Old value (kg) | New value (kg) | Source and definition |
|---|---:|---:|---|
| House mouse | 0.020 | 0.0188 | [Qatar commensal rodent study](https://www.mdpi.com/2076-2615/11/8/2162), Table 1: mean measured mass of four sampled adult *Mus musculus*, reported 18.8 ± 2.2 g. Explicitly a small local sample, not a species-wide mean. |
| Giraffe | 1,200 | 1,307 | [Regularly weighed Rothschild giraffes at Prague Zoo](https://doi.org/10.1002/zoo.21308): adult-male cohort mean, reported ±52 kg. Captive subspecies cohort; not a universal wild-giraffe average. |
| Family car | 1,500 | 1,501.4 | [Toyota 2024 Camry brochure](https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/camry_ebrochure.pdf): 3,310 lb curb weight for the LE without AWD, converted to 1,501.39 kg and rounded to 0.1 kg. This is curb condition, not empty-shell or fully loaded mass. |
| Blue whale | 150,000 | 175,000 | [Cetacean body-size study](https://arxiv.org/abs/1207.1478) reports a 175,000,000 g blue-whale body-mass datum. Used as a model/literature whole-animal estimate, not a direct weighing of a giant whale, dry mass, or carcass-only mass. |
| Boeing 747 | 396,893 | 396,894 | [Boeing 747-400 airport-planning manual](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-400_Rev_F.pdf), section 3.3.3: 875,000 lb = 396,894 kg maximum design takeoff gross mass for the specified PW-4056 configuration. This includes aircraft, payload, and fuel; it is not empty or typical flight mass. |
| Eiffel Tower | 10,100,000 | unchanged | [Eiffel Tower operator's key figures](https://www.toureiffel.paris/en/the-monument/key-figures): 10,100 metric tons total, with 7,300 metric tons for the metal frame. Kept the total-tower definition distinct from frame-only mass. |
| Great Pyramid of Giza | 5,200,000,000 | unchanged | [Peer-reviewed gravity-model paper](https://hgss.copernicus.org/articles/9/1/2018/): reconstructed volume about 2.6 × 10⁶ m³ times effective bulk density about 2,000 kg/m³. This is estimated bulk mass, including the effect of internal voids, not solid-limestone density or a direct weighing. |
| Lake Superior | 1.20e16 | 1.21e16 | [EPA Great Lakes physical-features table](https://www.epa.gov/greatlakes/physical-features-great-lakes): 12,100 km³ low-water volume × approximate freshwater density 1,000 kg/m³. The result is water mass only, excluding basin and sediment. |
| Earth's atmosphere | 5.1480e18 | unchanged | [Trenberth and Smith (2005)](https://staff.cgd.ucar.edu/trenbert/trenberth.papers/massERA40JC.pdf): global mean total atmospheric mass, including water vapor, derived from pressure analyses with terrain and gravity corrections. The paper's annual water-vapor-related variability is not recast as measurement uncertainty. |

## Remaining notes

The descriptions distinguish direct cohort measurements, manufacturer or operator specifications, and derived/model estimates. Gross aircraft takeoff mass, vehicle curb mass, total tower versus frame, reconstructed monument bulk mass, lake water only, and moist total atmosphere are stated explicitly. All prior cosmic-matter, planet, medical, and weapon entries were left untouched. No legacy edits were necessary, so there are no legacy patches to apply.

## Validation

- `mass.json` parses; it still contains 58 records.
- The nine subject keys, canonical names, display flags, and record order match `HEAD`.
- The nine corresponding plaques exist and have non-empty substantive descriptions.
- `git diff --check` passes for the scoped Mass paths.
- No dataset rebuild, shared-config edit, or commit was made.
