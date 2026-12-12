#!/usr/bin/env bash
# bash run.sh prepare, then controls, then target, then audit (PLAN.md). Each stage runs once and needs the previous gate.
# One driver starts the single-worker units, enforces the shared caps and writes a manifest per unit.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
# Battery allowed for this experiment only (owner, PLAN.md amendment 1); the power state is logged per stage.
{ echo "$(date -u +%FT%TZ) ${1:-}"; pmset -g batt; pmset -g | grep -i lowpowermode || true; } >> "$HERE/results/power.log"
exec caffeinate -dimsu python3 "$HERE/paired.py" launch "${1:?prepare, controls, target or audit}"
