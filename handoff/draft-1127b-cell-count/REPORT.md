# Cell Count audit and draft

Date: 2026-11-27

## Scope

Reviewed the three displayed records without a suitable scientific plaque and nine existing estimates or count-like records where population, subset, or measurement method merits an explicit check. Kept existing IDs and historical records. Added two separately measured whole-organ anchors from one published mouse atlas, within the requested maximum; did not edit generated exports, shared configuration, or Git state.

## Displayed stubs left unchanged

- **An E. coli culture in one milliliter:** do not promote. It is a generic dense-culture estimate, has no primary measurement or defined culture conditions, and culturing is explicitly outside this task's safe scope. No organism or culture research was done for this record.
- **A mature oak tree:** do not promote. The trillion-cell figure is an unqualified generic estimate, with no named tree, tissue inventory, measurement method, or primary whole-tree count.
- **A blue whale body:** do not promote. The figure is an unsupported order-of-magnitude whole-body estimate, not a count tied to a specimen, tissue composition, or original measurement.

All three records remain displayed and unchanged. No description was added, no record was hidden, and no value was substituted.

## Existing estimates reviewed

- **A human body:** Hatton et al. (2023) estimate about 36 trillion cells for a 70 kg reference adult male by compiling counts and cell-size data across roughly 1,200 cell groups and 60 tissues. This is a modelled reference body, not an individual census. The existing scope is adequate.
- **The human brain:** Azevedo et al. (2009) estimate 86.1 billion NeuN-positive neurons plus 84.6 billion NeuN-negative cells, about 171 billion total, from four adult male donors using the isotropic fractionator. The neuron record is a subset of this total, not an additional population. Existing descriptions state this distinction.
- **Human brain neurons:** The source reports 86.1 ± 8.1 billion neurons; only 19% were in the cerebral cortex. The displayed ~86 billion point is an appropriate rounded value for the four-donor study, not a universal census.
- **Human red blood cells:** Sender et al. (2016) derive about 25 trillion circulating red cells for a 70 kg reference adult male from 4.9 L blood × 5.0 × 10^12 cells/L. These cells are already included in the whole-body human-cell estimate; do not add the two entries.
- **A drop of blood:** This is a calculation for a stipulated 100 µL aliquot at the study's reference concentration, not a measured universal drop. The plaque and qualifiers identify both assumptions; it is a subset of circulating red cells, not an additional count.
- **Adult C. elegans hermaphrodite:** The historical 959 figure counts somatic nuclei and excludes germline nuclei. Because some cells are fused, it is not strictly a count of membrane-bounded cells. Existing unit and plaque correctly preserve that distinction.
- **A zebrafish embryo:** The ~1,000 count is the named 1K-cell blastula stage at about three hours post-fertilization under the 28.5 °C reference condition, not a fixed count for every embryo or a count at hatching.
- **Fruit fly embryo at cellularization:** The ~6,000 figure refers to *Drosophila melanogaster* blastoderm cells after nuclei become enclosed by membranes, not the preceding shared cytoplasm or a hatched fly. Existing plaque states the stage boundary.
- **A newborn mouse body:** Updated to the paper's exact postnatal-day-0 means: 614 million ± 2.76 million detected cells for males (n=3) and 531 million ± 14.2 million for females (n=3). The count is based on stained nuclei detected in cleared 3D whole-body images, not a manual membrane census; it is not an adult-mouse estimate.

## New whole-organ anchors

Both new records use Yoshida et al.'s CUBIC Organ Atlas, *Cell* 189 (2026), [primary paper PDF](https://sys-pharm.m.u-tokyo.ac.jp/pdf/Yoshida_2026.pdf), DOI [10.1016/j.cell.2025.12.057](https://doi.org/10.1016/j.cell.2025.12.057). Supplementary Figure 4 reports means ± SD for whole organs from 8-week-old C57BL/6N mice. The atlas was constructed with both sexes, and the paper notes sex-related organ-count differences; the table values are not sex-stratified. Counts are image-based estimates from nuclei detected in stained, cleared tissue, with 3D organ reconstruction and MRI-based volume normalization used for densities.

- **An adult mouse heart:** 28.1 million ± 1.07 million cells (mean ± SD), whole atlas-segmented heart; not a chamber or tissue-section count.
- **Adult mouse lungs:** 120 million ± 5.20 million cells (mean ± SD), both lungs as one whole-organ estimate; not a lobe or biopsy count.

The adult-organ observations are separate whole organs, not additions to one another or to the newborn whole-body count. Only the two cited total-organ values were added; no regional counts were summed to create another anchor. The adult atlas counts are method-bound nucleus-detection estimates, not claims that every nucleus equals one membrane-bounded cell.

## Files and checks

- Authoring data: `dataset/raw/curated/cell-count.json`
- Plaques: `content/descriptions/cell-count/`
- No rebuild or generated-file edits were performed.
- Validation performed: JSON parse, key/ID uniqueness, display-stub state, description front matter, and whitespace checks on the scoped files.
