## 2026-11-21 Angular Velocity draft (Codex)

- Promoted all 30 assigned stubs and added two sourced benchmarks, Earth axial
  precession and the NREL 5-MW offshore wind turbine rotor. The dimension is
  32/34 at Draft or higher. All 32 prior display IDs and labels survive.
- Nine stored rates changed. Saturn uses the Cassini ring-seismology estimate
  for the deep interior (10 h 33 min 38 s, asymmetric bounds recorded).
  Pulsar now uses the approximately 150 ms spin of PSR B1509-58, which matches
  the existing Chandra and WISE image. Fastest known pulsar uses the discovery
  paper's tabulated 716.35556 Hz. See the value audit and sources in
  `handoff/draft-angular-velocity-1121/REPORT.md`.
- Rebuilt only Angular Velocity and refreshed status. Node 285 pass, Python 185
  run with one existing skip. Dataset, status, version, model asset and scope
  checks pass. The description audit flags the two remaining stubs. Chromium
  was blocked at launch for the optional targeted model lab.
