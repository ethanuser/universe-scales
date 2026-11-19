## 2026-11-18 Information drafts (Codex)

- Drafted all 30 assigned Information items, plus four sourced additions for gaps in
  the scale (packed ASCII, a four-byte emoji, AWS Snowball Edge 210 TB and CERN's
  27 PB of LHC data on tape in 2012). Information now has 34 Draft items out of 54
  displayed. Existing display IDs and all other dimensions were preserved.
- Corrected seven values. The 80x25 IBM PC screen includes display attributes.
  Mitochondrial DNA excludes the historical rCRS spacer. E. coli, yeast, C. elegans,
  fruit fly and rice use pinned reference sequence or assembly accessions.
  SARS-CoV-2's existing value now cites a count in RNA nucleotides.
- Rebuild only `information` with `scripts.dataset.rebuild_dimension`, then run
  `node scripts/build_status.cjs`. Node (283 pass), Python (178 run, one skip),
  dataset, status and version checks pass. Values, source decisions and remaining
  work are in `handoff/draft-information-1119/REPORT.md`.
