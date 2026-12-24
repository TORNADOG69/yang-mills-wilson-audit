cd claude-board/lane-b/b25
while pgrep -f runinf_u1.sh >/dev/null || pgrep -f runinf.sh >/dev/null; do sleep 20; done
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run influence_su2.py 12 6.0 300 1500 51 typical inf_su2_typ_6.0.npz ) &
( run influence_su2.py 12 4.0 300 1500 52 typical inf_su2_typ_4.0.npz ) &
( run influence_u1.py 12 4.0 300 3000 53 typical inf_u1_typ_4.0.npz ) &
( run influence_u1.py 12 1.5 300 3000 54 hot inf_u1_hot_1.5.npz ) &
wait
