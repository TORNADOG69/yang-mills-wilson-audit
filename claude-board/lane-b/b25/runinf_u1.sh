cd claude-board/lane-b/b25
while pgrep -f runinf.sh >/dev/null; do sleep 20; done
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run influence_u1.py 12 1.5 300 3000 41 typical inf_u1_typ_1.5.npz ) &
( run influence_u1.py 12 1.5 300 3000 42 full inf_u1_full_1.5.npz ) &
( run influence_u1.py 12 1.5 300 3000 43 frust inf_u1_frust_1.5.npz ) &
( run influence_u1.py 12 1.1 300 3000 44 typical inf_u1_typ_1.1.npz ) &
wait
