#!/bin/zsh
# steering calibration on twelve faces, D2: hits per minute for several required multiplicity patterns
mkdir -p zt15; cd zt15
export RB=1 SG=-1 PR=1 MD=0 PD=.5 TD=1e-9 TV=1e-11 ZM=.15
f(){ echo "$1: $(NEED=$1 ../an15 D2 g,g,g $2 21 .5 .4 300000 .93 1 1.6 1.6 1 | head -1 | sed 's/| mv.*//; s/.*pf 0.93: //; s/acc fl.*best/best/')"; }
for p in "" 0-1:4 0-1:2 0-1:4,0-3:2 0-1:4,0-3:2,4-6:2 0-3:2,4-6:2 0-1:3; do f "$p" 60; done
