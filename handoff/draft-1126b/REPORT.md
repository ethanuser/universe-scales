# Source-backed drafts, 2026-11-26 follow-up

Displayed drafts: **1,759/2,409 → 1,893/2,406 (+134, 78.7%)**. Dimensions with no displayed
stubs: **21 → 33**. The draft count means a description and a web source pass the existing
item-status rule. It does not mean independent scientific or owner review.

| Dimension | Drafts before → after | Main changes |
| --- | ---: | --- |
| Angular Velocity | 32/34 → 34/34 | Named KaVo turbine and Beckman rotor ratings. |
| Concentration | 34/41 → 40/40 | Named mixture assumptions; final solution volume, not added solvent volume; one brine and one pure-water point. |
| Current | 34/44 → 43/44 | Named equipment ratings, peak lightning statistic and explicit Planck convention. [Details](../draft-1126b-current/REPORT.md) |
| Density | 35/45 → 45/45 | Reference metals and distinction between a solar central density and mean stellar densities. |
| Entropy | 22/41 → 36/40 | Named masses and temperatures; magnitude in the chart, signed system changes in notes. [Details](../draft-1126b-entropy/REPORT.md) |
| Flow Rate | 33/41 → 41/41 | Gauge/period for rivers and 32 Sv Florida Current section, not the whole Gulf Stream. |
| Information | 34/54 → 56/56 | Standards for media, versioned genome references and stated assumptions for hypothetical storage. [Details](../draft-1126b-information/REPORT.md) |
| Intensity | 0/14 → 7/14 | Named solar irradiance geometry and reference plane, not a claim about actual noon. [Details](../draft-1126b-intensity/REPORT.md) |
| Jerk | 15/33 → 18/33 | Three specified motion-profile limits, not measured rides or robot motions. [Details](../draft-1126b-jerk/REPORT.md) |
| Magnetic Field | 32/39 → 39/39 | Distinguishes steady from pulsed fields and spectroscopy from timing inferences. [Details](../draft-1126b-magnetic-field/REPORT.md) |
| Moment of Inertia | 35/44 → 42/42 | Explicit moment axes and body configurations; removes duplicate Earth and Sun points. [Details](../draft-1126b-moment-of-inertia/REPORT.md) |
| Precision | 0/23 → 5/23 | Named clock specifications and explicitly stipulated visual scenarios. [Details](../draft-1126b-precision/REPORT.md) |
| Probability | 32/33 → 33/33 | Two independent fair flips: use the probability of the complementary event. |
| Salinity | 31/33 → 33/33 | Different units for mass fraction and g/L; named lakes, location or date. |
| Scoville | 32/41 → 37/40 | Field-trial means, record means, and a distinct analytically pure reference. |
| Sound Frequency | 31/37 → 37/37 | Named recordings or instruments; distinguishes carrier and peak-energy measurements. |
| Surface Tension | 32/43 → 43/43 | Liquid metal values at stated temperatures from named experiments or evaluated correlations. |
| Viscosity | 34/37 → 37/37 | Glacier and mantle effective estimates, and a measured pitch benchmark. |
| Visual Angle | 33/40 → 39/40 | Named spans, projection geometry and field conventions. A driver-eye windshield example still needs bounded geometry. |

The five previously displayed duplicates (generic brine, boiling-pot duplicate, Earth, Sun,
and the erroneous second Moruga Scorpion entry) remain in raw history. The Information target
rose by two to retain both the existing maize and lungfish comparisons and the newly displayed
wheat and axolotl comparisons. The previously unselected lambda-phage stub stays off display.
Jerk keeps legacy keys via the legacy input and overrides; raw duplicates for Amazon and pure
water were prevented from reappearing in the scoped builds.

Australian lungfish, the ASTM solar reference and the Crab pulsar reuse existing original and
thumbnail pairs. Sirius B's photo was not reused for RE J0317-853, and the old generic magnetar
art was not reused for the two named magnetars. Those three entries still need appropriate
imagery. The new wheat and axolotl entries also need images; the train-departure and robot-limit
plaques do not have matching imagery. No GLBs or model registries changed.

Rebuild each affected dimension separately with `python -m scripts.dataset.rebuild_dimension
<slug>`, then run `node scripts/build_status.cjs`. The canonical files are the Markdown plaques
and raw observations/config; the SQLite, JSON, and frontend YAML files are generated mirrors.

Verification: 300 Node tests passed; Python ran 189 tests with one existing skip. Dataset
verification (without the full deterministic rebuild), status/version checks and the raw JSON
duplicate-key check passed. Chromium confirmed 13 updated descriptions and source links and
decoded all three reused original/thumbnail pairs.
