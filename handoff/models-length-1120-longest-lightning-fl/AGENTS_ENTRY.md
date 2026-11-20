## 2026-11-19 lightning footprint and acoustic ruler (Codex)

- **Longest Lightning Flash** uses `goes16-2017-megaflash`. Its 829 km scale
  is the WMO horizontal extent. Cyan marks sample the published GOES-16
  footprint on Earth at true curvature. Channel heights were unmeasured.
- **Baryon Acoustic Oscillation Scale** uses `planck-bao-sound-horizon`, an
  idealized wavefront octant with a 147.09 Mpc comoving radius. The value
  replaces the rounded 150 Mpc with the Planck Table 2 estimate. The sparse
  BOSS slice remains unregistered.
- **Magellanic Stream** stays photo-only. The plaque distinguishes the
  200° stream-plus-Leading-Arm observation from the approximate physical
  length. The distance to most of the gas is unknown.
- Build both assets with `scripts/build_length_measurement_models.py
  --register` or verify with `--check`. Length alone was rebuilt and all
  258 display IDs were preserved. Mammoth Cave is the streaming lab's new
  photo-only fixture. GLB round trips, loader audit, CPU views, and tests pass.
  The sandbox blocked the Chromium model lab. See the job report for details.
