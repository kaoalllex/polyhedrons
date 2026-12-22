#!/bin/zsh
# seventh batch: repeat the 11-face hit with the faster engine; reruns of classes touched by the old bug; 16 faces in general position and in mixed corners
mkdir -p run7; cd run7
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
r(){ BASES=$1 DL=$2 nice -n 5 ../an14r $3 $4 $5 $6 .5 .4 $7 .93 1 1.6 1.6 1 > n7_$3_$4_$1_$6.log 2>&1 }
for s in 1101 1102 1103 1104 1105; do r gggggi 0 C2 g,g,g,g,g,i 2800 $s 1000000 & done
(r ggg 0 S4 g,g,g 600 1111 300000; r gggg 0 S4 g,g,g,g 2100 1112 1000000) &
(r gggg 0 C3 g,g,g,g 1400 1121 1000000; r ggggi 0 C3 g,g,g,g,i 1400 1122 1000000) &
r gggg 0 D2 g,g,g,g 2800 1131 1000000 &
(for b in MMWW MMWp MWpp MMpp Mppp WWpp MWWp; do r $b .05 D2 g,g,g,g 400 1141 1000000; done) &
wait
