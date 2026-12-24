"""M113 (b): does Dot's k = 2 seed imply the k = 4 seed? Bound d_i at (axis i = n, others 4n) from the k = 2 base d_j(n; 2n,2n,2n) <= x
using only R1, R2 (value iteration as in recursion_k.py). Run: python3 k2_to_k4.py"""
from recursion_k import bounds
for x in (0.010, 0.020, 0.022, 0.0232):
    B = bounds(x, 1, pad=2)
    v = max(B[(i, tuple(0 if a == i else 2 for a in range(4)))] for i in range(4))
    print(f"k=2 seed x={x}: k=4 seed z4(n) <= {v:.5f}  (k=4 threshold 0.194; 8x = {8*x:.4f})")
