# Disease Rarity Prevalence Draft (2026-11-27)

## Reconciliation

Moved four supported representatives onto their original observation keys and canonical names: Asthma (8.2%, current U.S. NHIS 2022), Crohn disease (0.5%, ever-diagnosed U.S. adult NHIS 2023–2024), Dental caries (20.5%, untreated permanent-tooth decay in U.S. adults 20–64, NHANES 2017–March 2020), and Amyotrophic lateral sclerosis (9.1 per 100,000, 2018 capture–recapture-adjusted U.S. prevalence). Explicit `display_label` values preserve each named population and scope. The two ALS drafts were consolidated on its one historical key; the observed 6.6-per-100,000 rate is retained as a qualifier.

Before replacing the four older estimates, their former values, source URLs, source basis, summaries, and qualifiers were copied into each existing record's `qualifiers.previous_catalog_record`. Existing subject keys, canonical names, and display eligibility remain. The separate IBD umbrella value (1.6%) remains and is explicitly distinguished from the Crohn and ulcerative-colitis subtype records; it overlaps rather than adds a third independent disease.

## Historical Subjects Sourced

Three additional existing subjects were updated; no entirely new subjects were added.

- Multiple sclerosis: Wallin et al.'s higher 2017 extrapolated estimate, 362.6 per 100,000, is explicitly named and paired with the lower estimate (337.9 per 100,000), 17-year cumulative window, adult-only claims scope, and assumptions about stable incidence, survival, and coding. It is not presented as a direct census. [Wallin et al., *Neurology*](https://pmc.ncbi.nlm.nih.gov/articles/PMC6442006/)
- Migraine: 11.7% 12-month period prevalence among U.S. respondents age 12+ in the 2004 American Migraine Prevalence and Prevention household survey, using a validated ICHD-II symptom questionnaire. This identifies migraine rather than a broader severe-headache-or-migraine symptom, without requiring a prior doctor's diagnosis. The superseded 2018 broad symptom estimate is archived separately in qualifiers. [Lipton et al., *Headache*](https://headachejournal.onlinelibrary.wiley.com/doi/10.1111/j.1526-4610.2006.00631.x)
- Celiac disease: 0.69% in the U.S. population aged 6+ in NHANES 2009–2014; case definition combines double-positive serology or reported diagnosis plus gluten-free diet, without biopsy confirmation. [Rubio-Tapia et al., *JAMA Internal Medicine*](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2547202)

## Remaining Drafts

The net-new observations retained from the first pass are COPD, type-unspecified diagnosed/undiagnosed diabetes, any arthritis and its three reported subtypes, active epilepsy, ulcerative colitis, the Crohn-or-UC IBD umbrella, current adult ADHD diagnosis, and identified ASD prevalence among eight-year-olds at 16 ADDM sites. All keep their population and diagnostic scope explicit. Type 2 diabetes was not assigned the broader diabetes estimate. Source detail is in the corresponding registry rows and plaques.

No rabies, viral condition, prion disease, outbreak agent, or transmissibility topic was researched or edited. No record was hidden, deprecated, or deleted. The prior raw estimates for the seven updated historical records remain archived in their qualifiers.

## Verification

- Registry JSON parses; subject keys remain unique; all current and archived values retain source context.
- All official-dataset entries, including every updated historical entry, have a matching Markdown plaque.
- Plaque lengths and word counts meet the 200-character and 55–120-word targets.
- Did not rebuild generated files, run a generated-export audit, or use Git.
