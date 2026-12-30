#!/bin/bash
# D48 resumable driver: chunks (beta, bc, seed) -> raw/r_<beta>_<bc>_<seed>.txt, marker .done; rerun skips finished chunks.
cd "$(dirname "$0")"; gcc -O3 -march=native -o <scratch> box.c -lm
jobs=()
for s in 1 2 3 4; do for b in 1.0 1.5 2.0 2.4; do for bc in cold coldG hot vortex naflux1.5708 flux3.14159; do
  f=raw/r_${b}_${bc}_${s}.txt; [ -e $f.done ] && continue; jobs+=("$b $bc $s"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 sh -c 'f=raw/r_$0_$1_$2.txt; <scratch> 4 8 $0 $1 500 20000 $2 0 -1 0 20 > $f.tmp 2>/dev/null && mv $f.tmp $f && touch $f.done'
