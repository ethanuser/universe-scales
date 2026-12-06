#!/bin/zsh
# Merge Codex job branches into a review worktree.
#   scripts/codex_merge/merge.sh <worktree> <job-id> [<job-id> ...]
# Generated outputs (sqlite, exports, data/*.yaml, dimension_status.json) keep the worktree's side
# and must be rebuilt afterwards with `python -m scripts.dataset.rebuild_dimension <slug>` for every
# touched dimension. Conflicting JSON sources are merged key by key (lists of {id} objects by id),
# other text conflicts keep the worktree's hunks. Restore a job's whole Length item with
# take_items.py when a model job must win over an audit. See AGENTS.md "Codex pacer".
here=${0:A:h}
cd "$1" || exit 1; shift
GEN='^(dataset/universe_scales\.sqlite|exports/sqlite/.*|exports/json/.*\.(jsonl|json)|exports/frontend/.*\.yaml|data/[^/]*\.yaml|content/dimension_status\.json)$'
for id in "$@"; do
  if git merge --no-ff --no-edit -q "codex/${id}" >/dev/null 2>&1; then echo "merged ${id}"; continue; fi
  bad=()
  for f in $(git diff --name-only --diff-filter=U); do
    if [[ $f =~ $GEN ]]; then git checkout --ours -- "$f" && git add -- "$f"
    elif [[ $f == *.json ]]; then node "$here/json3.cjs" "$f" && git add -- "$f" || bad+=$f
    else
      awk '/^<<<<<<< /{s=1;next} /^=======$/ && s==1{s=2;next} /^>>>>>>> /&&s==2{s=0;next} s!=2{print}' "$f" > "$f.tmp" && mv "$f.tmp" "$f"
      if grep -qE '^(<<<<<<<|>>>>>>>) ' "$f"; then bad+=$f; else echo "  kept ours in conflicting hunks of $f"; git add -- "$f"; fi
    fi
  done
  if (( ${#bad} )); then echo "CONFLICT ${id}: ${bad[*]}"; exit 2; fi
  git commit -q --no-edit && echo "merged ${id} (generated outputs deferred)"
done
