#!/bin/zsh
# sc2.sh GROUP ORBITS SECONDS SEED SCALE list of base strings: ten processes at a time
export RB=1 SG=-1 PR=1 MD=0 PD=.5 TD=1e-12 TV=1e-12 ZM=${ZM:-.3}
g=$1; o=$2; T=$3; s=$4; export DL=$5; shift 5; k=0
for b in $@; do (BASES=$b ../an14 $g $o $T $s .5 .4 ${SW:-300000} .93 1 1.6 1.6 1 | head -1 | sed 's/| mv.*//; s/ s[0-9]* T.*pf 0.93: / /; s/acc fl.*best/best/' | sed "s/^/$b $DL /" | cut -c1-200) & k=$((k+1)); [[ $((k%${NP:-6})) == 0 ]] && wait; done; wait
