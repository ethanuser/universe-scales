# rigor2 representative definitions

2026-11-12; branch `codex/rigor2`, baseline `81516e9`. Defined all six requested
items (seven Area/Volume records). Numbers below are abbreviated; raw qualifiers
retain the source inputs, source URLs, geometry and full arithmetic. Only the
required description edits were made: three two-sentence Area plaques and four
one-sentence Volume descriptions. No site code, images or presentation/model
assets changed.

| Item | Old → new (SI) | Definition and source dimensions | Opened primary source |
| --- | --- | --- | --- |
| Laptop screen area | 0.025 → 0.05382013 m² | Dell Latitude 5420, option-two FHD WVA, 14-inch class, 16:9 native pixel ratio; **309.4 × 173.95 mm active rectangle**, excluding bezel. | [Dell display specifications](https://www.dell.com/support/manuals/en-us/latitude-5420-laptop/5420_sp14_setupspecs/display?guid=guid-9db9ddbd-4edb-471d-b67e-d876a5f7e1cf&lang=en-us) |
| Postage stamp face area | 0.0004 → 0.000536515056 m² | USPS **American Flag (2007), item 106400**, water-activated-gum pane of 100. Overall **21.336 × 25.146 mm** rectangle includes the perforated margin; no subtraction for perforation holes/scallops. Printed image alone is 18.034 × 20.828 mm. | [USPS announcement 07-06](https://about.usps.com/postal-bulletin/2007/html/pb22203/info2.5.4.html) |
| Water molecule volume | 3e-29 → 2.99688511e-29 m³ | **Bulk liquid volume per molecule at 20 °C**: molar mass / density / Avogadro constant. Air-free water density **998.20675 kg/m³**. Includes intermolecular space; no molecular boundary or diameter is asserted. | [NISTIR 7383 (2019), GLP 10 Table 2, PDF p. 15](https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.7383-2019.pdf) |
| Escherichia coli cell volume | 1e-18 → 3.89976368e-18 m³ | **BW25113**, aerobic steady-state exponential growth in **M9 glucose at 37 °C**. Condition-specific mean total length **3.0 µm**, width **1.4 µm**; spherocylinder with 1.6 µm cylindrical section and two 0.7 µm-radius hemispherical caps. | [Volkmer & Heinemann (2011), Table 1 glucose row and Methods](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0023126) |
| Human cell volume | 4e-15 → 3.7e-15 m³ | **Cultured human HeLa cells with pooled human serum**; reported whole-cell mean **3,700 ± 1,500 µm³ (SD)**, from microscopic diameters after mild trypsinization. Equivalent sphere diameter **19.1897 µm** is derived from the mean volume, not a measured mean diameter. | [Puck et al. (1956), Table I column A, p. 280; primary-paper PDF hosted by Harvard](https://bionumbers.hms.harvard.edu/files/273.full.pdf) |
| Influenza virion surface area | 4.5e-14 → 4.52389342e-14 m² | **Egg-grown X-31 influenza A (H3N2)** spherical subset; mean outer diameter **120 nm**, radius **60 nm**. Smooth outer-envelope sphere, including spikes; not summed protein surface area. | [Harris et al. (2006), Virion Morphology](https://pmc.ncbi.nlm.nih.gov/articles/PMC1748186/) |
| Influenza virion volume | 9e-22 → 9.04778684e-22 m³ | Same **120 nm diameter / 60 nm radius** sphere; outer-envelope volume, not solid protein volume. | [Harris et al. (2006)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1748186/) |

Water also uses [NIST's molecular weight 18.0153](https://webbook.nist.gov/cgi/formula?ID=C7732185&Mask=4&Units=SI)
as 0.0180153 kg/mol and [BIPM's exact Avogadro constant](https://www.bipm.org/en/si-base-units/mole),
6.02214076e23 mol⁻¹; all three URLs are in its qualifiers.

E. coli uses `πw²(L−w)/4 + πw³/6` at the **condition-specific mean dimensions**.
The paper's tabulated 3.2 fL instead uses a pooled width of 1.26 µm across
conditions; the new 3.90 fL is explicitly our geometric estimate, not that reported
mean volume. Length/width SDs (0.7/0.2 µm) are recorded. Influenza's old Area and
Volume implied diameters 119.683 and 119.788 nm; both now use the sourced 120 nm.
Neither geometry evaluated at mean dimensions is claimed to be a population mean
area/volume. Arithmetic digits do not imply equivalent measurement precision.

## Unchanged and selection

No requested item remains unresolved. The older **hidden** water-volume alternate
(`entity:water`, 1.1e-29 m³) retains its unsupported numerical value and prose.
Its `display_eligible` is now false: otherwise its different measurement definition
causes the scoped rebuild to promote a second identically named item. The selected
bulk-water record keeps its original ID. All **47 Area / 55 Volume display IDs**
and every other displayed item's value, prose and qualifiers are unchanged.
Presentation assets were deliberately left for the lead to reconcile with these
definitions.

## Checks

| Check | Result |
| --- | --- |
| `./venv/bin/python -m scripts.dataset.rebuild_dimension area` and `volume` | Pass; scoped publication only. |
| `node --test tests/*.test.cjs tests/*.test.mjs` | 270 passed, 0 failed. |
| `./venv/bin/python -m unittest discover -s tests -p 'test_*.py'` | 169 run, 0 failures. |
| `./venv/bin/python scripts/dataset/verify_dataset.py --skip-determinism` | Pass, baseline and final. |
| `./venv/bin/python handoff/rigor2/verify_scope.py` | Pass: staged Area/Volume JSON/YAML and relational observation/content/qualifier/source-link rows reproduce; SQLite copies identical; all 2,365 unrelated rows in each observation/content/writer export preserved. Seven quantities reproduce from qualifiers; same display IDs; unrelated raw entries preserved apart from the hidden-water eligibility flag. |
| `node scripts/build_status.cjs --check`; `git diff --check` | Pass. |

Full-corpus in-place determinism rebuild was skipped per the pipeline's drift
warning; the verifier above builds separately in temporary staging. No push,
merge, rebase or branch switch performed.

**Commit blocked by sandbox:** `git add` could not create the worktree's
`index.lock` (`Operation not permitted`); no files were staged and no commit was
created. [commit.sh](commit.sh) stages an explicit allowlist and creates two local
commits with the required Codex footer. It checks `codex/rigor2`, refuses an
existing staged diff and excludes the pre-existing untracked `venv` symlink.
