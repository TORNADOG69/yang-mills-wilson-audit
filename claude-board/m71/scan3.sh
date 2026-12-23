bF=$1
for bA in $2; do
 c=$(./fa 8 $bF $bA 400 1200 7 0 | awk '{a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f chi=%.2f",m,(q/n-m*m)*6*4096}')
 h=$(./fa 8 $bF $bA 400 1200 8 1 | awk '{a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f chi=%.2f",m,(q/n-m*m)*6*4096}')
 echo "$bF $bA cold $c | hot $h"; done
