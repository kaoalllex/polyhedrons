#!/usr/bin/env bash
# E-261202-01 (PLAN.md): one shard of a slice84.py formula queue through the E-261119-02 shard runner run_b.sh (the
# E-261103-03 runner in its imported-map mode: kissat, no proof, lean UNSATs, every SAT model through the bridge and
# verify_candidate.py --all-pairs; the runner's convex controls and Roest-Vigh's pinned pair in every shard).
# Usage: [Q=slices|retry] [BUDGET=<core-s over the 8 shards>] bash run.sh SHARD -> results/<Q>/<SHARD>/
# BUDGET (default 12000: 1500 s per shard) is the runner's reservation ceiling; the PLAN's 0.25 core-h and 10 min wall
# are the session's stop rule (results/<Q>/stop.requested).
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
Q="${Q:-slices}"
[[ "$Q" =~ ^(slices|retry)$ ]] || { echo "unknown queue $Q" >&2; exit 2; }
[[ -f "$HERE/queue_$Q.json" ]] || { echo "queue_$Q.json missing: python3 slice84.py stagea|retry first" >&2; exit 2; }
mkdir -p "$HERE/results/$Q"
SHARDS=8 BUDGET="${BUDGET:-12000}" QUEUE="$HERE/queue_$Q.json" RESULTS="$HERE/results/$Q" \
  bash "$HERE/../E-261119-02-symmetric-nine-face-census/run_b.sh" "${1:?numeric shard}"
