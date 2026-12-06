# Effect Size bounded draft

## Scope

Updated two existing non-clinical/healthy-participant examples in `dataset/raw/curated/effect-size.json` and added their plaques under `content/descriptions/effect-size/`. Existing subject keys were preserved; no records were added or removed. The source class `official_dataset` is used for both primary research papers. This batch does not edit clinical-treatment examples or provide medical guidance.

## Values and evidence

- **Educational tutoring and test scores** (`scenario:effect-size:educational-tutoring-and-test-scores`): `0.20` -> `0.23 d-like SD`. Bhatt et al.'s randomized trial of approximately 4,000 students reports math standardized-test gains of 0.23 standard deviations for participating students. This is the authors' reported standardized treatment effect, not a pooled-SD Cohen d recomputed from group means and SDs; the catalog now says so explicitly. Primary source: Bhatt et al., [Can Technology Facilitate Scale? Evidence from a Randomized Evaluation of High Dosage Tutoring](https://doi.org/10.3386/w32510), NBER Working Paper 32510 (2024).
- **Sleep deprivation and reaction time** (`scenario:effect-size:sleep-deprivation-and-reaction-time`): `0.75` -> `0.447 d`. A primary study of 23 healthy young adults reports baseline psychomotor vigilance reaction time 285.98 ms (SD 27.79), post-deprivation 316.09 ms (SD 74.54), paired `t(22) = -2.142`, and Cohen's `d = 0.447`. This is the study's paired-samples `d_z`, with magnitude `|t|/sqrt(n) = 2.142/sqrt(23) = 0.44664`, rounded by the authors to 0.447; the direction is slower reaction time after deprivation. Source: [Acute sleep deprivation disrupts emotion, cognition, inflammation, and cortisol in young healthy adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC9538963/), see Table 1 and the psychomotor vigilance results.

## Deliberate exclusions

Caffeine/vigilance remains a stub: the controlled crossover reports improved vigilance but I did not establish a compatible, sufficiently specified standardized mean difference from the accessible results. Air purifier/indoor PM2.5 remains a stub: the retrieved randomized study reports hourly concentration summaries with large repeated-observation counts, so treating those observations as independent to manufacture pooled Cohen d would overstate precision. All other records, especially clinical-treatment stubs, are unchanged. No odds ratios or percent changes were converted to `d`.

## Verification and handoff

Checked both values against their cited primary analyses, preserved subject keys and record count, parsed the curated JSON, and confirmed both plaques exceed 200 characters and cite their primary source. No export rebuild, other-dimension edit, status/config change, staging, or commit was performed. Review these two study-specific examples before integrating them; the tutoring figure is d-like rather than strict pooled Cohen d.
