# Odor concentration draft

Promoted all 29 requested items from Stub to Draft and added ethanol and propane. The dimension now
has 31 Drafts across 31 displayed observations. The introduction defines the points as study-specific
human detection thresholds in air and distinguishes detection from identifying an odor or judging its
strength. The 29 original display IDs are preserved, including Limonene’s `:2` ID. The duplicate
20 ppbv Limonene seed is deprecated and hidden. Its unsupported number is retained in the archived raw row.

The [curated observations](../../dataset/raw/curated/odor-concentration.json) hold source figures,
units, locators, and conversion details. The [plaques](../../content/descriptions/odor-concentration)
connect each benchmark to a smell, a sensory effect, or another point on the scale.

## Value changes

All plotted values below are in ppbv. The study references are keyed below the table.

| Item | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Geosmin | 0.001 | 0.0065 | N, geosmin |
| Skatole | 0.001 | 0.0056 | N, skatole |
| 2-Methylisoborneol | 0.002 | 0.02 | Z, air threshold reported in both ppbv and ng/L |
| Indole | 0.01 | 0.3 | N, indole |
| 2-acetyl-1-pyrroline | 0.03 | 0.0066 | H, midpoint of 0.02–0.04 ng/L |
| Allyl methyl sulfide | 0.1 | 0.14 | N, methyl allyl sulfide |
| Dimethyl disulfide | 0.1 | 2.2 | N, dimethyl disulfide |
| Dimethyl sulfide | 0.1 | 3 | N, dimethyl sulfide |
| Ethanethiol | 0.1 | 0.0087 | N, ethyl mercaptan |
| p-Cresol | 0.1 | 0.054 | N, p-cresol |
| Methanethiol | 0.3 | 0.07 | N, methyl mercaptan |
| Hydrogen sulfide | 0.5 | 0.41 | N, Table 2 benchmark |
| 1-octen-3-ol | 1 | 0.34 | P, 0.00177 µg/L for the racemate |
| Benzaldehyde | 1 | 9.8 | P, 0.0426 µg/L |
| Isovaleric acid | 1 | 0.078 | N, isovaleric acid |
| Trimethylamine | 1 | 0.032 | N, trimethylamine |
| Vanillin | 3 | 0.14 | H, midpoint of 0.6–1.2 ng/L |
| Butyric acid | 10 | 0.19 | N, n-butyric acid |
| Eugenol | 10 | 0.037 | H, midpoint of 0.2–0.3 ng/L |
| Linalool | 10 | 0.51 | L, 3.2 ng/L across eight panelists |
| Menthol | 10 | 30 | M, approximately 0.03 ppmv from the log plot |
| Limonene | 15 | 38 | N, limonene without a specified enantiomer |
| Methyl salicylate | 20 | 16100 | A, 16.1 ppmv historical detection benchmark |
| Isoamyl acetate | 50 | 25 | I, published 0.025 ppmv benchmark |
| Pyridine | 50 | 63 | N, pyridine |
| Acetic acid | 1000 | 6 | N, acetic acid |
| Ethyl acetate | 1000 | 870 | N, Table 2 benchmark |
| Acetone | 2000 | 42000 | N, acetone |
| Ammonia | 5000 | 1500 | N, ammonia |

### Sources and conversions

