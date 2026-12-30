#!/bin/bash
# D48 part 3 (resumable): side 12 at beta 2.0 and 2.2, cold vs hot, 4 seeds -> raw3/r_<beta>_<bc>_<seed>.txt
cd "$(dirname "$0")"; mkdir -p raw3; gcc -O3 -march=native -o <scratch> box.c -lm 2>/dev/null
jobs=()
for s in 1 2 3 4; do for b in 2.0 2.2; do for bc in cold hot; do
  f=raw3/r_${b}_${bc}_${s}.txt; [ -e $f.done ] && continue; jobs+=("$b $bc $s"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 sh -c 'f=raw3/r_$0_$1_$2.txt; <scratch> 4 12 $0 $1 300 6000 $2 0 -1 0 12 > $f.tmp 2>/dev/null && mv $f.tmp $f && touch $f.done'
