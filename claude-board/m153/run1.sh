#!/bin/bash
# M153 batch 1: L=3 (interior 2^4), L=5 (4^4), L=7 (6^4) at beta=1, all boundary families. Binary at /tmp/m153/box4d (built from box4d.c).
B=/tmp/m153/box4d; O=/mnt/project-files/yang-mills/board-20261223/m153/out
jobs=()
for bc in cold ff twist "abel 3.14159265" "abel 1.5707963" "abel2 1.5707963"; do jobs+=("3 400000 20 11 $bc" "5 200000 20 11 $bc"); done
for sd in 21 22 23; do for bc in haar z2rand thermal; do jobs+=("3 400000 20 $sd $bc" "5 200000 20 $sd $bc"); done; done
for bc in cold ff twist haar thermal; do jobs+=("7 80000 20 31 $bc"); done
printf '%s\n' "${jobs[@]}" | xargs -P4 -I{} bash -c 'set -- {}; L=$1; n=$2; nb=$3; sd=$4; bc=$5; F=${6:-3.14159265}; tag=${bc}${6:+_F$(printf %.3f $F)}; timeout 290 '$B' $L 1.0 500 $n $nb $sd $bc $F > '$O'/L${L}_${tag}_s${sd}.txt 2> '$O'/L${L}_${tag}_s${sd}.log'
