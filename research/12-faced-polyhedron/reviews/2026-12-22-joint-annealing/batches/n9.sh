#!/bin/zsh
# ninth batch: ten faces, half-turn symmetry, nine processes; plain, one swapped pair with an odd number >= 3, one with an even number >= 2 of common edges
mkdir -p run9; cd run9
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
r(){ NEED=$1 nice -n 5 ../an15 C2 g,g,g,g,g 2700 $2 .5 .4 1000000 .93 1 1.6 1.6 1 > n9_$2.log 2>&1 }
for s in 1201 1202 1203 1204; do r "" $s & done
for s in 1205 1206 1207; do r 0-1:3 $s & done
for s in 1208 1209; do r 0-1:2 $s & done
wait
