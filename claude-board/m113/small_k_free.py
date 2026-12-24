"""M113: time-direction defect of the g = 0 twisted SU(2) model and of zero-mode-deleted Maxwell for aspect k <= 1 (time n, space k n),
i.e. what the free / small-volume value would be if a doubling recursion existed there (none does with R1-R2; recursion_k.py).
Also the every-n lower bounds z >= log(1 + nu) >= log(1 + N_low e^{-c/k}) (lattice w <= continuum |p|). Run: python3 small_k_free.py"""
import math
from free_seed_k import defect
for model, N, c in (("twist", 24, math.sqrt(2)*math.pi), ("maxwell", 12, 2*math.pi), ("cmax", 16, math.sqrt(3)*math.pi)):
    for k in (4, 2, 1, 0.5, 0.25):
        lb = math.log1p(N*math.exp(-c/k))
        vals = []
        for n in (8, 16, 32):
            Ls = int(round(k*n))
            if Ls < 2 or Ls > 40: continue
            vals.append((n, round(defect(model, 3, n, {0: Ls, 1: Ls, 2: Ls}), 6)))
        print(f"{model:7s} k={k:5.2f}: every-n lower bound {lb:.3e}; d_time = {vals}")
