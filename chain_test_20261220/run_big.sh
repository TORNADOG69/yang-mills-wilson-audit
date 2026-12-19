#!/bin/bash
cd /tmp/ip_track; export OMP_NUM_THREADS=1
PS=8,12,16,24,32,48,64
( python3 scan_big.py B x 2pi3 15 $PS > big_B_x_2pi3_L15.txt 2>&1; python3 scan_big.py C zz 2pi3 15 $PS > big_C_zz_2pi3_L15.txt 2>&1 ) &
( python3 scan_big.py A x 2pi3 15 $PS > big_A_x_2pi3_L15.txt 2>&1; python3 scan_big.py B zz 2pi3 15 $PS > big_B_zz_2pi3_L15.txt 2>&1 ) &
( python3 scan_big.py A3 zz 2pi3 15 $PS > big_A3_zz_2pi3_L15.txt 2>&1; python3 scan_big.py D zz 2pi3 15 $PS > big_D_zz_2pi3_L15.txt 2>&1 ) &
wait; echo BIGDONE > big.flag
