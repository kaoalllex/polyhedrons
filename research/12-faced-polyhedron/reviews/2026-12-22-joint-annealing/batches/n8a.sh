#!/bin/zsh
# steered search on ten faces, half-turn symmetry: one swapped pair must have an even number of common edges
mkdir -p run8; cd run8
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
r(){ NEED=$1 nice -n 5 ../an15 C2 $2 $3 $4 .5 .4 1000000 .93 1 1.6 1.6 1 > s_$2_$1_$4.log 2>&1 }
o=g,g,g,g,g
(r 0-1:2 $o 480 901; r 0-1:4 $o 480 902) &
(r 0-1:2,2-3:3 $o 480 903; r 0-1:4,2-3:3 $o 480 904) &
(r 0-1:2,2-3:2,4-5:2 $o 480 905; r 0-1:3 $o 480 906) &
wait
