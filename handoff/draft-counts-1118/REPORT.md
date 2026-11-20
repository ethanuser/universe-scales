# Counts draft pass

Drafted all 30 requested Counts plaques and supplied a web source for every entry. The source data live in [counts.json](../../dataset/raw/curated/counts.json) and the prose lives in [the Counts descriptions](../../content/descriptions/counts/). The completeness meter now reports 30 Draft and 20 Stub entries. The 50 public item IDs and names are preserved. The optional expansion was omitted to preserve the current 50-item display selection.

## Value changes

Values below are the old catalog numbers and the new source-backed numbers. The four very large exact state-space counts now keep the integer in raw JSON and decimal text in the source trace. The plotted and SQLite numeric fields still use binary floating-point.

| Entry | Old | New | Source and basis |
| --- | ---: | ---: | --- |
| Naked-eye stars across the whole sky | 6,000 | 5,080 | Count of Yale Bright Star Catalogue records with visual magnitude no greater than 6.00. [CDS VizieR V/50](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=V/50) |
| Human protein-coding genes | 20,000 | 19,433 | GENCODE release 49 headline count on the main chromosomes, excluding readthrough genes. [GENCODE](https://www.gencodegenes.org/human/stats_49.html) |
| Words in the King James Bible | 783,137 | 789,628 | Word tokens in an archived Project Gutenberg edition, with the method below. [Project Gutenberg](https://www.gutenberg.org/ebooks/10) |
| Base pairs in the human genome | 3,200,000,000 | 3,054,815,472 | Exact nuclear sequence length for T2T-CHM13 v1.1, one copy of the 22 autosomes and X. [Nurk et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9186530/) |
| World population | 8,200,000,000 | 8,231,613,000 | UN medium-variant projection for mid-2025, published in thousands. [UN World Statistics Pocketbook 2025, World profile](https://unstats.un.org/UNSDWebsite/publications/pocketbook/world-stats-pocketbook-2025.pdf) |
| Neurons in the human brain | 86,000,000,000 | 86,100,000,000 | Reported mean for four adult male donors, with a sample standard deviation of 8.1 billion. [Azevedo et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19226510/) |
| Cells in a human body | 37,200,000,000,000 | 36,000,000,000,000 | Human cells in a 70 kg reference adult man. [Hatton et al., 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10523466/) |
| Synapses in the human brain | 100,000,000,000,000 | 164,000,000,000,000 | Sample mean from the neocortex of five young male donors. The value is a regional benchmark. [Tang et al., 2001](https://pure.au.dk/portal/en/publications/total-regional-and-global-number-of-synapses-in-the-human-brain-n/) |
| DES key space | 7.20575940379279 × 10^16 | 72,057,594,037,927,936 | 2^56 effective keys. [NIST FIPS 46-3](https://csrc.nist.gov/pubs/fips/46-3/final) |
| 64-bit integer values | 1.84467440737096 × 10^19 | 18,446,744,073,709,551,616 | 2^64 values for either signed or unsigned representation. [Rust Reference](https://doc.rust-lang.org/reference/types/numeric.html#integer-types) |
| Reachable Rubik's Cube positions | 4.32520032744899 × 10^19 | 43,252,003,274,489,856,000 | Exact number for the 3×3 cube in its fixed center-color frame. [Rokicki et al.](https://www.cube20.org/) |
| Molecules in a drop of water | 1.67139804654715 × 10^21 | 1.7 × 10^21 | Representative 0.050 mL at 20 °C and 0.9982 g/mL, divided by 18.0153 g/mol and multiplied by the Avogadro constant. The unrounded result is about 1.668 × 10^21. [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185), [NIST CODATA](https://physics.nist.gov/cgi-bin/cuu/Value?na), [International Pharmacopoeia](https://digicollections.net/phint/en/d/Jb/7.1.3.html) |
| Sudoku solution grids | 6.67090375202107 × 10^21 | 6,670,903,752,021,072,936,960 | Exact enumeration with fixed cells and labeled digits. [Felgenhauer and Jarvis](https://www.afjarvis.org.uk/maths/felgenhauer_jarvis_spec1.pdf) |
| Stars in the observable universe | 2 × 10^23 | 1 × 10^23 | Geometric midpoint of ESA's illustrative 10^22–10^24 range. The catalog carries the full range. [ESA](https://www.esa.int/articles/about-us/directorates/science/how-many-stars-are-there-in-the-universe) |
| Human body cells across all living humans | 3.0504 × 10^23 | 2.3 × 10^23 | 8,231,613,000 × (0.244 × 17 trillion + 0.756 × 32 trillion), rounded from 2.33 × 10^23. The age-0–14 proxy is one ten-year-old reference body. The age-15+ proxy averages the 28- and 36-trillion-cell adult models. [UN World Statistics Pocketbook 2025](https://unstats.un.org/UNSDWebsite/publications/pocketbook/world-stats-pocketbook-2025.pdf), [Hatton et al., 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10523466/) |

The other 15 plotted values matched their sources under the stated definitions. In particular, 959 counts somatic nuclei in the adult *C. elegans* hermaphrodite, including those in fused cells. The S288C yeast total includes mitochondrial DNA. The 20 billion YouTube point marks the lower threshold announced in April 2025. The IPv4 and MAC totals cover the whole bit field, including reserved patterns. [Podbilewicz and White, 1994](https://elegansfusion.net.technion.ac.il/files/2015/04/Podbilewicz-1994-Cell-fusions-in-the.pdf), [RefSeq R64 assembly report](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/146/045/GCF_000146045.2_R64/GCF_000146045.2_R64_assembly_report.txt), [YouTube](https://blog.youtube/news-and-events/happy-birthday-youtube-20/), [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html#section-3.2), [RFC 9542](https://www.rfc-editor.org/rfc/rfc9542.html#section-2.1)

## Recounting the source files

- **Bright Star Catalogue.** Decompress `catalog.gz` and read columns 103–107 inclusive as the visual magnitude. The 9,110 rows include 9,096 with a numeric magnitude. Exactly 5,080 of these have a magnitude of 6.00 or brighter. The decompressed SHA-256 is `69797549cc1605aad7ff94e9325e29a1661f2a253917faaa056d9bf20b809afd`. [Catalog data](https://vizier.cfa.harvard.edu/ftp/cats/V/50/catalog.gz), [Column documentation](https://vizier.cfa.harvard.edu/ftp/cats/V/50/ReadMe)
- **King James Bible.** Use the archived March 2011 HTML with SHA-256 `3cdf7fd88f50c8359d403546d8ed12b558c2c6bdb62296e71c70ea854882ca2b`. Stop after Revelation 22:21. Split at the 66 `h3` book headings and start each section at its first verse paragraph. Extract paragraph text, including continuations, and discard section headings and HTML tags. Decode HTML entities and count matches of `[A-Za-z]+(?:['-][A-Za-z]+)*`. The extracted text contains 31,102 chapter-and-verse markers. The token pattern excludes their numbers and treats internal apostrophes and hyphens as part of a word. [Pinned GITenberg mirror of the Project Gutenberg HTML](https://raw.githubusercontent.com/GITenberg/The-King-James-Version-of-the-Bible_10/d5c4e867a228dd4f29191616a78f25f8623d134f/10-h/10-h.htm)

## Build and verification

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension counts
node scripts/build_status.cjs
```

- Node suite passed all 283 tests. Python suite ran 178 tests with one skip and no failures.
- Counts content audit exited 1 and flagged only the 20 pre-existing Stubs. The 30 requested entries meet the Draft threshold in the production status function.
- `scripts/dataset/verify_dataset.py --skip-determinism`, `build_status.cjs --check`, `bump_versions.py --check`, and `git diff --check` passed.
- Matched the site YAML with the frontend YAML and the two SQLite copies byte for byte. Checked SQLite integrity and foreign keys. Compared the saved display IDs, the 20 unrelated visible items, and the non-Counts dataset rows against the branch baseline.
- The job edited dataset inputs, plaques, generated Counts artifacts, and the status summary. No model rebuild applies.

## Open questions

- A whole-brain synapse estimate remains open. The public item name preserves its deep link, and the plaque and source trace identify the neocortex as the represented region.
- The global cell count uses coarse age bands and three reference bodies. A finer model would need cell-count estimates across more ages and body sizes.
- Naked-eye visibility varies with the observer and sky. The catalog count is a reproducible brightness benchmark for comparison.
