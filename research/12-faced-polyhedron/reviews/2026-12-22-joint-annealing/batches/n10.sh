#!/bin/zsh
# repair test: 16 faces, start from D2 and S4 states rewritten for one half-turn (rep16/prep.py), nine processes; control: 12 faces, D2 near-misses, 80 s, 1 hit (P1 on planes without D2)
cd /private/tmp/claude-502/s/027115188783/scratchpad/wedge/rep16
export RB=1 SG=-1 PD=.5 PR=0 MD=1 EM=4.5 ES=1.7 S2=300000 T2A=.25 T2B=.45 TRY=1000000 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
for i in 0 1 2 3 4 5 6 7 8; do SOL=start16_$i.txt nice -n 5 ../an15 C2 g,g,g,g,g,g,g,g 2700 $((1310+i)) .5 .4 1000000 .93 1 1.6 1.6 1 > r16_$i.log 2>&1 & done
wait
