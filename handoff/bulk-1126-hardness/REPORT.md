# Hardness bulk rigor pass

## Scope and outcome

- Added 31 Markdown plaques, one per curated observation, keyed by `subject_key` so repeated display names have separate explanations.
- Updated only `dataset/raw/curated/hardness.json` and `content/descriptions/hardness/*.md`, plus this report. No rebuilds, generated exports/status, selection configuration, commits or staging.
- Preserved all canonical names, subject keys, base values, units, and display eligibility. Six formerly `measured` records with no traceable numeric test basis (Lead 3 MPa, Concrete 100 MPa, Fingernail 100 MPa, Quartz 7 GPa, Tungsten carbide 24 GPa, Diamond 100 GPa) were reclassified as `derived`. No numeric correction was made.

## Scientific findings

- The dimension currently plots a mixed and undocumented notion of hardness as pascals. Scratch rank (Mohs), durometer/IRHD elastomer readings, compressive strength and indentation hardness are distinct measurements. They cannot be put on one pressure axis by assumption. The plaques explain the distinction and flag generic points as illustrative rather than measured facts.
- Primary/authoritative evidence supports some methods and qualitative anchors, not most catalog numbers: a study reports approximately 4 HV0.1 (about 39 MPa) for 99.95% pure lead, whereas the 3 MPa and 50 MPa lead entries are unsupported; fingernail microindentation is humidity-sensitive; ice Knoop hardness varies with crystal direction and temperature; USGS places quartz at Mohs 7 and diamond at Mohs 10, not at the listed Pa values; NIST's tungsten-carbide reference is a specified WC material with 12% cobalt, not a generic WC hardness benchmark.
- Concrete's 100 MPa record explicitly conflates compressive and indentation hardness. It is no longer labelled measured. Duplicate pairs (lead, nail, concrete, brass, mild steel, glass, quartz, tungsten carbide and diamond) were retained exactly as instructed; their distinct values are not asserted as real ranges.
- Most values remain unsupported by a source naming specimen, composition/grade, test method, load, temperature, and/or conditioning. These remain eligible because selection configuration was explicitly out of scope. The report and plaques call out that limitation; an owner-level decision is needed before treating the full dimension as quantitatively comparable.

## Sources consulted

- Pure lead comparison: [Characterization of the Mechanical Behavior of a Lead Alloy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7287887/), which reports 4 HV0.1 for 99.95% pure lead.
- Ice: [Offenbacher & Roselman, Hardness Anisotropy of Single Crystals of Ice Ih](https://www.nature.com/articles/physci234112a0); [Yoshino, Hardness properties for ices from 77K to 268K](https://www.jstage.jst.go.jp/article/hnctech/43/0/43_KJ00005389462/_article/-char/en).
- Fingernail: [Farran, Ennos & Eichhorn, Microindentation and nanoindentation of human fingernails at varying relative humidity](https://www.cambridge.org/core/journals/journal-of-materials-research/article/abs/microindentation-and-nanoindentation-of-human-fingernails-at-varying-relative-humidity/BDFDDD468F113A1028E738714C0BA922).
- Mineral scratch scale: [USGS, Natural Gemstones](https://pubs.usgs.gov/gip/gemstones/mineral.html); [USGS Bulletin 1042-G](https://pubs.usgs.gov/bul/1042g/report.pdf) explicitly notes Mohs values are not actual/linear values.
- WC reference specimen: [NIST SRM 2831 certificate](https://tsapps.nist.gov/srmext/certificates/2831.pdf).
- Rubber method caveat: [ASTM D1415](https://store.astm.org/d1415-06r12.html) describes IRHD and its limited comparability with durometer testing under stated specimen conditions.

Previously used generic Wikipedia URLs were not treated as evidence for exact values. Unsupported entries retain their existing source URLs pending a separate source audit. The integrated concrete record links [ASTM C39](https://www.astm.org/c0039_c0039m.html) for the test-method distinction only, not the 100 MPa point. The dimension summary marks the mixed pressure comparison as provisional.

## Validation and limitations

- Confirmed 31 plaque files for 31 curated observations by matching `subject_key`; names, keys, values and eligibility were preserved.
- No dataset rebuild or validator was run, per instruction. Lead's 4 HV0.1 reference converts to roughly 39 MPa using the Vickers pressure convention; it is intentionally not substituted for either existing lead value because sample condition and catalog intent are unresolved.
- No Luna review was available through enabled tools in this session; independent editorial review is still useful, especially for whether the pressure-axis concept should remain eligible.
