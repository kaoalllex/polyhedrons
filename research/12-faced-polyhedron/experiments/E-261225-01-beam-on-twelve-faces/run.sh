#!/usr/bin/env bash
# Runner of E-261225-01 (PLAN.md).
# Day (item 1a): WORKERS=8 caffeinate -dimsu bash run.sh day      control, then the solid of the even rule; a restart goes on
# Night (item 1b): bash overnight/launch.sh 1225-01 start 6 | status | stop      it calls run.sh SHARD with SHARDS set
# Writes results/<SHARD>/ next to this file, starting with the provenance manifest (PROTOCOL.md section 5).
set -euo pipefail
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && export PATH="$HOME/.venvs/polyhedra/bin:$PATH"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"                 # research/12-faced-polyhedron
SHARD="${1:?day, test or the number of a shard}"
if [[ "$SHARD" == test ]]; then exec python3 "$HERE/beam.py" test; fi      # overnight/preflight.sh
SHARDS="${SHARDS:-1}"
[[ "$SHARD" == day ]] && WORKERS="${WORKERS:-8}" || WORKERS=1
OUT="$HERE/results/$SHARD"
mkdir -p "$OUT"
T0=$(python3 -c 'import time; print(time.monotonic_ns())')
if [[ -f "$OUT/manifest.txt" ]]; then
  echo "restarted_utc: $(date -u +%FT%TZ)" >> "$OUT/manifest.txt"
else
  {
  echo "experiment: $(basename "$HERE")"
  echo "commit: $(git -C "$ROOT" rev-parse HEAD)"
  echo "dirty_files: $(git -C "$ROOT" status --porcelain | wc -l | tr -d ' ')"
  echo "branch: $(git -C "$ROOT" rev-parse --abbrev-ref HEAD)"
  echo "shard: $SHARD"
  echo "shards: $SHARDS"
  echo "workers: $WORKERS"
  echo "host: $(uname -srm)"
  echo "python: $(python3 --version 2>&1)"
  echo "started_utc: $(date -u +%FT%TZ)"
  } > "$OUT/manifest.txt"
  python3 -m pip freeze > "$OUT/pip-freeze.txt" 2>/dev/null || true
fi
finish() {
  rc=$?; T1=$(python3 -c 'import time; print(time.monotonic_ns())')
  { echo "finished_utc: $(date -u +%FT%TZ)"; echo "exit_status: $rc"; echo "wall_seconds: $(((T1 - T0) / 1000000000))"
    echo "core_hours: $(python3 -c "print(round($((T1 - T0)) * $WORKERS / 3600000000000, 3))")"; } >> "$OUT/manifest.txt"
}
trap finish EXIT

# ---- the experiment ----
if [[ "$SHARD" == day ]]; then
  rm -f "$HERE/results/stop.requested"
  python3 -u "$HERE/beam.py" day "$WORKERS" 2>&1 | tee -a "$OUT/day.log"
else
  python3 -u "$HERE/beam.py" night "$SHARD" "$SHARDS"
fi
