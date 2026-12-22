#!/bin/zsh
# reruns with the corrected engine: C3 with 9 and 10 faces, D3 with 9 faces
mkdir -p run8; cd run8
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5 ZM=.15 ZF=0 TD=1e-9 TV=1e-11
r(){ nice -n 5 ../an15 $1 $2 $3 $4 .5 .4 300000 .93 1 1.6 1.6 1 > r_$1_$2_$4.log 2>&1 }
r D3 g,h 100 931; r C3 g,g,g 450 932; r C3 g,g,g,i 450 933
