#!/bin/bash
# resumable B96 bracket run: adds NV V-samples per beta at 10^4, 4 betas in parallel; state in runs3/*.st
D=$(cd "$(dirname "$0")" && pwd); B=$D/brk; NV=${1:-20}
[ -x $B ] || { gcc -O2 -o $B $D/brk.c -lm 2>/dev/null; }
for b in 2.0 2.2 2.4 2.5; do s=$(printf '%s' $b | tr -d .); n=$(grep -c '^F' $D/runs3/b$b.out 2>/dev/null || echo 0)
  $B 10 $b $NV $((s*7919+n)) $D/runs3/b$b.st $D/runs3/b$b.out 10 & done; wait
