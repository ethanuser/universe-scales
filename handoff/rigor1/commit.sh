#!/bin/sh
# Run by the lead outside the sandbox; never pushes or switches branches.
set -eu
cd "$(dirname "$0")/../.."
test "$(git branch --show-current)" = codex/rigor1
git diff --cached --quiet
git add -- \
  dataset/raw/config/legacy_overrides.json \
  dataset/raw/legacy_yaml/length.yaml \
  dataset/raw/curated/area.json dataset/raw/curated/volume.json \
  content/descriptions/area/grain-of-salt-cross-section.md \
  dataset/universe_scales.sqlite exports/sqlite/universe_scales.sqlite \
  exports/json/observations.jsonl exports/json/observation_content.jsonl \
  exports/json/subjects.jsonl exports/json/writer_packets.jsonl \
  exports/json/dimensions/length.json exports/json/dimensions/area.json \
  exports/json/dimensions/volume.json \
  exports/frontend/length.yaml exports/frontend/area.yaml exports/frontend/volume.yaml \
  data/length.yaml data/area.yaml data/volume.yaml
git -c user.name=Codex -c user.email=noreply@openai.com commit \
  -m 'fix(data): reconcile sourced length, area and volume quantities' \
  -m 'Co-Authored-By: Codex <noreply@openai.com>'
git add -- handoff/rigor1
git -c user.name=Codex -c user.email=noreply@openai.com commit \
  -m 'docs(data): record scientific consistency audit and verification' \
  -m 'Co-Authored-By: Codex <noreply@openai.com>'
