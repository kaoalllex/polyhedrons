#!/usr/bin/env bash
# Progress of the night, printed by overnight/launch.sh status.
HERE="$(cd "$(dirname "$0")" && pwd)"
[[ -d "$HOME/.venvs/polyhedra/bin" ]] && PATH="$HOME/.venvs/polyhedra/bin:$PATH"
python3 "$HERE/../E-261222-02-fifteen-faces-by-merging/night.py" "$HERE" status
