#!/bin/bash
# The pre-registered run of PLAN.md: certify.sh C3|C2 OUTDIR [WORKDIR]
# Builds the formula with all lazy clauses, solves it again with an LRAT proof, checks the proof, tests the checker on a damaged proof, records hashes, deletes the big files.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd); G=$1; OUT=$2; W=${3:-$(mktemp -d)}; CADICAL=${CADICAL:-$HOME/.cache/sat-build/cadical}; CHECK=${CHECK:-$HOME/.cache/sat-build/drat-trim/lrat-check}
mkdir -p "$OUT" "$W"; L="$OUT/$G.log"
say() { echo "$(date -u +%FT%TZ) $*" | tee -a "$L"; }
say "case $G, nine faces; commit $(git -C "$HERE" rev-parse HEAD); $(uname -sm); CaDiCaL $("$CADICAL/build/cadical" --version); onesat.cpp $(shasum -a 256 "$HERE/onesat.cpp" | cut -c1-64)"
"$HERE/onesat" "$G" 9 2400 "$W/$G" > "$OUT/$G.solutions" 2>> "$L"
say "cnf sha256 $(shasum -a 256 "$W/$G.cnf" | cut -c1-64) $(head -1 "$W/$G.cnf")"
rc=0; "$CADICAL/build/cadical" --lrat --no-binary -t 2400 "$W/$G.cnf" "$W/$G.lrat" > "$W/$G.solver" 2>&1 || rc=$?
say "solver exit $rc (20 = unsatisfiable); $(grep -E '^c conflicts:' "$W/$G.solver" | tr -s ' '); $(grep -E '^c total process time' "$W/$G.solver" | tr -s ' ')"
[ $rc = 20 ] || exit 1
say "proof sha256 $(shasum -a 256 "$W/$G.lrat" | cut -c1-64) bytes $(stat -f %z "$W/$G.lrat")"
"$CHECK" "$W/$G.cnf" "$W/$G.lrat" > "$OUT/$G.checker.log" 2>&1 || true
say "checker: $(grep -E '^s |VERIFIED|FAILED|error' "$OUT/$G.checker.log" | head -3 | tr '\n' ' ')"
# control: the first 2000 steps with one hint removed must not be accepted
head -2000 "$W/$G.lrat" > "$W/$G.bad"; tail -1 "$W/$G.lrat" | awk '{for (i = 1; i <= NF; i++) if (i != NF - 1) printf "%s ", $i; print ""}' >> "$W/$G.bad"
"$CHECK" "$W/$G.cnf" "$W/$G.bad" > "$W/$G.badlog" 2>&1 || true
say "checker on a damaged proof: $(grep -E '^s |VERIFIED|FAILED|error' "$W/$G.badlog" | head -2 | tr '\n' ' ')"
if [ -n "${PY:-}" ]; then "$PY" "$HERE/evaluate.py" "$G" "$W/$G" "${TRIALS:-80}" 7 | tee -a "$L"; fi
rm -f "$W/$G.lrat" "$W/$G.bad" "$W/$G.cnf" "$W/$G.names"; say "done"
