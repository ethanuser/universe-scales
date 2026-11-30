# 2026-11-30 Absorbed Dose source and description pass

Absorbed Dose went from 12 drafts across 18 displayed observations to 20 drafts across 20. This pass completes the six assigned plaques and adds two examples that fill gaps in the scale. All 18 existing observation IDs are preserved. Owner-reviewed count is zero.

## Existing benchmarks

| Displayed benchmark | Previous value | Current value | Evidence and interpretation |
| --- | ---: | ---: | --- |
| Acute radiation syndrome threshold | 1 Gy | 0.7 Gy | Approximate lower boundary for full bone marrow syndrome after brief, penetrating irradiation of most or all of the body. Milder symptoms can occur at lower doses. [CDC clinical guidance, Table 1](https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html) |
| Whole-body LD50 without treatment | 4 Gy | 4 Gy | Upper end of the consensus estimate of 3 to 4 Gy for 50% mortality within 60 days after acute whole-body exposure without supportive care. [WHO-convened expert panel, Dainiak et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3638239/) |
| Main skin erythema threshold | 6 Gy | 6 Gy | Approximate 1% incidence of delayed main erythema at the maximum local skin dose in an X-ray-guided procedure. Early transient redness can occur at about 2 Gy. [ICRP 157, paragraph 163](https://journals.sagepub.com/doi/10.1177/01466453231220518), [CDC skin injury guidance](https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/cri.html) |
| Nesvizh accident whole-body dose | 10 Gy | 11 Gy | Replaced the generic benchmark with the IAEA's reconstructed whole-body estimate for one 1991 accident. Local estimates reached 20 Gy. [IAEA accident investigation, Summary](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1010_web.pdf) |
| Chornobyl emergency-worker dose (upper estimate) | 16 Gy | 16 Gy | Upper end of the 6.5 to 16 Gy estimated external whole-body range for the 21 most severely affected emergency workers. The annex provides group-level figures and does not attribute the 16 Gy endpoint to a firefighter. [UNSCEAR 2000 Annex J, paragraphs 177 and 191 and Table 11](https://www.unscear.org/docs/reports/annexj.pdf) |
| Sterile insect technique dose | 100 Gy | 100 Gy | Documented treatment dose to male Mediterranean fruit fly pupae in the Valencia citrus program. The program's quality-control results show the induced sterility. [Plá et al., Introduction and Figure 3](https://www.mdpi.com/2075-4450/12/5/415) |

The six seeded values were previously marked as measured. The rebuilt records use `derived` for clinical benchmarks, reconstructed accident doses and the reported program dose.

## New observations

- **REFLECT research flight silicon dose, 2.7 µGy.** Table 4 gives 1.8 ± 0.2 µGy/h in silicon for the Airdos T4 detector. Multiplying by the approximately 1.5-hour cruise segment at flight level 390 gives about 2.7 µGy in the detector. This lands between the historical airport scanner and the chest radiograph. [Ambrožová et al., sections 3–4 and Table 4](https://doi.org/10.1016/j.radmeas.2020.106433), [Politecnico di Milano full text](https://re.public.polimi.it/retrieve/e0c31c0f-eef8-4599-e053-1705fe0aef77/2020%20REFLECT%20%E2%80%93%20Research%20flight%20of%20EURADOS%20and%20CRREAT-%20Intercomparison%20of%20various%20radiation%20dosimeters%20onboard%20aircraft.pdf)
- **Rice-seed irradiation experiment, 389 Gy.** Chemical dosimetry established the value for the highest-dose group of dried Nipponbare seeds. Two selected second-generation plants carried DNA changes, with visible changes in only one of the two. This adds a crop research example between the 100 Gy fruit fly program and the 1 kGy fresh-food regulatory ceiling. [Li et al., section 2.1, Table 1 and Figure 1a](https://jzus.zju.edu.cn/opentxt.php?doi=10.1631%2Fjzus.B1600125)

## Build and verification

Run from the worktree root with the shared project venv.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension absorbed-dose
node scripts/build_status.cjs
```

- Node tests passed, 316 of 316. Python ran 193 tests with one skip and passed.
- Dimension status freshness, asset version freshness, dataset verification with `--skip-determinism`, and `git diff --check` passed.
- The Absorbed Dose content audit found zero issues. Source triage found a complete trace for all 20 entries.
- A scoped comparison verified all existing IDs, the two changed values, both new points and the 12 unchanged Absorbed Dose bundle rows. It also checked agreement between the frontend YAML copies, the JSON bundle and both SQLite files, and verified that unrelated shared JSONL rows were identical to the baseline.

## Open review items

- Three display labels now identify the specific reaction, accident or cohort. Their previous labels are retained as subject aliases in the dataset. Exact-name site links to those entries require the new labels.
- The renamed entries and the two additions lack matching site images. The old image files are still present under their original names. Image provenance and suitability are open for review. This pass contains data and prose changes only.
- The dimension has four fewer displayed observations than the configured minimum of 24.
