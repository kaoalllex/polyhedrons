#!/usr/bin/env bash
# Progress of the nights, printed by overnight/launch.sh status.
HERE="$(cd "$(dirname "$0")" && pwd)"
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && PATH="$HOME/.venvs/polyhedra/bin:$PATH"
python3 "$HERE/night.py" "$HERE" status
