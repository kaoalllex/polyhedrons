#!/bin/bash
# symp.sh NAME PLANES LIMIT BASES SECONDS CORES GROUPS [VAR=VALUE ..]      half-turn, a start is a plate near bundle 0 and its image; settings of E-261228-01
name=$1 n=$2 g=$3 b=$4 sec=$5 c=$6 G=$7; shift 7; mkdir -p $name/pool
export TYPE=1 NEARP=.95 WXY=0 WYY=0 OLDLOW=.2 LOWLV=6 ALL=1 MAXCH=160 MAXMID=48 MAXLOW=32 LIM2=20000 DEEPV=2 Q=.005 WIDE=.05 FRESH=.5 LOWER=.45 SPAN=9 VMAX=2 OLD=.1 LAYERS=2 AXIS=1 SILENT=0 GMAX=$g
for i in $(seq 1 $c); do s=$((i + ${SEED:-0})); env GROUPS="$G" BUNDLE=0 PLATE=1 "$@" nice -n 5 ./growq$n $s $sec 100 40 .4 6000 $name/hits-$s.txt $b $name/pool > $name/log-$s.txt 2>&1 & done; wait
echo "$name: $n faces, at most $g holes; solids $(cat $name/hits-*.txt 2>/dev/null | wc -l | tr -d ' '); states by missing orbits $(cat $name/pool/s-*.txt | awk '{print $1}' | sort -n | uniq -c | head -5 | awk '{print $2": "$1}' | tr '\n' ' '); $(cut -d';' -f1 $name/log-*.txt | sed 's/.*seed/seed/' | head -1)" | tee -a $name/summary.txt
