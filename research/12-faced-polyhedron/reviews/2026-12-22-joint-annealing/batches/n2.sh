#!/bin/zsh
# second night batch: random starts plus pool, corrected engine with type counts; 6 processes, 2900 s each
cd /private/tmp/claude-502/s/027115188783/scratchpad/wedge; mkdir -p run2; cd run2
export MD=1 RB=1 SG=-1 EM=3.3 S2=300000 T2A=.35 T2B=.5 PR=.5 TRY=60
r(){ nice -n 5 ../an10 $1 $2 2900 $3 .55 .4 $4 .93 1 1.6 1.6 1 > n2_$1_$2_$3.log 2>&1 }
r D2 g,g,g,g 601 1000000 &
r D2 g,g,g,g 602 2000000 &
r S4 g,g,g,g 603 1000000 &
r C2 g,g,g,g,g,i 604 1000000 &
r D3 g,g,h 605 1000000 &
r C2 g,g,g,g,g,g 606 1000000 &
wait
for f in n2_*.log; do sed 's/| mv.*) |/|/' $f | cut -c1-900; done
