"""M114, GUESS-level: where an SU(2) k = 1/2 (and 1/4) seed would have to sit if a recursion with the falsifier-capped threshold existed.
Uses M113's glueball + torelon gas (m113/su2_gas_k.py, units sqrt(sigma) = 1; time extent L, spatial side kL). Run: python3 su2_k_half.py"""
import sys; sys.path.insert(0, "../m113")
from su2_gas_k import zk
def cross(k, thr, lo=0.5, hi=30.0):
    for _ in range(80):
        mid = (lo + hi)/2
        if zk(mid, k) > thr: lo = mid
        else: hi = mid
    return hi
for k, thrs in ((0.5, (0.0448, 1.22e-3, 3.06e-4)), (0.25, (8.37e-5, 2.4e-8, 6.0e-9)), (2, (0.022,))):
    for thr in thrs:
        L = cross(k, thr)
        print(f"k={k}: threshold {thr:.3g}: time extent L*sqrt(sigma) = {L:.3f}, spatial side = {k*L:.3f}")
