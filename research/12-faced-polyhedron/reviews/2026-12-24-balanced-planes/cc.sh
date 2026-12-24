#!/bin/bash
# cc.sh OUT SRC PLANES [-DTWO]      one binary for every number of planes; -DTWO: two half-turns instead of one
out=$1; src=$2; n=$3; shift 3
clang++ -O3 -march=native -std=c++17 -Xclang -fexperimental-max-bitint-width=512 -DPLANES=$n "$@" -o "$out" "$src"
