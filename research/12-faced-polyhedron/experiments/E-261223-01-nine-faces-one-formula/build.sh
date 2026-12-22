#!/bin/bash
# Builds the programs of this folder.  CADICAL: a built CaDiCaL (3.0.1) source tree.
set -eu
cd "$(dirname "$0")"
CADICAL=${CADICAL:-$HOME/.cache/sat-build/cadical}
clang++ -O3 -march=native -std=c++17 -Wall -I"$CADICAL/src" -o onesat onesat.cpp "$CADICAL/build/libcadical.a"
