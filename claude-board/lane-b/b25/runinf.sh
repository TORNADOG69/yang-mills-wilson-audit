cd claude-board/lane-b/b25
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run influence_su2.py 12 2.0 300 2000 31 typical inf_su2_typ_2.0.npz; run influence_su2.py 12 2.0 300 2000 35 full inf_su2_full_2.0.npz ) &
( run influence_su2.py 12 2.5 300 2000 32 typical inf_su2_typ_2.5.npz; run influence_su2.py 12 2.5 300 2000 36 full inf_su2_full_2.5.npz ) &
( run influence_su2.py 12 2.0 300 2000 33 frust inf_su2_frust_2.0.npz; run influence_su2.py 12 2.0 300 2000 37 hot inf_su2_hot_2.0.npz ) &
( run influence_su2.py 12 2.5 300 2000 34 frust inf_su2_frust_2.5.npz; run influence_su2.py 12 1.5 300 2000 38 typical inf_su2_typ_1.5.npz ) &
wait
