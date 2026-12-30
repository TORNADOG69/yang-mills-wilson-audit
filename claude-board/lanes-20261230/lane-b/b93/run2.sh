#!/bin/bash
# resumable B93 sheet runs (cond2): ext 0 and 4, both modes, beta 2.4 2.0 1.5, seeds 31 32 (same thermal start and V as run.sh)
D=<project>; B=<scratch>
[ -x $B ] || { mkdir -p <scratch>; gcc -O2 -o $B $D/cond2.c -lm; }
jobs=()
for seed in 31 32; do for beta in 2.4 2.0 1.5; do for mode in 1 0; do for ext in 0 4; do
  f=$D/runs2/b${beta}_m${mode}_e${ext}_s${seed}.out; [ -s $f ] || jobs+=("$beta $ext $mode $seed $f"); done; done; done; done
run(){ set -- $1; $B 16 $1 8 $2 $3 300 200 2000 20 $4 > $5.tmp && mv $5.tmp $5; }
export -f run; export B
printf '%s\n' "${jobs[@]}" | xargs -P 4 -I{} bash -c 'run "{}"'
