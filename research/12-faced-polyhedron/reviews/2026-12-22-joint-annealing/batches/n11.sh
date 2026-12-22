#!/bin/zsh
# eleventh batch: 16 faces (D2) near the two-pencil limit with corrected rotation moves; 7 processes, 2700 s
cd /private/tmp/claude-502/s/027115188783/scratchpad/wedge/tp7
export BASES=pppp RB=1 SG=-1 PD=.5 PR=.5 MD=1 EM=3.3 S2=300000 TRY=60 TD=1e-9 TV=1e-11 ZM=.1 ZF=0 T2A=.35 T2B=.48
i=1401; for d in .3 .3 .3 .1 .1 .1 .03; do T=(.5 .4); [ $((i%3)) = 0 ] && T=(.6 .45); DL=$d nice -n 5 ../an16 D2 g,g,g,g 2700 $i $T 1000000 .93 1 1.6 1.6 1 > d16_${d}_$i.log 2>&1 & i=$((i+1)); done
wait; for f in d16_*.log; do echo "$f"; sed 's/| mv.*) |/|/' $f | cut -c1-700; done; date
