## 2026-11-19 moment-of-inertia draft pass (Codex)

- Added sourced plaques and explicit rotation axes for all 30 requested stubs. Verified nine
  existing values and updated 21. The arms-in and arms-out skaters use the same illustrative
  60 kg textbook case. The Axel item cites a separate study. The Honda Accord uses measured yaw
  inertia and the Storm bowling ball uses the published low radius of gyration.
- Added five gap anchors (beach sand, small raindrop, docked Apollo 11, comet 67P, Vesta). All 39
  original display IDs are preserved. Moment of inertia now has 35 Draft items out of 44.
- Only Moment of Inertia was rebuilt. Node 283 passed, Python 178 ran with one skip. Scoped values
  and exports reproduce. The corpus verifier with `--skip-determinism`, status and version checks
  passed. The content audit flags only nine short entries outside the requested list.
- Per-item value changes, sources, assumptions and rebuild commands are in
  `handoff/draft-moment-of-inertia-1119/REPORT.md`.
