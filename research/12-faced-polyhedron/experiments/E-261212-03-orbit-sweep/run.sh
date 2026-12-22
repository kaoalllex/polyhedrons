#!/usr/bin/env bash
# bash run.sh controls, commit results/controls, then target, then audit (PLAN.md). Each stage runs once.
# One driver starts the single-worker units, eight lanes side by side, and enforces the shared caps.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
pmset -g batt | grep -q "AC Power" || { echo "connect AC power first"; exit 1; }
power() { echo "$(date -u +%FT%TZ) $1"; pmset -g batt; } >> "$HERE/results/power.log"
power "${1:?controls, target or audit} start"
trap 'power "$1 end"' EXIT
caffeinate -dimsu python3 "$HERE/sweep.py" launch "$1"
