# Force audit: draft 1127c

This pass revises nine existing Force observations using primary measurements, named manufacturer specifications, or explicitly defined conversions. Existing names, raw list order, and displayed IDs were preserved; no records were added or removed. All other candidate entries remain unchanged where a defensible force, load, or weight scope could not be established. No shared config, export, or generated data was changed, and no rebuild or commit was run.

## Value ledger

| Item | Raw value, old -> new (N) | Measurement scope and source |
|---|---:|---|
| Ant Force | 0.001 -> 0.102 | Mean maximum voluntary bite force of mature, dark-foraging *Atta vollenweideri* workers: 102 +/- 46 mN, n=49. The assay is mandible bite force, not leg force or carry capacity. [Pueffel et al. (2023)](https://doi.org/10.1242/jeb.245140). |
| Keyboard Keypress | 0.5 -> 0.45 | CHERRY MX2A Red switch actuation-force specification, at its operating point. The datasheet separately lists 0.30 N initial and 1.00 N final force. [CHERRY specification](https://www.cherry.de/en-us/product/mx2a-red). |
| Weight Lifter | 2,000 -> 2,618.4 | IWF reports Lasha Talakhadze completed a 267 kg clean and jerk at the 2021 World Championships. Converted as barbell mass times conventional standard gravity, 9.80665 m/s^2; it is not a force-plate measure of the athlete's dynamic contact force. [IWF event report](https://iwf.sport/2021/12/17/4-new-world-records-last-day-at-the-2021-iwf-world-championships-and-commonwealth-championships/), [NIST standard gravity](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9). |
| Hydraulic Press | 1,000,000 -> 889,644.3 | DAKE EM-100 rated at 100 tons capacity. Interpreted as 100 U.S. short tons-force, giving 100 x 8,896.443 N. Rated ram capacity, not workpiece pressure or a universal shop-press force. [DAKE EM-100 manual](https://lagunatools.com/wp-content/uploads/2025/06/em-100-100-ton-workshop-hydraulic-press-om-r01.pdf), [NIST conversion factor](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8). |
| Jump Landing Peak | 4,000 -> 2,524.4 | Arm-swing countermovement-jump peak landing force in a collegiate basketball sample: mean 2,524.4 N, SD 514.3 N. Study reports 20.7% test-retest CV for that measure; this is not a single-foot impact or universal athlete value. [Study](https://www.mdpi.com/2075-4663/7/5/103). |
| Cyclist Aerodynamic Drag | 30 -> 33.43 | Mean horizontal drag on an isolated cyclist/bicycle wind-tunnel model, corrected to 15 m/s relative air speed and 15 C. Static legs and fixed wheels; paper reports a conservative maximum measurement-error estimate of 1.24 N at 95% confidence. [Blocken et al. (2018)](https://doi.org/10.1016/j.jweia.2018.06.011). |
| Door Handle Pull | 40 -> 22.2 | ADA Standards maximum continuous opening force for interior hinged, sliding, or folding doors after latch disengagement. This is a design envelope, not a typical measured door force; exterior hinged and fire doors are outside this scope. [U.S. Access Board, 404.2.9](https://www.access-board.gov/ada/chapter/ch04/). |
| Kinesin Motor | 6e-12 -> 7e-12 | Approximate maximum force for a single conventional kinesin molecule measured by optical-trapping nanometry at 10 micromolar and 1 millimolar ATP. [Schnitzer, Visscher & Block (1997)](https://doi.org/10.1016/S0006-3495(97)78231-6). |
| Apple Weight | 1 -> 1.7848 | USDA reference serving of a medium raw apple with skin: 182 g. Converted to force using NIST standard gravity; this is calculated weight for the database reference mass, not direct weighing of an individual apple. [USDA ERS report](https://www.ers.usda.gov/sites/default/files/_laserfiche/publications/47570/8043_tb1927.pdf?v=30207), [NIST standard gravity](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9). |

The press and weightlifting values are nominal load/weight conversions, not measured contact forces. The apple conversion uses a database serving mass; local gravitational acceleration differs from conventional standard gravity. The cyclist's 95% confidence statement is the paper's conservative measurement-error estimate, not a claim that the observation itself is a population confidence interval. The jump study's SD and test-retest CV are kept distinct from instrument resolution or measurement accuracy.

## Unchanged candidates

Handshake, Human Bite, Car Brake, Crane, Wind Force, Push-Up Support, House Cat Jump Push-Off, Blue Whale Weight, and African Elephant Weight were not revised: the currently available claims did not provide a sufficiently specific, source-backed force/load definition and measurement condition for this pass. Combat/impact entries and all weapon-related, medical, and astrophysical observations were outside scope and untouched.

## Files and checks

- Raw edits: `dataset/raw/legacy_yaml/force.yaml` only; nine descriptions and source URLs revised, with all summaries YAML folded scalars.
- Plaques: nine new Markdown files in `content/descriptions/force/`, each with item metadata and source links.
- Handoff: this report.
- Verification: raw YAML parsed with `yaml.safe_load`; catalog name/order identity and scoped diff checked separately. No rebuild, shared configuration change, export change, or commit.
