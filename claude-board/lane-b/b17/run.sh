#!/bin/bash
# fixed physical P: beta(L) = 3.0 + (11/(3 pi^2)) ln(L/4)  (1-loop SU(2) AF)
cd "$(dirname "$0")"
for L in 4 6 8 10; do
  b=$(python3 -c "import math;print(round(3.0+11/(3*math.pi**2)*math.log($L/4),4))")
  T=$((4*L))
  nohup python3 -I twisted_mc.py $L $T $b 500 6000 2 $L run_L${L}.npz > log_L${L}.txt 2>&1 &
done
wait
