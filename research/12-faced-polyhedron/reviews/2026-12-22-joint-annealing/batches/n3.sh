#!/bin/zsh
# third batch: 3 processes on 11 faces (C2), 5 on 16 faces near the two-pencil limit (D2); 2700 s each
cd /private/tmp/claude-502/s/027115188783/scratchpad/wedge/run3
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.5 PR=.5 TRY=60
for s in 701 702 703; do nice -n 5 ../an10 C2 g,g,g,g,g,i 2700 $s .55 .4 1000000 .93 1 1.6 1.6 1 > n3_11_$s.log 2>&1 & done
i=711; for d in .03 .01 .003 .001 .0003; do DL=$d nice -n 5 ../an9p D2 g,g,g,g 2700 $i .55 .4 1000000 .93 1 1.6 1.6 1 > n3_16_${d}_$i.log 2>&1 & i=$((i+1)); done
wait; for f in n3_*.log; do echo "$f"; sed 's/| mv.*) |/|/' $f | cut -c1-700; done; date
