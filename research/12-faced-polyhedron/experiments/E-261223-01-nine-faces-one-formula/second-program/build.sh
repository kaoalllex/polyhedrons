set -e
c=${CADICAL:-$HOME/.cache/sat-build/cadical}
TMPDIR=$PWD clang++ -std=c++17 -O3 -I"$c/src" solve.cpp "$c/build/libcadical.a" -o solve
