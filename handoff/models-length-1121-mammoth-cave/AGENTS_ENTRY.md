## 2026-11-21 Giant Arc absorber model and Length follow-up (Codex)

- **Putative Giant Arc** now shows the 44 main and 11 secondary Mg II absorbers
  in Lopez et al.'s Figure 5. `scripts/build_giant_arc_model.py` cross-matches
  vector marks from the CC BY manuscript to pinned JHU-SDSS DR7/DR12 catalogs.
  The 95 Mpc linkage resolves one sightline with two redshifts. The 2.7 kB GLB
  has real redshift-derived positions in comoving Mpc, with 886 Mpc maximum
  point separation. The site's ruler uses the team's rounded 3.3 Gly estimate.
  The model note explains the disputed association and the two colors. See
  `content/visualizations/models/sources/lopez-giant-arc-absorbers.md`.
- **Mammoth Cave** remains photo-only. The public GIS and cartographic materials
  reviewed do not supply a reusable 3D passage network for the 685 km inventory.
  **Magellanic Stream** remains image-only, with gas distances unresolved along
  most of the tail. Its Markdown override now matches the trailing stream's
  illustrative 140-degree arc at 55 kpc, about 440,000 light-years.
- Only Length rebuilt. All 258 display IDs and values were preserved. Node 285
  pass, Python 187 run with one skip, dataset and asset verifiers, status and
  version checks pass. The pinned CSV and GLB reproduce. Three.js loaded both
  clouds offline. Chromium's macOS sandbox failed before model lab page load.
