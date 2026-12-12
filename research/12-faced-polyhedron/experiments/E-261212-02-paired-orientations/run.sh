#!/usr/bin/env bash
# bash run.sh prepare, then controls, then target, then audit (PLAN.md). Each stage runs once and needs the previous gate.
# One driver starts the single-worker units, enforces the shared caps and writes a manifest per unit.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
pmset -g batt | grep -q "AC Power" || { echo "connect AC power first"; exit 1; }
exec caffeinate -dimsu python3 "$HERE/paired.py" launch "${1:?prepare, controls, target or audit}"
