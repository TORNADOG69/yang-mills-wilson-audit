#!/bin/bash
# D42 production A: 4D SU(2) beta=1, boxes n=2,3 (all faces), n=4 (central line); resumable (skips finished files)
R=lane-d/d42-raw; B=/tmp/bx; [ -x $B ] || gcc -O3 -march=native -o $B lane-d/d42/bx.c -lm
BCS="cold hot vmf1 center hash flux0.7854 flux1.5708 flux3.14159265 naflux1.5708 axis"
jobs=()
for n in 2 3 4; do i=0; for bc in $BCS; do i=$((i+1)); sel=0; nm=400000; [ $n = 4 ] && { sel=1; nm=200000; }
  f=$R/A_n${n}_${bc}.bin; [ -s $f.done ] && continue
  jobs+=("$B 4 $n 1.0 $bc 500 $nm $((1000*n+i)) 0 -1 0 $sel > $f 2>/dev/null && touch $f.done")
done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c "{}"
