#!/bin/zsh
# steered search on sixteen faces, D2: required even multiplicities on the three axes (centre inside: one per axis; centre outside: two per axis)
mkdir -p run8; cd run8
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
r(){ NEED=$1 nice -n 5 ../an15 D2 g,g,g,g $2 $3 .5 .4 1000000 .93 1 1.6 1.6 1 > s16_$4_$3.log 2>&1 }
r 0-1:2,4-7:2,8-10:2 720 921 c &
r 0-1:2,0-3:2,4-6:2 720 922 b &
r 0-1:4,0-3:2,4-6:2 720 923 b4 &
r 0-1:2,0-2:2,0-3:2 720 924 a &
r 0-1:4,0-3:2,4-6:2,8-9:2,8-10:2,8-11:2 720 925 d &
wait
