#!/usr/bin/env bash
# One near-miss, one formula.  usage: near.sh SOLVER FILE N K SECONDS LINE OUT      SOLVER = anygroup of E-261223-01 (compiled as its explore/README.md says), FILE = near-misses of the annealing engine
# Solutions stand in OUT.sol; real_sym.py FILE LINE OUT OUT.sol PREFIX turns them into planes; every solid still needs both exact checks (pilot.exact of E-261222-02).
HERE="$(cd "$(dirname "$0")" && pwd)"
python3 "$HERE/near_sat.py" "$2" "$6" "$4" "$7" > /dev/null || exit 1
NOGAUGE=1 GROUP="$7.grp" FIX="$7.fix" "$1" G "$3" "$5" > "$7.sol" 2> "$7.err"
echo "line $6 K $4 | $(tail -n 1 "$7.err")"
