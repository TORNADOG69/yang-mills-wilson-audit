#!/bin/bash
cd /home/claude/laned/d14
for b in 1.9 2.2 2.5; do
  for lam in 0 0.2 0.4 0.6 0.8 1.0; do ./glabs 6 6 t_b${b}_l${lam}.txt 300 1500 1 $RANDOM 0 0.5 6 | grep X > x_b${b}_l${lam}.txt & done; wait
done
