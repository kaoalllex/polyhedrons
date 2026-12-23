#!/bin/bash
# Certificate for one case: certify.sh C3|C2 OUTDIR [WORKDIR] [N, default 9]
# Compiles the program, builds the formula with all lazy clauses in a clean environment and an empty work folder, solves it again with an LRAT proof, checks the proof with cake_lpr
# (formally verified; not with lrat-check of drat-trim, which accepts an empty clause without a conflict), tests the checker on two forged proofs and the formula on real solids (evaluate.py; PY = a Python
# with numpy), records hashes.  Only if every step is as expected the big files are deleted; otherwise it stops with an error and keeps them.
# Run 2 of 2026-12-23 used the version of commit 35297edf, which took the formulas from a separate clean build (same SHA-256 as in run 1).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); G=$1; OUT=$2; W=${3:-$(mktemp -d)}; N=${4:-9}; TOOLS=$HOME/.cache/sat-build; CADICAL=${CADICAL:-$TOOLS/cadical}; CAKE=${CAKE:-$TOOLS/cake_lpr/cake_lpr}; PY=${PY:-python3}
mkdir -p "$OUT" "$W"; L="$OUT/$G.log"; [ -z "$(ls -A "$W")" ] || { echo "the work folder is not empty"; exit 1; }
say() { echo "$(date -u +%FT%TZ) $*" | tee -a "$L"; }
stop() { say "STOPPED: $*; files kept in the work folder"; exit 1; }
hash() { shasum -a 256 "$1" | cut -c1-64; }
check() { [ -s "$1" ] || { echo "no proof file"; return; }; { "$CAKE" --CML_HEAP_SIZE=8192 "$W/$G.cnf" "$1" 2>&1 || true; } | tail -n 2 | tr '\n' ' '; }
say "case $G, $N faces; commit $(git -C "$HERE" rev-parse HEAD); $(uname -sm); CaDiCaL $("$CADICAL/build/cadical" --version); onesat.cpp $(hash "$HERE/onesat.cpp"); cake_lpr $(hash "$CAKE")"
CADICAL="$CADICAL" "$HERE/build.sh"; env -i "$HERE/onesat" "$G" "$N" 2400 "$W/$G" > "$W/$G.solutions" 2> "$W/$G.err"
cat "$W/$G.err" >> "$L"; tail -1 "$W/$G.err" | grep -q "complete, 0 solutions" || stop "the search is not complete without a solution"
say "cnf sha256 $(hash "$W/$G.cnf") $(head -1 "$W/$G.cnf")"
rc=0; "$CADICAL/build/cadical" --lrat --no-binary -t 2400 "$W/$G.cnf" "$W/$G.lrat" > "$W/$G.solver" 2>&1 || rc=$?
say "solver exit $rc (20 = unsatisfiable); $(grep -E '^c conflicts:' "$W/$G.solver" | tr -s ' '); $(grep -E '^c total process time' "$W/$G.solver" | tr -s ' ')"
[ $rc = 20 ] || stop "the solver did not prove the formula unsatisfiable"
say "proof sha256 $(hash "$W/$G.lrat") bytes $(stat -f %z "$W/$G.lrat")"
R=$(check "$W/$G.lrat"); say "cake_lpr: $R"; [ "$R" = "s VERIFIED UNSAT " ] || stop "the proof was not accepted"
# controls: the last step alone without hints; the last step with one hint less after at most 1999 lines of the proof
echo "$(tail -1 "$W/$G.lrat" | cut -d' ' -f1) 0 0" > "$W/$G.bad1"
head -2000 "$W/$G.lrat" | sed '$d' > "$W/$G.bad2"; tail -1 "$W/$G.lrat" | awk '{for (i = 1; i <= NF; i++) if (i != NF - 1) printf "%s ", $i; print ""}' >> "$W/$G.bad2"
for b in bad1 bad2; do R=$(check "$W/$G.$b"); say "cake_lpr on a forged proof: $R"; case "$R" in *"Checking failed"*) ;; *) stop "a forged proof was not rejected";; esac; done
if [ "$N" = 9 ]; then "$PY" "$HERE/evaluate.py" "$G" "$W/$G" "${TRIALS:-80}" 7 | tee -a "$L"; tail -1 "$L" | grep -q "RESULT OK" || stop "evaluate.py"; fi
rm -f "$W/$G.lrat" "$W/$G".bad? "$W/$G.cnf" "$W/$G.names"; say "done"
