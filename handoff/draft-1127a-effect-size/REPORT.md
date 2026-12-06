# Effect Size source and value pass

All 23 raw records and subject keys remain. Nine records are display-eligible, but the current profile selects six empirical records; the three Cohen conventions remain in the raw catalog as non-empirical reference points. Fourteen unsupported legacy scenarios are retained off-display. The integration rebuild is recorded in the main pass report.

## Value ledger

“Not displayed” means the raw value and record remain unchanged but are no longer presented as an empirical standardized effect. The legacy Wikipedia URLs below were not accepted as measurement sources.

| Item | Old -> new value | Source or disposition |
|---|---:|---|
| Cohen small-effect benchmark | 0.2 -> 0.2 | Cohen's 1992 [power primer](https://doi.org/10.1037/0033-2909.112.1.155); explicitly a convention, not an observed effect, so no study denominator. |
| Educational tutoring and test scores | 0.23 SD -> 0.23 SD | Bhatt et al. randomized trial, [NBER Working Paper 32510](https://doi.org/10.3386/w32510); original reported standardized treatment effect, not reconstructed pooled-SD Cohen d. |
| Caffeine and vigilance | 0.25 -> 1.2 | [Original crossover trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC10808346/), n=20 esports players; reported Cohen's D for congruent Stroop reaction time. Standardizer for this paired contrast not specified in the result summary. |
| Antidepressant versus placebo | 0.30 -> 0.30, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Exercise and mood | 0.35 -> 0.405 | Oberste et al., [randomized trial](https://pubmed.ncbi.nlm.nih.gov/34516957/), N=99 healthy adults across three arms; mood recovery, exercise versus active stretching, d = mean difference / pooled SD. |
| Mindfulness training and stress | 0.40 -> 1.42 | Champion et al., [pilot RCT](https://doi.org/10.1371/journal.pone.0209482), randomized N=74 healthy adults; imputed between-group baseline-to-day-30 PSS Cohen d, 95% CI 0.90–1.94. |
| Air purifier and indoor PM2.5 | 0.45 -> 1.19 magnitude | Zhu & Song, [meta-analysis](https://doi.org/10.1111/ina.12922): SMD = −1.19 (95% CI −1.50 to −0.88), 20 randomized/crossover trials; pooled participant total not stated in abstract. Raw source text preserves the negative reduction sign. |
| Cohen medium-effect benchmark | 0.5 -> 0.5 | Cohen's 1992 [power primer](https://doi.org/10.1037/0033-2909.112.1.155); conventional, non-empirical guide with no study denominator. |
| Statins and LDL reduction | 0.55 -> 0.55, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Iron supplementation and fatigue | 0.60 -> 0.60, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Sleep deprivation and reaction time | 0.447 -> 0.447 | [Original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9538963/), n=23 healthy young adults; paired-samples Cohen d_z, source reports t(22) and denominator. Existing sourced record retained. |
| Aspirin and headache relief | 0.70 -> 0.70, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Cognitive behavioral therapy for depression | 0.80 -> 0.80, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Cohen large-effect benchmark | 0.8 -> 0.8 | Cohen's 1992 [power primer](https://doi.org/10.1037/0033-2909.112.1.155); conventional, non-empirical guide with no study denominator. |
| Hearing aids and speech perception | 1.0 -> 1.0, not displayed | Placeholder; old source was Wikipedia, with no named trial, metric, or denominator. |
| Antibiotics for susceptible bacterial infection | 1.1 -> 1.1, not displayed | Placeholder retained only in raw data; old source was Wikipedia. No infectious-disease, antibiotic, or pathogen result is displayed. |
| Nicotine withdrawal on craving | 1.2 -> 1.2, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Cataract surgery and visual acuity | 1.4 -> 1.4, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Weight loss after bariatric surgery | 1.5 -> 1.5, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Hearing threshold with earplugs in a loud environment | 1.6 -> 1.6, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Eyeglasses for moderate myopia | 2.5 -> 2.5, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Insulin for untreated type 1 diabetes | 3.0 -> 3.0, not displayed | Placeholder; old source was Wikipedia, with no named study, metric, or denominator. |
| Parachute versus no parachute from an aircraft | 5.0 -> 5.0, not displayed | Hypothetical contrast with no valid study denominator; retained raw, hidden from display. |

## Notes

- Kept the catalog's nonnegative magnitude convention for study effects; source sign and direction are stated separately in the records. The air-filtration value stores |SMD| while `source_value_text` preserves −1.19.
- Cohen's 0.2/0.5/0.8 entries are explicitly identified as non-empirical conventions in their source basis and qualifiers; do not interpret them as study observations.
- Medical placeholders were not given advice, dosing, recommendations, or unsupported population effects. The unsupported medical rows remain in raw data, non-display, pending an auditable original result and denominator.
- No percentage changes, regression coefficients, or odds ratios were converted into Cohen d.
