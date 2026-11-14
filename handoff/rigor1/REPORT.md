# rigor1 scientific consistency audit

2026-11-12. Branch `codex/rigor1`, baseline `8e25563`. Reviewed all **258 Length,
47 Area and 55 Volume displayed items**. Corrected 21 values, their derivation
metadata/source URLs and affected seeded descriptions; made five narrowly scoped
plaque/description corrections listed below. No runtime code, images, model
registries, model source notes or model builders changed.

## Changes

Numbers below are abbreviated; the raw inputs and generated exports retain the
calculated values. SI means m, m² or m³ according to dimension. Each linked source
was opened; source measurements and assumed geometry are distinguished in qualifiers.

| Item | Dimension | Old → new (SI) | Opened source |
| --- | --- | --- | --- |
| Betelgeuse Diameter | length | 1e+12 → 1.0630296e+12 | [Source](https://arxiv.org/abs/2006.09837v5) |
| Orion Nebula | length | 2.4e+17 → 2.27057531e+17 | [Source](https://science.nasa.gov/solar-system/skywatching/night-sky-network/a-flame-in-the-sky-the-orion-nebula/) |
| Galaxy Diameter | length | 1e+21 → 9.46073047e+20 | [Source](https://imagine.gsfc.nasa.gov/ask_astro/galaxies.html) |
| Local Group | length | 1e+23 → 9.46073047e+22 | [Source](https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html) |
| SARS-CoV-2 virion cross-section | area | 7.9e-15 → 6.50388219e-15 | [Source](https://pubmed.ncbi.nlm.nih.gov/32805734/) |
| Grain of salt cross-section | area | 7.9e-09 → 1.96349541e-07 | [Source](https://ucanr.edu/program/uc-master-food-preserver-program/article/salt-only-rock-we-eat-may-2025) |
| Credit card face area | area | 0.004998 → 0.004620688 | [Source](https://www.iso.org/fr/standard/31432.html) |
| A5 sheet area | area | 0.0155 → 0.03108 | [Source](https://preview.sist.si/sist-preview/36631/c0883203ea25445c9992bb09343620c5/ISO-216-2007.pdf) |
| Rhode Island | area | 4e+09 → 2.67776281e+09 | [Source](https://www.census.gov/quickfacts/fact/table/RI/LND110220) |
| Texas | area | 6.962e+11 → 6.76680625e+11 | [Source](https://www.census.gov/quickfacts/fact/table/TX/LND110220) |
| Milky Way stellar disk area | area | 7e+41 → 7.02973933e+41 | [Source](https://imagine.gsfc.nasa.gov/ask_astro/galaxies.html) |
| Local Group cross-sectional area | area | 6.6e+45 → 7.02973933e+45 | [Source](https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html) |
| Virgo Supercluster cross-sectional area | area | 8.2e+47 → 7.02865383e+47 | [Source](https://imagine.gsfc.nasa.gov/features/cosmic/local_supercluster_info.html) |
| SARS-CoV-2 virion volume | volume | 4.2e-22 → 3.94568853e-22 | [Source](https://pubmed.ncbi.nlm.nih.gov/32805734/) |
| Grain of salt volume | volume | 5.2e-13 → 6.54498469e-11 | [Source](https://ucanr.edu/program/uc-master-food-preserver-program/article/salt-only-rock-we-eat-may-2025) |
| Betelgeuse volume | volume | 1e+38 → 6.28976899e+35 | [Source](https://arxiv.org/abs/2006.09837v5) |
| Oort Cloud volume | volume | 1.75e+48 → 1.40237721e+49 | [Source](https://science.nasa.gov/solar-system/oort-cloud/facts/) |
| Orion Nebula volume | volume | 5.6e+51 → 6.12923619e+51 | [Source](https://science.nasa.gov/solar-system/skywatching/night-sky-network/a-flame-in-the-sky-the-orion-nebula/) |
| Milky Way disk volume | volume | 7.9e+60 → 6.65064691e+60 | [Source](https://imagine.gsfc.nasa.gov/ask_astro/galaxies.html) |
| Local Group volume | volume | 4.1e+68 → 4.43376461e+68 | [Source](https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html) |
| Virgo Supercluster volume | volume | 4.2e+72 → 4.43273768e+71 | [Source](https://imagine.gsfc.nasa.gov/features/cosmic/local_supercluster_info.html) |

Conventions:

- **Betelgeuse:** Joyce et al. (2020), 764 solar radii, with the paper's asymmetric
  model uncertainty recorded. Convert with the [IAU nominal solar radius](https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf),
  695,700,000 m. Both dimensions now use the same central estimate; this is a
  chosen published convention, not a claim that the star has a fixed or precisely known edge.
- **Oort Cloud:** retain Length's 200,000-au diameter and use its 100,000-au
  outer radius in Volume. Volume explicitly includes the cavity and is not the
  summed volume of comets. NASA calls the boundary uncertain and hypothetical.
- **Salt:** choose UC's directly characterized approximately 0.5 mm canning/pickling
  salt, replacing the unsupported “coarse” label. Area and Volume explicitly use
  a sphere; the source describes rounded cubes, so these are illustrative
  geometric estimates, not measured solid-crystal volumes.
- **Milky Way:** 100,000-ly disk diameter and 1,000-ly cylindrical thickness.
  **Local Group:** representative 10-million-ly diameter. **Orion:** representative
  24-ly span used as a spherical envelope, with no inferred measured depth.
  **Virgo:** retain Length's rounded 9.46e23 m span and explicitly label the
  spherical comparison despite its flattened, irregular real structure.
- **SARS-CoV-2:** Ke et al.'s 91 nm sample mean envelope diameter, matching Length's
  “Virus,” excluding spikes. Area/volume of a sphere at the mean diameter are not
  the mean area/volume of a distribution of particles.
- **Paper/card:** ISO A5 is 148 × 210 mm; ID-1 is 85.60 × 53.98 mm. Card area is
  the nominal bounding rectangle, without subtracting rounded corners.
  **States:** replace approximate total areas mislabeled as land with Census 2020
  land areas, excluding water.

Unit conversions use opened [JPL astrodynamic parameters](https://ssd.jpl.nasa.gov/astro_par.html)
(au; Julian year and light speed for ly) and [NIST area conversions](https://www.nist.gov/pml/us-surveyfoot/revised-unit-conversion-factors)
(square miles). The seven previously pinned planetary radii were checked against
the opened [JPL physical-parameters table](https://ssd.jpl.nasa.gov/planets/phys_par.html);
their Area/Volume values need no correction.

## All deviations over 10%

Signed error is `(stored / recomputed - 1) × 100`, measured against the **original**
matching Length value unless stated otherwise. “Paired” means independently
inferring the radius from the other dimension's Area/Volume. Every flagged
comparison appears here; the full 102-row worksheet is [geometry.csv](geometry.csv).

| Item / dimension | Original discrepancy | Diagnosis and disposition |
| --- | --- | --- |
| Betelgeuse / Volume | +18,998.6% | Gross volume error. Old Length implied 5.236e35 m³; both now share the sourced radius. |
| Oort Cloud / Volume | −87.5% | Different outer radii, not bad sphere arithmetic. Adopt Length's convention. |
| Virgo / Area | +16.7%; paired −73.9% | Inconsistent characteristic radii. Align to Length and qualify spherical envelope. |
| Virgo / Volume | +847.5%; paired +651.9% | Much larger implied sphere. Align to Length. |
| Local Group / Area | −16.0% | Its summary used a 1.5 Mpc radius, unlike rounded Length. Adopt one explicit 10-Mly span. |
| Local Group / Volume | −21.7% | Same mixed-radius convention as Area. Recompute consistently. |
| Milky Way / Area | −10.9% | Coarsely rounded Length and Area used different effective diameters. Adopt sourced 100,000 ly. |
| Milky Way / Volume | +18.8% against adopted NASA disk | Original thickness absent, so not independently reconstructible from Length alone. Record sourced thickness and recompute. |
| Orion / Volume | −22.6% | Inconsistent approximate span. Adopt NASA's 24 ly in both dimensions; sphere is only an envelope. |
| SARS-CoV-2 / Area | +21.5%; paired +16.5% | Different implicit diameters. Align to the Length sample's envelope mean. |
| SARS-CoV-2 / Volume | paired −20.5% | Align with Area and Length; old Volume alone was within 10% of Length. |
| Water molecule / Volume | +175.5% for a hypothetical sphere | **Not a valid shape equivalence.** Selected molecular-volume definition is undocumented; left unchanged, not certified. |
| E. coli / Volume | −76.1% for a hypothetical sphere | **Not a valid shape equivalence.** Length is a rod's long axis; width/end geometry are missing. No forced spherical correction. |
| Red blood cell / Area | −30.4% for a hypothetical sphere | **Not a valid shape equivalence.** Biconcave membrane area is not spherical area at the cell diameter. |
| Red blood cell / Volume | −66.4% for a hypothetical sphere | **Not a valid shape equivalence.** Same biconcave-shape issue; retain physiological volume. |

Salt has no Length counterpart and originally had no numerical input; the “coarse”
claim was unsupported. The old Area/Volume agree with each other at approximately
0.1 mm. A5 was approximately 50.1% below ISO's area; credit-card area was 8.2% high.
Rhode Island's old value was 49.4% above Census land area; Texas was 2.9% high.
Those are additional source/definition checks, not radius comparisons.

The worksheet also recomputes every available original numerical qualifier or
summary input (19 entries), 47 Length comparisons including invalid-shape
diagnostics, and 40 paired checks. Non-geometric entries and missing inputs are
explicit, rather than silently treated as spheres. All applicable post-change
comparisons are within 10%.

## Text sweep and remaining limitations

Read the displayed descriptions/plaques for all 360 items and compared explicit
own-quantity numbers, dimensions and scale comparisons with their values, allowing
rounding and stated ranges. Five body-text corrections; all other prose retained:

| Item | Dimension | Old → new | Evidence |
| --- | --- | --- | --- |
| Grain of salt cross-section | Area | “coarse” → “canning-salt” | [UC measurements](https://ucanr.edu/program/uc-master-food-preserver-program/article/salt-only-rock-we-eat-may-2025) |
| Betelgeuse Diameter | Length | photosphere beyond Jupiter → inside Jupiter at adopted radius | [Joyce et al.](https://arxiv.org/abs/2006.09837v5), [NASA Jupiter orbital distance](https://science.nasa.gov/jupiter/jupiter-facts/) |
| Weak Force Range | Length | proton “340 times wider” → charge radius “340 times this force's reach” | [NIST rms radius](https://physics.nist.gov/cuu/Constants/Table/allascii.txt); ratio to existing range is about 342. |
| ISS Orbital Altitude | Length | “a couple” → “about three” cm above a one-metre globe | [NASA altitude](https://www.nasa.gov/international-space-station/), [JPL Earth radius](https://ssd.jpl.nasa.gov/planets/phys_par.html); existing pair gives 3.17 cm. |
| M87 Jet | Length | ring “millions of times smaller” → “far smaller” | [NASA jet span](https://science.nasa.gov/asset/hubble/galaxy-m87-jet-annotated/); existing Length entries imply about 459,000, so remove the overstated ratio. |

Remaining, unchanged:

- Water molecule volume has no density, physical boundary or geometric input.
  Bulk volume per molecule and a diameter-based sphere are different definitions;
  the record does not establish which was intended. Human cell volume lacks a
  specified cell type/diameter. E. coli lacks a width. These need source/definition
  work, not arithmetic substitutions.
- Influenza Area/Volume agree internally but lack an explicitly recorded radius;
  no corresponding influenza Length item exists. Many unchanged geometric entries
  likewise retain formula-only metadata, although their available Length/paired
  checks pass. This audit does not upgrade them to independently sourced measurements.
- Solar System's prose describes gravitational influence although its small plotted
  diameter does not include the Oort Cloud. No unique gravitational edge is defined.
  Astronomical Unit's prose conflates a fixed unit with the variable Earth–Sun
  separation; its numerical value is a tolerable rounded conversion. Leave these
  definition/editorial questions to the owner rather than silently selecting a new boundary.
- Display-selection duplicates/hidden alternatives are outside the requested
  55/47-item audit. No hidden candidate was promoted or deleted. Secondary facts
  unrelated to each item's own dimension were not comprehensively fact-checked.
- Changed Length calibrations and the Texas area will affect views that consume
  dataset values. Presentation assets were deliberately untouched and were not
  visually reviewed in this no-model job.

## Checks and delivery

| Check | Result |
| --- | --- |
| `./venv/bin/python -m scripts.dataset.rebuild_dimension length` (also `area`, `volume`) | Pass; only those dimensions published. |
| `node --test tests/*.test.cjs tests/*.test.mjs` | 270 passed, 0 failed. |
| `./venv/bin/python -m unittest discover -s tests -p 'test_*.py'` | 169 run, 1 existing skip, 0 failures. |
| `./venv/bin/python scripts/dataset/verify_dataset.py --skip-determinism` | Pass, baseline and final. |
| `./venv/bin/python handoff/rigor1/audit.py` | 102 rows; all applicable post-change comparisons within 10%. |
| `./venv/bin/python handoff/rigor1/verify_scope.py` | Pass: staged rebuild exactly reproduces all three dimension JSON/YAML exports and relational observation/content/qualifier/source-link rows; SQLite copies identical. All 2,106 unrelated rows per observation/content/writer JSONL export preserved. |
| `node scripts/build_status.cjs --check`; `git diff --check` | Pass. |

The corpus-wide verifier's optional in-place full rebuild was deliberately skipped,
as the pipeline warns it can rewrite unrelated dimensions. The separate staged
rebuild above checks reproducibility without publishing unrelated outputs.

**Commit blocked by sandbox:** `git add` could not create
`/Users/ethan/Documents/GitHub/universe-scales/.git/worktrees/rigor1/index.lock`
(`Operation not permitted`). No commit was created; no push/merge/rebase/branch
switch occurred. [commit.sh](commit.sh) stages an explicit allowlist and creates
two commits with the required Codex footer when run outside this sandbox. It
checks the branch and refuses a pre-existing staged diff. The pre-existing
untracked `venv` symlink is excluded.
