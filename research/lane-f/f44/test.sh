#!/bin/sh
# clean-checkout test, about 10 s: replica estimate of chi2 against the exact one-link integral, SU(2) and U(1)
set -e
d=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); g++ -O3 -march=native -std=c++17 "$d/oneblock.cpp" -o "$t/ob"
"$t/ob" 2 2.3 4 1 therm 1.0 1 40000 1 2 5 1 test | tee "$t/a"; "$t/ob" 1 1.2 4 1 therm 1.0 1 40000 1 2 5 1 test | tee -a "$t/a"
awk '/errors:/{x=$NF;gsub(/\)/,"",x);x+=0;n++;if(x<-4||x>4)b=1}END{if(n!=2||b){print "FAIL";exit 1}print "PASS"}' "$t/a"
