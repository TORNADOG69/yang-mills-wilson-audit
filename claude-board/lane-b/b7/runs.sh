#!/bin/bash
# batch 1 (4 parallel)
python3 -I b7_influence.py su2 2.4 8 4 40 30 3000 11 > o_su2_2.4_n4.txt 2>&1 &
python3 -I b7_influence.py su2 1.0 8 4 40 30 3000 12 > o_su2_1.0_n4.txt 2>&1 &
python3 -I b7_influence.py u1 0.9 8 4 40 30 3000 13 > o_u1_0.9_n4.txt 2>&1 &
python3 -I b7_influence.py u1 1.1 8 4 40 30 3000 14 > o_u1_1.1_n4.txt 2>&1 &
wait
python3 -I b7_influence.py su2 2.4 10 6 30 30 3000 21 > o_su2_2.4_n6.txt 2>&1 &
python3 -I b7_influence.py su2 1.7 8 4 40 30 3000 22 > o_su2_1.7_n4.txt 2>&1 &
python3 -I b7_influence.py u1 0.9 10 6 30 30 3000 23 > o_u1_0.9_n6.txt 2>&1 &
python3 -I b7_influence.py u1 1.1 10 6 30 30 3000 24 > o_u1_1.1_n6.txt 2>&1 &
wait
echo ALLDONE > done.flag
