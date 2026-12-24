"""M113 (b) sanity test: the k = 4 and k = 2 recursions on a genuine (T)-theory in every direction, the 4D massive free lattice scalar
(all axes periodic, mass mu, dispersion sinh^2(w/2) = mu^2/4 + sum sin^2(p/2)). Checks z^(k)(2n) <= D_k(z^(k)(n)) whenever z^(k)(n) <= e_k.
Run: python3 test_scalar_k.py"""
import math, itertools
from recursion_k import DH
import numpy as np
def logZ(t, sides, mu):
    gr = [2*np.pi*np.arange(L)/L for L in sides]
    P = np.meshgrid(*gr, indexing="ij")
    q = mu*mu/4 + sum(np.sin(p/2)**2 for p in P)
    w = 2*np.arcsinh(np.sqrt(q))
    return float(np.sum(-np.log1p(-np.exp(-t*w))))
def z(n, k, mu):
    S = (k*n,)*3
    return 2*logZ(n, S, mu) - logZ(2*n, S, mu)
for k, kap in ((2, 1), (4, 2)):
    for n in (2, 3, 4):
        for mu in (2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 14.0, 20.0):
            z1, z2 = z(n, k, mu), z(2*n, k, mu)
            if z1 > (0.0232 if k == 2 else 0.194): continue
            D, _ = DH(z1, kap)
            print(f"k={k} n={n} mu={mu}: z(n)={z1:.4e} z(2n)={z2:.4e} bound D(z(n))={D:.4e} ok={z2 <= D}")
