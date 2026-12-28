#!/bin/bash
# build.sh DIR CADICAL      formula (formula.cpp), price11, price15, price16 (price.cpp), silent12 (grow.cpp with silent.patch) in DIR; CADICAL: a built copy of the solver
set -e; here=$(cd "$(dirname "$0")" && pwd); D=$here/../2026-12-27-day; B=$here/../2026-12-24-balanced-planes; H=$here/../../experiments/E-261226-05-walks-in-the-hub; mkdir -p "$1/a" "$1/b"
c++ -O3 -march=native -std=c++17 -w -I"$2/src" -o "$1/formula" "$here/formula.cpp" "$2/build/libcadical.a"
cp "$D"/{grow,fast,maps,code}.hpp "$1/a"; cp "$D"/{grow,fast,maps,code}.hpp "$D/grow.cpp" "$1/b"
sed -i.old -e 's/int budget = 0; void setbudget/Lin must = 0; int budget = 0; void setbudget/' -e 's/if (!o \&\& !(s.gone >> u->line \& 1)) { s.gone |= lorb/if (!o \&\& !(s.gone >> u->line \& 1)) { if (must >> u->line \& 1) { dead = true; return; } s.gone |= lorb/' "$1/a/fast.hpp"; test "$(grep -c 'must' "$1/a/fast.hpp")" = 2
(cd "$1/b" && patch -s -p1 < "$here/silent.patch")
for n in 11 15 16; do bash "$B/cc.sh" "$1/price$n" "$here/price.cpp" $n -I "$1/a" -I "$B" -I "$H" & done; bash "$B/cc.sh" "$1/silent12" "$1/b/grow.cpp" 12 -I "$1/b" -I "$B" -I "$H" & wait
