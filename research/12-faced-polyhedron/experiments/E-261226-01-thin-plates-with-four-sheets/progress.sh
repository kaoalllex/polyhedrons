#!/usr/bin/env bash
# Types of planes and solids per phase, printed by overnight/launch.sh status.
HERE="$(cd "$(dirname "$0")" && pwd)"
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && PATH="$HOME/.venvs/polyhedra/bin:$PATH"
python3 "$HERE/four.py" status
