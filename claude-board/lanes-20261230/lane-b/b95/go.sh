#!/bin/bash
# resumable B95 production: each call adds NV V-samples per beta (4 betas in parallel), state saved in runs/*.st
D=<project>; B=<scratch>; NV=${1:-9}
[ -x $B ] || { mkdir -p <scratch>; gcc -O2 -o $B $D/rep.c -lm 2>/dev/null; }
for b in 2.0 2.2 2.4 2.5; do s=$(printf '%s' $b | tr -d .); n=$(grep -c '^F' $D/runs2/b$b.out 2>/dev/null || echo 0)
  $B 16 $b $NV $((s*1000+n)) $D/runs2/b$b.st $D/runs2/b$b.out 500 40 10 & done; wait
