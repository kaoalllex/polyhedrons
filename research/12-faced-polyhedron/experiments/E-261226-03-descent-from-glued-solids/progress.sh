#!/usr/bin/env bash
# Walks and solids, printed by overnight/launch.sh status.
HERE="$(cd "$(dirname "$0")" && pwd)"
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && PATH="$HOME/.venvs/polyhedra/bin:$PATH"
python3 "$HERE/descend.py" status
