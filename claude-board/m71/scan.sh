for bF in 0.0 0.5 1.0 1.5; do for bA in 1.0 1.5 2.0 2.5 3.0 3.5; do
 c=$(./fa 6 $bF $bA 150 100 3 0 | awk '{s+=$2;a+=$3;n++} END{printf "%.4f %.4f",s/n,a/n}')
 h=$(./fa 6 $bF $bA 150 100 4 1 | awk '{s+=$2;a+=$3;n++} END{printf "%.4f %.4f",s/n,a/n}')
 echo "$bF $bA cold $c hot $h"; done; done
