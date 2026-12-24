cd claude-board/lane-b/b25
while pgrep -f runinf3.sh >/dev/null; do sleep 20; done
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run influence_u1_lin.py 12 1.5 300 3000 61 full lin_u1_full_1.5.npz ) &
( run influence_u1_lin.py 12 1.5 300 3000 62 typical lin_u1_typ_1.5.npz ) &
( run influence_u1_lin.py 12 4.0 300 3000 63 full lin_u1_full_4.0.npz ) &
( run influence_u1_lin.py 12 4.0 300 3000 64 typical lin_u1_typ_4.0.npz ) &
wait
