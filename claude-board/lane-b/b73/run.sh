#!/bin/bash
# resumable: bash run.sh LL "beta list" "ntw list" "replica list" [nmeas]; 4 parallel; output runs/L<LL>_b<beta>_t<ntw>_r<rep>.txt
# binary /tmp/b73/tw<LL> (gcc -O2 -DLL=<LL> -o /tmp/b73/tw<LL> b73/twistL.c -lm)
R=lane-b/b73/runs; X=/tmp/b73/tw$1; NM=${5:-50000}
[ -x $X ] || { mkdir -p /tmp/b73; gcc -O2 -DLL=$1 -o $X lane-b/b73/twistL.c -lm; }
jobs=()
for b in $2; do for t in $3; do for r in $4; do f=$R/L$1_b${b}_t${t}_r${r}.txt; [ -s $f ] || jobs+=("$b $t $r"); done; done; done
i=0; for j in "${jobs[@]}"; do set -- $1 $j; ( $X $2 $3 $NM $4 > $R/tmp_$1_$2_$3_$4 && mv $R/tmp_$1_$2_$3_$4 $R/L$1_b$2_t$3_r$4.txt ) & i=$((i+1)); if (( i % 4 == 0 )); then wait; fi; done; wait
