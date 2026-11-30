## Length primary-source audit, part 1 (Codex)

- Replaced Wikipedia measurement links for 29 Length entries with original studies, structural
  deposits, or institutional references. Revised plaques and added measurement definitions,
  source locators and derivations. Only Length was rebuilt. All 258 display IDs are retained.
- Five changes: insulin 5 → 3 nm (diffusion-equivalent diameter), T4 200 → 220 nm (head plus
  extended tail), mimivirus 600 → 750 nm (with fibers), cone 45 → 35 µm (foveolar outer
  segment), and tardigrade 500 → 152 µm (the fixed nano-CT specimen).
- The cone diagram now calibrates its gold outer segment at 15 model units. Tardigrade uses its
  existing native 152 µm reference. T4 keeps its head-to-tail model-unit reference. No GLBs were
  changed. Cone and Mycoplasma rebuilds match tracked GLBs.
- Node 285 pass, Python 190 run with one skip, dataset verifier, status, versions, model asset
  verification and scoped diff checks pass. The model lab could not launch Chromium in the
  sandbox. The cone rendered in the CPU preview. Details and all sources are in
  `handoff/length-sources-1-1123/REPORT.md`.
