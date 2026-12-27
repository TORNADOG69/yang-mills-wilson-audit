#!/bin/bash
# D42 production B: boundary-attached straight lines (axis-sensitive, gauge-invariant under interior gauge), vortex vs cold vs Haar; resumable
R=lane-d/d42-raw; B=/tmp/bx3; [ -x $B ] || gcc -O3 -march=native -o $B lane-d/d42/bx.c -lm
jobs=()
for n in 3 4 5; do i=0; for bc in cold vortex hot vortex+1; do i=$((i+1)); nm=200000; [ $n = 5 ] && nm=150000
  f=$R/B_n${n}_${bc}.bin; [ -s $f.done ] && continue
  jobs+=("$B 4 $n 1.0 $bc 500 $nm $((7000+100*n+i)) 0 -1 0 2 > $f 2>/dev/null && touch $f.done")
done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c "{}"
