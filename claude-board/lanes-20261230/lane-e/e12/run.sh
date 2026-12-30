for b in 1.0 1.5 2.0 2.3 2.5 3.0 3.5 4 5 6; do for c in -.5 -.9; do echo "./cb 0 8 $b $c 300 1500 11 >> A.txt"; done; done
for m in 1 2; do for c in -.5 -.9; do for b in 0 .25 .5 .75 1 1.25 1.5 1.75 2 2.25 2.5 2.75 3 3.5 4 4.5 5 6 7 8 9 10; do echo "./cb $m 4 $b $c 1000 6000 5 >> B.txt"; done; done; done
for b in 0 .25 .5 .75 1 1.25 1.5 1.75 2 2.25 2.5 2.75 3 3.5 4 4.5 5 6 7 8 9 10; do echo "./cb 0 4 $b -.5 1000 12000 7 >> C.txt"; done
for b in 3 4 5 6 7 8 9 10; do for x in 0 .25 .5 .75 .9 1; do t=$(python3 -c "print($b*$x)"); echo "./cb 3 4 $b $t 500 4000 3 >> D.txt"; echo "./cb 4 4 $b $t 500 4000 3 >> D4.txt"; done; done
