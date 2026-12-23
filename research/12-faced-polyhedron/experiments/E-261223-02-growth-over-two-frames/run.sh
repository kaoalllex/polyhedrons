#!/bin/zsh
# One batch: run.sh NAME CORES CAP < LIST ; a line of LIST: CASE GROUP N FILE BASE TYPES [free].  Results: NAME.log (one line per case), NAME/CASE.sol for solutions.
# Work files go to ${WORK:-overnight/work/E-261223-02}; the solver is E-261223-01/explore/anygroup.cpp.
set -eu
here=${0:A:h}; root=${here:h:h}; export here root cap=$3; export work=${WORK:-$root/overnight/work/E-261223-02}/$1; mkdir -p $work
solver=$work:h/anygroup; if [[ ! -x $solver ]]; then C=$HOME/.cache/sat-build/cadical; clang++ -O3 -march=native -std=c++17 -I$C/src -o $solver $here:h/E-261223-01-nine-faces-one-formula/explore/anygroup.cpp $C/build/libcadical.a; fi; export solver
one() { set -- ${=1}; cd $work; python3 $here/grow.py make $root/$4 $5 $6 $1 ${7:-} > $1.make 2>&1 || { echo "$1 MAKE FAILED"; return; }
  NOGAUGE=1 OUTWARD=1 FIX=$1.fix CELLS=$1.cells CFG=${CFG:-sat} MAX=${MAX:-1} QUIET=${QUIET:-} $solver $2 $3 $cap > $1.sol 2> $1.err || true
  rm -f $1.fix $1.cells; echo "$1 $6 ${7:-} | $(tail -n 1 $1.err)"; }
if [[ ${2:-} == one ]]; then one "$4"; else grep . | tr '\n' '\0' | xargs -0 -P $2 -S 4000 -I{} zsh $0 $1 one $3 "{}" | tee -a $work.log; fi
