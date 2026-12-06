## 2026-12-02 Mass rigor audit (Codex)

- Reviewed all 58 displayed Mass entries, kept their IDs and names, and revised 36 plaques.
  Seventeen kilogram values changed. Replaced all Wikipedia measurement links and seven
  star-count mass proxies. Galaxy values now state whether they cover stars, an extended halo,
  or a specified mass estimator. The traditional Virgo Supercluster stays an explicitly
  approximate NASA benchmark. See `handoff/audit-mass-1202/REPORT.md` for the value ledger.
- Corrected the blue whale to a 30 m carcass-weight regression estimate and the Boeing 747-400
  to the 396,893 kg takeoff limit in the Pratt & Whitney table. The Betelgeuse point is the
  rounded model-range midpoint. R136 covers 2.1–25 solar-mass stars within 7 pc.
- All 58 image pairs are credited in `images/credits/mass.json`. Sagittarius A* and M87* use their
  own EHT images, the compact M60 neighbor gets its own close-up, and all four missing pairs
  were added. Six original diagrams rebuild with `scripts/build_mass_diagrams.py`. No GLBs changed.
- Rebuilt Mass only. Dataset verification without a full rebuild, 326 Node tests, 195 Python tests
  with one skip, image pairs, status and versions checks pass.
