#!/bin/zsh
# sc3.sh BASES GROUPORBITS SECONDS SEED list of scale triples: ten processes at a time
export RB=1 SG=-1 PR=1 MD=0 PD=.5 TD=1e-12 TV=1e-12 ZM=${ZM:-.2} DL=1
b=$1; o=$2; T=$3; s=$4; shift 4; k=0
for d in $@; do (BASES=$b DLO=$d ../an14 D2 $o $T $s .5 .4 ${SW:-300000} .93 1 1.6 1.6 1 | head -1 | sed 's/| mv.*//; s/D2.*pf 0.93: //; s/acc fl.*best/best/' | sed "s/^/$b $d /" | cut -c1-200) & k=$((k+1)); [[ $((k%10)) == 0 ]] && wait; done; wait
