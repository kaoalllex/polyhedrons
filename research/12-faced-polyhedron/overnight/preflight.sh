#!/usr/bin/env bash
# Before a long run is handed over: bash overnight/preflight.sh EXPERIMENT_FOLDER [more .py and .sh files]
#   1. ruff (undefined names, unused variables) and shellcheck on the scripts of the experiment;
#   2. "run.sh test" of the experiment: every exact check of the runner on all known solids and on a damaged copy of each,
#      and a short unit of every C++ program built with SAN=1 (reviews/2026-12-24-balanced-planes/cc.sh).
# It takes about a minute and starts nothing long.  Tools: python3 -m pip install ruff, brew install shellcheck.
set -euo pipefail
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && export PATH="$HOME/.venvs/polyhedra/bin:$PATH"
E="${1:?folder of the experiment}"; shift
py=("$E"/*.py); sh=("$E"/*.sh "$(dirname "$0")/launch.sh")
for f in "$@"; do if [[ "$f" == *.py ]]; then py+=("$f"); else sh+=("$f"); fi; done
ruff check --isolated --select E9,F --ignore F403,F405 --output-format concise "${py[@]}"
shellcheck -S warning -f gcc "${sh[@]}" && echo "shellcheck: clean"
grep -q '== test' "$E/run.sh" || { echo "run.sh has no test mode: add one (experiments/_template/run.sh)" >&2; exit 1; }
bash "$E/run.sh" test
echo "preflight passed: $(basename "$E")"
