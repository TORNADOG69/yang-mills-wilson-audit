#!/bin/bash
# D48 part 4 (resumable): F16's soft wall boundary, side 8, beta 1.5 2.0 2.4, 4 seeds -> raw/r_<beta>_softwall_<seed>.txt (same format as part 1)
cd "$(dirname "$0")"; gcc -O3 -march=native -o <scratch> box.c -lm 2>/dev/null
jobs=()
for s in 1 2 3 4; do for b in 1.5 2.0 2.4; do f=raw/r_${b}_softwall_${s}.txt; [ -e $f.done ] && continue; jobs+=("$b softwall $s"); done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 sh -c 'f=raw/r_$0_$1_$2.txt; <scratch> 4 8 $0 $1 500 20000 $2 0 -1 0 20 > $f.tmp 2>/dev/null && mv $f.tmp $f && touch $f.done'
