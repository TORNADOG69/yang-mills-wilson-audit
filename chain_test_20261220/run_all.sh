#!/bin/bash
# runs all scans; outputs out_<model>_<op>_<q>.txt
cd /tmp/ip_track
export OMP_NUM_THREADS=1
PS=4,6,8,12,16,24,32,48,64
run() { python3 scan.py $1 $2 $3 $4 $PS > out_$1_$2_$3.txt 2>&1; }
for m in A A3 B C D; do
  ( run $m zz pi2 8,12 ; run $m zz 2pi3 6,9,12 ; run $m zz min 6,7,8,9,10,11,12,13,14 ;
    run $m x pi2 8,12 ; run $m x 2pi3 6,9,12 ; run $m x min 6,7,8,9,10,11,12,13,14 ) &
  if [ $m = A3 ] || [ $m = C ]; then wait; fi
done
wait
echo ALLDONE > done.flag
