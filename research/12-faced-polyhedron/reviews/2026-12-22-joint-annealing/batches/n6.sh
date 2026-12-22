#!/bin/zsh
# sixteen faces in the corner of the two-pencil limit: one orbit close to (1,1,0,0), three orbits in the pencils
mkdir -p run6; cd run6
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5
r(){ BASES=$1 DL=$2 nice -n 5 ../an12 D2 g,g,g,g $5 $3 .5 .4 $4 .93 1 1.6 1.6 1 > n6_$1_$2_$3.log 2>&1 }
r Mppp .003 1001 1000000 $1 & r Mppp .001 1002 1000000 $1 & r Mppp .0003 1003 1000000 $1 & r Mppp .0003 1004 2000000 $1 &
r MMpp .001 1005 1000000 $1 & r MMpp .0003 1006 1000000 $1 &
wait
