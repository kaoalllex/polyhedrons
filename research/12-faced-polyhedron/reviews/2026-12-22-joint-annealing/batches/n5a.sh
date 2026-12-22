#!/bin/zsh
# reruns of classes first searched with the engine that had the acceptance bug; paired-move engine, two lanes
mkdir -p run5; cd run5
export RB=1 SG=-1 MD=1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 DL=0
r(){ nice -n 5 ../an12 $1 $2 $3 $4 .5 .4 $5 .93 1 1.6 1.6 1 > n5a_$1_$2_$4.log 2>&1 }
if [[ $1 == 1 ]]; then r T g,t 300 901 300000; r S4 g,g,g 300 902 300000; r C3 g,g,g 300 903 300000; r C3 g,g,g,g 600 904 1000000
else r D3 g,g 300 911 300000; r C3 g,g,g,i 300 912 300000; r C3 g,g,g,g,i 900 913 1000000; fi
