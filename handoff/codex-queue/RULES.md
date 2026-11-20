# Rules for every Universe Scales Codex job

You are running unattended. Nobody will answer questions: make sensible, conservative choices,
note open questions in your report, and finish. Job id: `{{ID}}`.

## Where you are

- You are in your own git worktree on branch `codex/{{ID}}`. The sandbox keeps `.git`
  read-only: do not run `git commit`, `git stash` or anything else that writes to git. When you
  exit cleanly, the pacer commits every file left in the worktree, with your final message as
  the commit body. So delete scratch files before finishing, and make your final message a
  short commit-style summary. Never push or deploy.
- Read `AGENTS.md` (the top sections and "Map of the code", "Checks", "Known issues and traps"),
  `DESCRIPTION_STYLE_GUIDE.md` and `DATASET_PIPELINE.md` before editing.
- Python: use `{{REPO}}/venv/bin/python` (the worktree has no venv).
- Do not edit `AGENTS.md`. Write your handoff entry, in AGENTS.md's style, to
  `handoff/{{ID}}/AGENTS_ENTRY.md`; the reviewer folds it in when merging.

## Data and descriptions

- Edit the human sources (`dataset/raw/`, `content/descriptions/`), then rebuild only the
  dimensions you touched with `{{REPO}}/venv/bin/python -m scripts.dataset.rebuild_dimension <slug>`
  (run from the worktree root).
  Never run the full rebuild. Then `node scripts/build_status.cjs`.
- Every value must match its sources. Prefer primary sources (agencies, papers, standards,
  museums, datasets) over Wikipedia; Wikipedia may be a secondary link only.
- Descriptions follow DESCRIPTION_STYLE_GUIDE.md: a concise museum plaque, relevant to this
  dimension, with links on technical jargon. Never use "·" or "•" as separators anywhere.
- Do not change unrelated items, display ids or numeric values without a source; list every
  value change (old, new, source) in the report.

## 3D models (when the job touches models)

- Allowed: (a) openly licensed models or scans (CC0 or CC BY only, see `ALLOWED_LICENSES` in
  `scripts/sketchfab_models.py`), lightly processed; (b) conversions of public datasets
  (DEM, bathymetry, catalogs, CT, GIS); (c) models you build from scratch with code, when the
  geometry is set by sourced measurements.
- Every model must be reproducible: the generating code lives in `scripts/` (a new
  `build_*.py` or a section of an existing builder), deterministic, with a `--check` mode or a
  test in `tests/` that rebuilds or verifies it. Pin downloaded inputs by URL and SHA-256.
- Write a source note in `content/visualizations/models/sources/<model-id>.md`: inputs with
  URLs and licenses, every dimension used and where it comes from, processing steps, what is
  measured versus illustrative, and the exact rebuild command.
- True scale, no vertical exaggeration, no invented detail presented as measured. Keep GLBs
  compact (aim under 1.5 MB). Register through the existing registry scripts, run
  `python3 scripts/bump_versions.py` (never hand-edit `?v=`), and check the model renders with
  `node scripts/model_lab.cjs` (see "Model lab" in AGENTS.md).

## Before you finish

1. Run the checks in AGENTS.md "Checks" that your change can affect (always the node tests,
   `build_status.cjs --check` and `bump_versions.py --check`). Fix what you broke; note
   pre-existing failures without "fixing" unrelated code.
2. Write `handoff/{{ID}}/REPORT.md`: what changed, value changes, sources, models and how to
   rebuild them, checks run with results, and open questions.
3. Leave only intended changes in the worktree. A job that changes nothing counts as failed.
