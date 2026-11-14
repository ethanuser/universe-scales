#!/bin/sh
# Run by the lead outside the sandbox; never pushes or switches branches.
set -eu
cd "$(dirname "$0")/../.."
test "$(git branch --show-current)" = codex/rigor2
git diff --cached --quiet
git add -- \
  dataset/raw/curated/area.json dataset/raw/curated/volume.json \
  content/descriptions/area/influenza-virion-surface-area.md \
  content/descriptions/area/laptop-screen-area.md \
  content/descriptions/area/postage-stamp-face-area.md \
  dataset/universe_scales.sqlite exports/sqlite/universe_scales.sqlite \
  exports/json/observations.jsonl exports/json/observation_content.jsonl \
  exports/json/subjects.jsonl exports/json/writer_packets.jsonl \
  exports/json/coverage_report.json \
  exports/json/dimensions/area.json exports/json/dimensions/volume.json \
  exports/frontend/area.yaml exports/frontend/volume.yaml \
  data/area.yaml data/volume.yaml
git -c user.name=Codex -c user.email=noreply@openai.com commit \
  -m 'fix(data): define sourced representative areas and cell volumes' \
  -m 'Co-Authored-By: Codex <noreply@openai.com>'
git add -- handoff/rigor2/REPORT.md handoff/rigor2/verify_scope.py handoff/rigor2/commit.sh
git -c user.name=Codex -c user.email=noreply@openai.com commit \
  -m 'docs(data): record representative definitions and scoped checks' \
  -m 'Co-Authored-By: Codex <noreply@openai.com>'
