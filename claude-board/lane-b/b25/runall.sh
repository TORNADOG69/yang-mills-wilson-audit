cd claude-board/lane-b/b25
run(){ python3 -I "$@" > log_$(basename ${@: -1} .npz).txt 2>&1; }
( run fiber_mc.py 12 2.0 300 3000 2 11 fiber su2_fib_2.0.npz; run fiber_mc.py 12 1.5 300 3000 2 12 fiber su2_fib_1.5.npz ) &
( run fiber_mc.py 12 2.5 300 3000 2 13 fiber su2_fib_2.5.npz; run fiber_mc.py 12 2.5 300 3000 2 14 full su2_full_2.5.npz ) &
( run fiber_mc.py 12 2.0 300 3000 2 15 full su2_full_2.0.npz; run u1_fiber_mc.py 12 0.8 300 3000 2 16 fiber u1_fib_0.8.npz ) &
( run u1_fiber_mc.py 12 1.5 300 3000 2 17 fiber u1_fib_1.5.npz; run u1_fiber_mc.py 12 1.5 300 3000 2 18 full u1_full_1.5.npz; run u1_fiber_mc.py 12 1.1 300 3000 2 19 fiber u1_fib_1.1.npz ) &
wait
