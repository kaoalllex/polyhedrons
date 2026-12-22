#!/bin/zsh
# fourth batch, engine with paired cell moves: 9 and 10 faces (C2), 9 faces without symmetry, 16 faces near the two-pencil limit; 8 processes, 2900 s each
mkdir -p run4; cd run4
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.48 PR=.5 TRY=60 PD=.5
r(){ DL=$1 nice -n 5 ../an12 $2 $3 2900 $4 .5 .4 1000000 .93 1 1.6 1.6 1 > n4_$2_$3_$4.log 2>&1 }
r 0 C2 g,g,g,g,i 801 &
r 0 C2 g,g,g,g,g 802 &
r 0 C1 g,g,g,g,g,g,g,g,g 803 &
r .01 D2 g,g,g,g 811 &
r .003 D2 g,g,g,g 812 &
r .003 D2 g,g,g,g 813 &
r .001 D2 g,g,g,g 814 &
r .0003 D2 g,g,g,g 815 &
wait; for f in n4_*.log; do echo "$f"; sed 's/| mv.*) |/|/' $f | cut -c1-700; done; date
