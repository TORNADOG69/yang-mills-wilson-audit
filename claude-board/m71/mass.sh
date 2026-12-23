for p in "$@"; do set -- $p; ./fa 12 $1 $2 600 4000 $RANDOM 0 > m_${1}_${2}.txt; python3 corr.py m_${1}_${2}.txt 12 A; python3 corr.py m_${1}_${2}.txt 12 F; done
