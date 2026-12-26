#!/bin/bash
# cc.sh OUT SRC PLANES [-DTWO]      one binary for every number of planes; -DTWO: two half-turns instead of one
# SAN=1: a slow binary that stops at the first array overrun, overflow or use of freed memory (overnight/preflight.sh)
out=$1; src=$2; n=$3; shift 3
if [ -n "${SAN:-}" ]; then set -- "$@" -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all; fi
clang++ -O3 -march=native -std=c++17 -Xclang -fexperimental-max-bitint-width=512 "-DPLANES=$n" "$@" -o "$out" "$src"
