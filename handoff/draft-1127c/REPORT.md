# 2026-11-27 final source audit

- **Area:** 12 plaques replace Wikipedia with constants, standards, census sources,
  the original red-cell geometry study, and institutional data. The proton and hydrogen
  examples are reference disks. Manhattan now uses 58.7 km² of Census land area. No map
  or model files were edited. Existing Area projection and footprint tests pass.
- **Brightness:** [eight source repairs](../draft-1127b-brightness/REPORT.md), including
  the lunar disk's luminance rather than moonlight illuminance, cinema peak white, and
  named display specifications. Remaining examples that may mix lux and nits are noted.
- **Force and modulus:** [nine revised force observations](../draft-1127c-force/REPORT.md)
  and [eleven Young's Modulus benchmarks](../draft-1127c-youngs-modulus/REPORT.md).
  Distinguish measured loads and product ratings, and elastic modes and material grades.
- **Frequency:** [seven improved displayed benchmarks](../draft-1127c-frequency/REPORT.md);
  three legacy rows remain raw rather than depicting a whole band as a single carrier
  or the age of the universe as a repeating event.
- **Source triage:** `./venv/bin/python scripts/dataset/audit_content.py --source-triage`
  counts missing web links, Wikipedia-only sources, incomplete provenance, and traces
  with a link, basis, and locator by dimension. It checks the catalog's metadata, not
  the accuracy of the linked source. Use `--dimension` to scope it.

The local browser showed the revised Manhattan, NFL field, Webb module, and Planck
acceleration entries. 316 Node tests and 193 Python tests (one existing skip) passed.
No queued worktrees were merged; no changes were pushed.
