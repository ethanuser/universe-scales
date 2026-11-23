## 2026-11-21 Length rigor audit (Codex)

- Audited all 11 remaining Draft entries and updated 100 Developed entries. 83 plaques revised,
  90 measurement-source links changed. The Magellanic Stream plaque and image now use the 140°
  trailing arc at an assumed 55 kpc. The siphonophore plaque follows the roughly 46 m outer turn.
- Six item values changed with sources: Everest 8,848.86 m, Io 3,642.98 km, Ganymede 5,262.4 km,
  the exact astronomical unit, Halley's pinned major axis, and Sedna's pinned aphelion. Halley and
  Sedna were rebuilt with one model unit per sourced ruler span via
  `scripts/build_space3d2_models.py --only orbits`. The new geometry regression checks the
  catalog against the pinned JPL inputs and GLB ruler endpoints.
- Eleven CC0 image pairs cover wavelength examples, the Magellanic Stream, the astronomical unit
  and Pluto's orbital span. Reproduce with `handoff/audit-length-1121/rebuild_images.py`.
- Only Length exports were rebuilt. All 258 display IDs were preserved. Node 285 pass, Python
  186 run with one skip, description and dataset audits, asset verification, status and version
  checks pass. Both orbit files passed offline production-loader and CPU preview checks.
  Chromium launch is blocked by the sandbox. Exact values, sources, commands and review gaps
  are in `handoff/audit-length-1121/REPORT.md`.
