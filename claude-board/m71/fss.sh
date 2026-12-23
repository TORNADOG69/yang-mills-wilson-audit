bF=$1; L=$2; shift 2
for bA in "$@"; do
 ./fa $L $bF $bA 500 3000 $RANDOM 0 > raw_${bF}_${L}_${bA}.txt
 awk -v L=$L -v bF=$bF -v bA=$bA '{a+=$3;q+=$3*$3;n++} END{m=a/n;printf "%s %d %s PA=%.4f chi=%.2f\n",bF,L,bA,m,(q/n-m*m)*6*L^4}' raw_${bF}_${L}_${bA}.txt
done
