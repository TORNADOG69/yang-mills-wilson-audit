for bF in 1.1 1.2 1.3 1.4; do for bA in 1.0 1.1 1.2 1.3 1.4 1.5 1.6 1.7; do
 c=$(./fa 6 $bF $bA 300 300 5 0 | awk '{s+=$2;a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f %.4f chiA=%.1f",s/n,m,(q/n-m*m)*6*1296}')
 h=$(./fa 6 $bF $bA 300 300 6 1 | awk '{s+=$2;a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f %.4f chiA=%.1f",s/n,m,(q/n-m*m)*6*1296}')
 echo "$bF $bA cold $c | hot $h"; done; done
