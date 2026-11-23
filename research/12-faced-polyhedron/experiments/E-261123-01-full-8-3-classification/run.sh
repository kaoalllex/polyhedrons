#!/usr/bin/env bash
# E-261123-01 (PLAN.md): one shard of a full83.py formula queue through the E-261119-02 shard runner run_b.sh (the
# E-261103-03 runner in its imported-map mode: kissat, no proof, lean UNSATs, every SAT model through the bridge and
# verify_candidate.py --all-pairs; the runner's convex controls and Roest-Vigh's pinned pair in every shard).
# Usage: [Q=c0|c1..c9|retry|models] [BUDGET=<core-s over the 10 shards>] bash run.sh SHARD -> results/<Q>/<SHARD>/
# BUDGET (default 30000: 3000 s per shard, ~37 min of dispatch) is the runner's reservation ceiling; the PLAN's
# 12 core-h for the formulas and 50 min per lab job are the session's stop rule (results/<Q>/stop.requested).
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
Q="${Q:-c0}"
[[ "$Q" =~ ^(c[0-9]|retry|models)$ ]] || { echo "unknown queue $Q" >&2; exit 2; }
[[ -f "$HERE/queue_$Q.json" ]] || { echo "queue_$Q.json missing: python3 full83.py build|split|followup first" >&2; exit 2; }
mkdir -p "$HERE/results/$Q"
BUDGET="${BUDGET:-30000}" QUEUE="$HERE/queue_$Q.json" RESULTS="$HERE/results/$Q" \
  bash "$HERE/../E-261119-02-symmetric-nine-face-census/run_b.sh" "${1:?numeric shard}"
