bF=$1; L=$2; shift 2
for bA in "$@"; do
 c=$(./fa $L $bF $bA 500 2000 $RANDOM 0 | awk '{a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f chi=%.2f",m,(q/n-m*m)*6*'$L'^4}')
 h=$(./fa $L $bF $bA 500 2000 $RANDOM 1 | awk '{a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%.4f chi=%.2f",m,(q/n-m*m)*6*'$L'^4}')
 echo "$bF L$L $bA cold $c | hot $h"; done
