#!/usr/bin/env bash
# bash run.sh controls   then, only after a full pass,   bash run.sh target
# One driver starts the single-worker units, enforces the shared caps and writes a manifest per unit (PLAN.md).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
pmset -g batt | grep -q "AC Power" || { echo "connect AC power first"; exit 1; }
exec caffeinate -dimsu python3 "$HERE/orient12.py" launch "${1:?controls or target}"
