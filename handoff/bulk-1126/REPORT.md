# Scientific description pass, 2026-11-26

Added 177 Markdown plaques across eight dimensions, including nine observations
not selected for display. The quantity records remain in curated JSON. The
site's status report went from 1,591 to 1,759 drafts; it does not certify the
underlying measurement or mark an item owner-reviewed.

| Dimension | Displayed before | Displayed after | Drafted before | Drafted after |
| --- | ---: | ---: | ---: | ---: |
| Counts | 50 | 50 | 30 | 50 |
| Frequency | 54 | 54 | 34 | 54 |
| Hardness | 23 | 23 | 0 | 23 |
| Information Rate | 52 | 58 | 32 | 58 |
| Mass | 54 | 58 | 34 | 58 |
| Strain | 20 | 14 | 0 | 14 |
| Temperature | 52 | 52 | 32 | 52 |
| Thermal Conductivity | 22 | 21 | 0 | 21 |

## Measurement and display changes

- **Counts:** Replaced vague atom and total-particle labels with baryons
  (9e79) and CMB photons plus relic neutrinos and antineutrinos (2.67e89), using
  the same horizon volume as the catalog. Observation IDs are unchanged.
  Sources: [Planck cosmology](https://doi.org/10.1051/0004-6361/201833910),
  [Fixsen's CMB temperature](https://doi.org/10.1088/0004-637X/707/2/916).
  Sourced or clarified the mole, SHA output spaces, elliptic-curve key counts
  and legal Go positions. The Go counting problem is static legal board
  positions, not game histories.
- **Frequency:** Values unchanged; distinguish bandwidth, tuned frequency,
  frequency of a carrier or physical transition, and approximate hearing range.
- **Information Rate:** PCIe 6.0 x16 is 944 Gbit/s after non-transaction-packet
  reservations (but before transaction headers), not the PCIe 5.0 128b/130b
  conversion. Both PCIe entries are one-direction. The new display target adds
  six eligible entries without displacing existing points. See the
  [worker notes](../bulk-1126-information-rate/REPORT.md).
- **Mass:** Mercury, Mars, Earth, Jupiter and Sun use NASA fact-sheet masses.
  Cygnus X-1 is 4.22e31 kg from [radio and optical orbital modeling](https://arxiv.org/abs/2102.09091).
  Andromeda (2.82e42 kg) and the Milky Way (2.11e42 kg) use the same
  [Local Group kinematic model](https://doi.org/10.1051/0004-6361/202554778).
  The observable-universe mass is 9.6e53 kg from the Planck mean matter density
  (ordinary and dark matter, not dark energy or radiation). The traditional
  Virgo Supercluster retains NASA's approximate 2e45 kg; it is not Laniakea.
  See the [worker notes](../bulk-1126-mass/REPORT.md).
- **Temperature:** Lead 600.6 K (NIST lead reference), candle 1,600 K (upper
  end of a projected flame-temperature measurement), gas stove 2,000 K
  (laboratory methane-air proxy), Sun 5,772 K (IAU nominal), white dwarf
  105,000 K (PG 0948+534), LHC 3.45e12 K
  ([ALICE inverse slope](https://arxiv.org/abs/1509.07324), not a peak).
- **Strain:** Restored the earthquake, concrete, paper, Achilles tendon, skin,
  rubber-band and silicone examples with named tests or standards. Seven
  originally displayed entries are now hidden: atomic-vibration scale,
  structural-health microstrain, crustal tectonic accumulation, bridge
  expansion, steel elastic strain, stretch fabric and balloon inflation.
  Steel yield strain returns as a source-defined benchmark. See the
  [worker notes](../bulk-1126-strain/REPORT.md).
- **Thermal Conductivity:** Air is 0.0264 and carbon dioxide 0.0168 W/(m K),
  both at 300 K and 100 kPa. The generic Aerogel duplicate is hidden; the
  silica-aerogel point remains a provisional estimate. See the
  [worker notes](../bulk-1126-thermal-conductivity/REPORT.md).
- **Hardness:** Retained numeric values but made the axis provisional and
  distinguished indentation, scratch rank, durometer and compression tests.
  Six ill-defined values are no longer tagged as measured. A follow-up should
  select a comparable indentation series or split the measurement scales.
  See the [worker notes](../bulk-1126-hardness/REPORT.md).

## Assets and rebuild

The two renamed Counts entries reuse their original and thumbnail files.
The four planets newly displayed in Mass reuse the corresponding Length pairs
from `handoff/images3/all-length-manifest.json`. No new mesh claims or registry
entries. Rebuilt the eight dimensions individually; other dimension JSON/YAML
exports are untouched. Added numerical regressions for the cosmic counts and
mass, PCIe framing, ALICE energy conversion and room-temperature carbon dioxide.

## Verification

- Node: 292 tests passed. Python: 189 run, one skipped.
- Scoped dataset verification (full-build determinism skipped), dimension
  status, version references, and all 285 registered GLB assets verified.
- Chromium rendered sample plaques and source data in all eight dimensions,
  including the renamed baryon item at a 390 px viewport. All six newly copied
  image pairs decoded through the site's own image paths.
