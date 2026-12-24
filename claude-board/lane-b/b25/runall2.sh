cd claude-board/lane-b/b25
while pgrep -f runall.sh >/dev/null; do sleep 20; done
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run fiber_mc.py 12 2.0 300 3000 2 21 fiber_frust su2_frust_2.0.npz; run fiber_mc.py 12 2.0 300 3000 2 22 fiber_cold su2_cold_2.0.npz ) &
( run fiber_mc.py 12 2.5 300 3000 2 23 fiber_frust su2_frust_2.5.npz; run u1_fiber_mc.py 12 1.5 300 3000 2 27 fiber_hot u1_hot_1.5.npz ) &
( run fiber_mc.py 12 2.0 300 3000 2 24 fiber_hot su2_hot_2.0.npz ) &
( run u1_fiber_mc.py 12 1.5 300 3000 2 25 fiber_frust u1_frust_1.5.npz; run fiber_mc.py 12 2.5 300 3000 2 26 fiber_hot su2_hot_2.5.npz ) &
wait
