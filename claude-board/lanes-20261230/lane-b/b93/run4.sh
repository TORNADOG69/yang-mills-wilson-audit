#!/bin/bash
# resumable B93 soft-wall test (cond4): beta 2.4 2.0 1.5, modes 0 1, ext 1 (cold) and 6 (F16 soft wall), seeds 31 32
D=<project>; B=<scratch>
[ -x $B ] || { mkdir -p <scratch>; gcc -O2 -o $B $D/cond4.c -lm; }
jobs=()
for b in 2.4 2.0 1.5; do for seed in 31 32; do for mode in 1 0; do for ext in 6 1; do
  f=$D/runs4/b${b}_m${mode}_e${ext}_s${seed}.out; [ -s $f ] || jobs+=("$b $ext $mode $seed $f"); done; done; done; done
run(){ set -- $1; $B 16 $1 8 $2 $3 300 200 2000 20 $4 > $5.tmp && mv $5.tmp $5; }
export -f run; export B
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c 'run "{}"'
