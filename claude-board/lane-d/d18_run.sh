#!/bin/bash
cd /home/claude/laned/d14
for R in 2 3 4 6 8; do for b in 2.2 2.5; do
  for lam in 0 0.2 0.4 0.6 0.7 0.8 0.9 1.0; do ./glabs $R $R t_b${b}_l${lam}.txt 300 2000 1 $RANDOM 0 0.5 6 | grep X > r_R${R}_b${b}_l${lam}.txt & done; wait
done; done
