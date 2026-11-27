# Strain rigor batch

Integration restored seven of the entries provisionally set aside below, using a
specific measurement, design assumption or product test: concrete compression
(FHWA), distal Achilles tendon (Stokes et al.), human back skin (Ni Annaidh
et al.), NuSil MED-4027, the 1984 San Juan Bautista earthquake, dry A4 copy
paper and ISO Type 1 rubber bands. The integrated display has 14 entries, all
drafted. See [the integration ledger](../bulk-1126/REPORT.md) for final counts.

## Scope and result

Edited only `dataset/raw/curated/strain.json`, new item plaques under
`content/descriptions/strain/`, and this report. The curated JSON still contains
the same 22 names and records. Seven records remain display-eligible: LIGO
strain sensitivity, Earth tide strain, Microstrain, steel thermal expansion,
steel yield strain, aluminum yield strain, and human tendon failure strain.
No selection configuration was changed.

Added seven concise plaques for those eligible entries. They distinguish a
measured signal from a detector threshold, a defined unit from a building
measurement, and material-derived yield/thermal values from measurements of a
particular structure.

## Value changes

- **Steel yield strain:** `0.002` to `0.0012`. The DOE handbook gives carbon
  steel yield strength 30–40 ksi and elastic modulus 30,000 ksi. Their midpoint
  ratio is 35/30,000 = 0.00117, rounded to `0.0012`.
- **Aluminum yield strain:** `0.005` to `0.004`. Handbook values of 35–45 ksi
  yield strength and 10,000 ksi modulus give a midpoint ratio of 40/10,000.
- **Human tendon failure strain:** `0.08` to `0.0978`, the reported pooled
  estimate in a meta-analysis of human tendon mechanical tests. This is not a
  universal limit; tissue type and whether extension is measured across grips
  or on the tissue affect reported failure strain.

These are all material/source-trace corrections, not changes to item identity.

## Eligibility and caveats

Marked non-display-eligible because their current values are arbitrary,
underspecified, duplicate, or not supported as a measurement: Atomic thermal
vibration scale (no material/mode/temperature or protocol); Structural-health
microstrain (duplicates the definition of Microstrain); Crustal strain and
Crustal tectonic strain accumulation (same value, no site or observation
interval, and the original basis conflated strain with strain rate); Bridge
thermal expansion (no bridge, temperature interval, or restraint condition);
Steel elastic strain (no steel grade or test and overlaps the yield benchmark);
Concrete compressive failure (no mix, specimen, or test); Paper stretch (no
paper grade/direction or test); Tendon strain (no tissue/site or loading task);
Human skin stretch (no body site, orientation, or protocol); Stretch fabric
(no fabric or loading condition); Rubber band extension and Rubber band stretch
(duplicate generic benchmarks without specimen); Silicone elastomer (generic
material label but the value has no compound/test match); Balloon inflation
(no balloon material, geometry, or reference dimension). Existing values are
preserved for these records; they are not presented as sourced measurements.

The silicone source was checked against NuSil MED-4027 product data: it reports
1,050% elongation at break for that particular compound, not 200% as a general
silicone property. That mismatch is why the generic catalog item is excluded,
not why its value was silently replaced. Human skin tensile research also
reports failure strains that depend strongly on orientation and study
conditions; it does not justify the catalog's generic 20% “stretch” value.

## Sources checked

- GW150914: Abbott et al., *Observation of Gravitational Waves from a Binary
  Black Hole Merger*, [Physical Review Letters 116, 061102](https://doi.org/10.1103/PhysRevLett.116.061102).
  The catalog value is the event's characteristic peak strain order, not a
  frequency-independent sensitivity floor.
- Tidal strain: [Effect of error in theoretical Earth tide on calibration of
  borehole strainmeters](https://doi.org/10.1029/2010GL044454), reporting
  observed tidal strain amplitudes of 5–20 nanostrain in its context. The
  catalog's `1e-8` is in that order of magnitude, but is not claimed as a
  universal site value.
- Structural materials and thermal expansion: U.S. Department of Energy,
  [DOE Fundamentals Handbook: Material Science, Vol. 1](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1017-93_VOL1.pdf).
  The handbook supplies average material ranges; the yield strains are derived
  ratios. Its 12 × 10^-6 K^-1 representative steel expansion coefficient over
  the item's stated 100 K interval gives the retained `0.0012` free strain.
- Human tendon: [Relationship between tendon stiffness and failure: a
  meta-analysis](https://doi.org/10.1152/japplphysiol.01449.2012). The authors'
  estimate for human tendons is 9.78%; their discussion notes variation among
  studies and measurement methods.
- Silicone countercheck: manufacturer data for [NuSil MED-4027](https://www.nusil.com/us/en/product/27944788/med-4027high-consistency-silicone-elastomer),
  a compound-specific 1,050% elongation result.
- Skin countercheck: primary ex-vivo experiments on [human female breast skin
  under uniaxial stretching](https://pmc.ncbi.nlm.nih.gov/articles/PMC5582008/)
  and [skin failure anisotropy](https://www.nature.com/articles/ncomms7649).
- Microstrain definition and strain monitoring: NIST,
  [Nondestructive Testing and Sensor Technology for Service Life Modeling](https://nvlpubs.nist.gov/nistpubs/ir/2013/NIST.IR.7974.pdf).

No Luna-specific tool was available in this session; primary-source web
research was used directly.

## Verification / handoff

`jq empty dataset/raw/curated/strain.json` passes. The record count and names
were checked against the pre-edit list. No rebuilds, generated files, status
files, AGENTS files, commits, or staging were performed. The owner should
rebuild shared exports and review the seven eligibility decisions and three
value corrections before merging.