- **N.** Nagata tested human detection against odor-free air with the triangle odor bag method.
  Table 2 gives volume fractions in ppmv, multiplied by 1,000 for the catalog. Section 2.4 discusses
  recovery corrections for odorants lost during dilution. Section 4 compares repeated measurements
  and shows the spread even within one method. [Japan Ministry of the Environment, printed pp. 119–127](https://www.env.go.jp/en/air/odor/measure/02_3_2.pdf)
- **Z.** Zhou estimated the 2-methylisoborneol threshold from an air-olfactometer intensity curve.
  The entry uses the study's rounded 0.02 ppbv figure. Section 5.3.4 also reports 0.1 ng/L air with
  one significant figure. [UCLA study, §5.3.4 and Figure 5.4](https://escholarship.org/content/qt7vr6d69b/qt7vr6d69b_noSplash_0eb700b10b0bb7344f87db0c948560d5.pdf)
- **H.** Blank, Fischer and Grosch report triplicate sniff-port ranges in ng/L air. The plot uses
  arithmetic midpoints and retains the converted range endpoints in the observations. [Linden honey study, Table 5](https://doi.org/10.1007/BF01028316), [readable author copy](https://www.researchgate.net/publication/226038303_Intensive_neutral_odourants_of_linden_honey_Differences_from_honeys_of_other_botanical_origin)
- **P.** A Firmenich perfumery patent tabulates air thresholds. Its 1-octen-3-ol entry specifies
  an equal mixture of the two enantiomers. Benzaldehyde appears in the same table. [US20190264133A1, Table 5](https://patents.google.com/patent/US20190264133A1/en)
- **L.** Elsharif, Banerjee and Buettner give the geometric mean of eight sniff-port thresholds.
  [Linalool and derivatives study, Table 3](https://doi.org/10.3389/fchem.2015.00057)
- **M.** The menthol point is an approximate reading of the mean odor threshold for participants
  with typical smell function. [Cometto-Muñiz and Cain, Figure 1](https://escholarship.org/uc/item/0mv466n9)
- **A.** Allison and Katz's historical odorometer benchmark agrees with the 16.1 volume parts per
  million shown in the 1921 reproduction of their odor figures. [Allison and Katz, pp. 336–338](https://doi.org/10.1021/ie50112a024), [1921 reproduction, Table II, p. 361](https://www.gutenberg.org/cache/epub/71931/pg71931-images.html)
- **I.** A NASA technical report cites a previously documented airborne human detection threshold.
  [NASA Technical Reports Server](https://ntrs.nasa.gov/citations/20140005959)

Airborne mass concentrations are converted using the ideal-gas molar volume at 25 °C and 1 atm.
Multiply ng/L by 24.465 L/mol and divide by the molar mass in g/mol to get ppbv. Multiply µg/L by
1,000 first. The conversion conditions are a catalog assumption for the mass-based sources.

## Additions

- **Ethanol**, 520 ppbv, fills the gap between pyridine and ethyl acetate. The plaque distinguishes
  the concentration above a drink from the drink's alcohol content. [Nagata, Table 2, p. 122](https://www.env.go.jp/en/air/odor/measure/02_3_2.pdf)
- **Propane**, 1,500,000 ppbv, extends the upper end. The figure refers to the lab sample.
  The plaque relates the familiar smell of bottled propane to its trace ethanethiol additive.
  [Nagata, Table 2, p. 122](https://www.env.go.jp/en/air/odor/measure/02_3_2.pdf), [CPSC odorization report](https://www.cpsc.gov/s3fs-public/propanept1.PDF)

## Models and rebuild

The dimension uses the standard chart and descriptions.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension odor-concentration
node scripts/build_status.cjs
```

## Open questions

- Can a newer calibrated air-panel measurement replace the historical methyl salicylate benchmark?
  Several recent food studies use liquid concentrations, and the threshold can vary with the
  way a vapor is presented.
- A single modern study covering more compounds could make the less comparable points easier to
  interpret. In particular, the patent tables give limited panel detail, and the NASA isoamyl
  acetate figure is a cited benchmark.

## Verification

- Node passed 285 tests. Python ran 189 tests with one skip and emitted the existing neuron
  builder SQLite resource warnings.
- Dataset verification passed with `--skip-determinism`, and the Odor Concentration scoped
  rebuild passed its dry run.
- The content audit found no issues across the 31 plaques. Status, asset-version references
  and diff whitespace checks passed.
- Comparison with the starting worktree confirmed all 29 display IDs and names, the 29 plotted
  value changes, two additions and 31 source locators. The frontend YAML copies and SQLite
  copies match byte for byte. The comparison also confirmed identical unrelated observations,
  content, source links and qualifiers in SQLite, and identical unrelated rows in the four
  affected JSONL exports.
