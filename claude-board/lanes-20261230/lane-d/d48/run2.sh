#!/bin/bash
# D48 part 2 (resumable): beta 2.4, sides 10 and 12, cold vs hot vs naflux, 4 seeds -> raw2/r_<n>_<bc>_<seed>.txt
cd "$(dirname "$0")"; mkdir -p raw2; gcc -O3 -march=native -o <scratch> box.c -lm 2>/dev/null
jobs=()
for s in 1 2 3 4; do for n in 10 12; do for bc in cold hot naflux1.5708; do
  f=raw2/r_${n}_${bc}_${s}.txt; [ -e $f.done ] && continue; jobs+=("$n $bc $s"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 sh -c 'f=raw2/r_$0_$1_$2.txt; nm=$((12000*100/($0*$0*$0*$0/100))); <scratch> 4 $0 2.4 $1 300 6000 $2 0 -1 0 12 > $f.tmp 2>/dev/null && mv $f.tmp $f && touch $f.done'
