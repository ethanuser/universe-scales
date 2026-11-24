## 2026-11-24 Length source and image audit (Codex)

- Revised 63 plaques, 91 measurement links and 97 qualifier sets across Length. Wikipedia
  main measurement links 87 -> 0. All 258 display IDs and unit conversions are preserved.
  Six values changed. The old and new values and sources are in `handoff/audit-length-1123/REPORT.md`.
- The contiguous U.S. model now uses its 4,417.216 km sampled Natural Earth great circle
  and true-scale relief. It rebuilds byte for byte. The cone's gold outer segment sets its 45 µm
  scale. Orion Arm and Large Magellanic Cloud measurements describe their mapped windows.
- Replaced 65 image pairs with pinned imports and explanatory diagrams. The builder verifies
  JPEGs and credits byte for byte. Node 285 passed, Python 190 ran with one skip. Dataset,
  version, completeness and asset verification passed. Chromium's Mach-port error prevented
  production model-lab rendering. CPU previews were inspected.
