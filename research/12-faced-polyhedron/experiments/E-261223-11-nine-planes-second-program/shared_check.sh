#!/usr/bin/env bash
# All runs of shared_check, about 9 minutes on 8 cores: the list, four spoiled lists (each has to fail), bad input (each has to be refused).  Writes results/shared_check.log.
set -uo pipefail
cd "$(dirname "$0")"
FIRST=../E-261223-10-all-arrangements-of-nine-planes; LIST=../../overnight/work/E-261223-10/planes9.bin; OUT=results/shared_check.log
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
clang++ -O3 -march=native -std=c++17 -I $FIRST -o "$T/shared_check" shared_check.cpp shared_cells.cpp || exit 1
: > "$T/empty"; head -c 1600007 $LIST > "$T/cut"; { head -c 12447 $LIST; printf '\100'; tail -c +12449 $LIST | head -c 1587552; } > "$T/bit"
{ echo '$ shasum -a 256 planes9.bin'; shasum -a 256 < $LIST
  echo '$ shared_check planes9.bin 8'; "$T/shared_check" $LIST 8 2>&1; echo "exit $?"
  for s in drop copy sign cells; do echo "\$ SPOIL=$s shared_check planes9.bin 8      (has to fail)"; SPOIL=$s "$T/shared_check" $LIST 8 2>&1 | tail -n 3; done
  for f in empty cut bit; do echo "\$ shared_check $f 8      (empty file, file cut inside an entry, superfluous bit: has to be refused)"; "$T/shared_check" "$T/$f" 8 2>&1 >/dev/null | tail -n 1; done
  echo '$ shared_check planes9.bin 0      (has to be refused)'; "$T/shared_check" $LIST 0 2>&1; } > $OUT
grep -E '^\$|ALL RIGHT|FAILED|entry|empty|THREADS' $OUT | cut -c1-150
