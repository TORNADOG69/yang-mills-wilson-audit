#!/bin/bash
# D42 production C: finite boundary changes at n=4 (one link of the vortex sheet, index 81 = link (0,2,2,3) dir 2):
# rotate by 0 (reference), pi (center flip), pi/2 (non-central), and the same link in a cold boundary; deep plaquettes (sel 1) and lines (sel 2)
R=lane-d/d42-raw; B=/tmp/bx3; [ -x $B ] || gcc -O3 -march=native -o $B lane-d/d42/bx.c -lm
jobs=()
for sel in 1 2; do for spec in "vortex 0" "vortex 3.14159265" "vortex 1.5707963" "cold 0" "cold 3.14159265"; do set -- $spec
  f=$R/C_n4_${1}_rot$2_sel$sel.bin; [ -s $f.done ] && continue
  jobs+=("$B 4 4 1.0 $1 500 600000 $((9000+sel)) 0 81 $2 $sel > $f 2>/dev/null && touch $f.done")
done; done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c "{}"
