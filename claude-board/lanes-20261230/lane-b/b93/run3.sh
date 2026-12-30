#!/bin/bash
# resumable B93 coarse-data variants (cond3): beta 2.4, modes 2 (rough V) and 3 (vortex-consistent V), ext 0 1 2 4 5, seeds 31 32
D=<project>; B=<scratch>
[ -x $B ] || { mkdir -p <scratch>; gcc -O2 -o $B $D/cond3.c -lm; }
jobs=()
for seed in 31 32; do for mode in 3 2; do for ext in 0 4 1 2 5; do
  f=$D/runs3/b2.4_m${mode}_e${ext}_s${seed}.out; [ -s $f ] || jobs+=("2.4 $ext $mode $seed $f"); done; done; done
run(){ set -- $1; $B 16 $1 8 $2 $3 300 200 2000 20 $4 > $5.tmp && mv $5.tmp $5; }
export -f run; export B
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c 'run "{}"'
