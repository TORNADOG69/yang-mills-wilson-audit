#!/bin/bash
# resumable B93 runs: beta x ext x mode x seed, block side 8 in a 16^4 torus (c0 = 4 even)
D=<project>; B=<scratch>
[ -x $B ] || { mkdir -p <scratch>; gcc -O2 -o $B $D/cond.c -lm; }
jobs=()
for seed in 31 32; do for beta in 2.4 2.0 1.5; do for mode in 1 0; do for ext in 0 4 1 2 5; do
  f=$D/runs/b${beta}_m${mode}_e${ext}_s${seed}.out; [ -s $f ] || jobs+=("$beta $ext $mode $seed $f"); done; done; done; done
run(){ set -- $1; $B 16 $1 8 $2 $3 300 200 2000 20 $4 > $5.tmp && mv $5.tmp $5; }
export -f run; export B
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c 'run "{}"'
