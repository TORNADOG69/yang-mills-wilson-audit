#!/usr/bin/env python3
"""Readings-only arithmetic cross-check (3x3, beta=0.7, b=1, P=20, r=4).
Computes the raw same-period readings B(t), t = 1..11, in mpmath (dps 80) directly from the
exact spectral data (all pairs, no binning), forms F(t), the Gram matrix G and c^T G c, and
compares with the atom-side positive-sum evaluation used by check_sos_certificate.py."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, scipy.special as sp, mpmath as mp
from check_strong_coupling_z2_20261220 import sector_data
mp.mp.dps = 80
L1, L2, beta, b, P, r = 3, 3, 0.7, 1, 20, 4
H = P // 2
res = sector_data(L1, L2, beta)
E0, S0 = res[0]; iv = np.argmin(E0); w0 = S0[iv] ** 2
sig = (w0 > 1e-24 * w0.max()) & (E0 > 1e-10); d = E0[sig].min() / 2
Ei, Ej, A = [], [], []
for E, S in res:
    ii, jj = np.nonzero(S ** 2 > 0); Ei.append(E[ii]); Ej.append(E[jj]); A.append(S[ii, jj] ** 2)
Ei, Ej, A = map(np.concatenate, (Ei, Ej, A))
lZ = sp.logsumexp(np.concatenate([-P * E for E, _ in res]))
def B(t):  # exact reading in mp: sum_ij e^{-(P-t)E_i - t E_j} |S_ij|^2 / Z
    l = -(P - t) * Ei - t * Ej + np.log(A) - lZ
    return mp.fsum(mp.exp(mp.mpf(float(v))) for v in l)
ts = range(H - 2 * r - b, H + b + 1)
Bt = {t: B(t) for t in ts}
Ft = lambda x: Bt[H - x - b] + Bt[H - x + b] - 2 * Bt[H - x]   # F~(x) = F(H-x)
G = mp.matrix(r + 1, r + 1)
for j in range(r + 1):
    for k in range(r + 1): G[j, k] = (Ft(j + k) + Ft(abs(j - k))) / 2
zd = mp.cosh(mp.mpf(d)); v = mp.matrix([mp.chebyt(k, zd) for k in range(r + 1)])
y = mp.lu_solve(G, v); c = y / (v.T * y)[0]
quad = (c.T * G * c)[0]
# atom side: sum phi_a R(z_a)^2, R evaluated in mp Chebyshev form on exact atoms with phi>0
D = np.abs(Ei - Ej); l = -H * (Ei + Ej) + np.log(A) - lZ
m = D > 1e-13; D, l = D[m], l[m]
lphi = l + np.log(4.0) + 2 * np.log(np.sinh(b * D / 2))
# group atoms by Delta to 1e-14 is not needed: evaluate R in numpy on Chebyshev with float c
cf = np.array([float(ci) for ci in c]); z = np.cosh(D)
Rz = np.polynomial.chebyshev.chebval(z, cf)
atom = np.exp(sp.logsumexp(lphi + 2 * np.log(np.abs(Rz) + 1e-300)))
FH = Ft(0)
print(f"F(H) readings={mp.nstr(FH,15)} atoms={np.exp(sp.logsumexp(lphi)):.15e}")
print(f"c^T G c from readings = {mp.nstr(quad,12)}; atom-side = {atom:.12e}; rel diff = {float(abs(quad-atom)/atom):.2e}")
print(f"R(zd) = {mp.nstr(mp.fsum(c[k]*mp.chebyt(k,zd) for k in range(r+1)),6)};  bound/ell (ell checked in main) = {mp.nstr(quad/FH,6)}")
# precision demand: perturb each reading by relative 10^-s and recompute c^T G c (same c)
import random
random.seed(1)
for s in (8, 12, 16, 24):
    Bp = {t: Bt[t] * (1 + mp.mpf(random.uniform(-1, 1)) * mp.mpf(10) ** -s) for t in ts}
    Fp = lambda x: Bp[H - x - b] + Bp[H - x + b] - 2 * Bp[H - x]
    Gp = mp.matrix(r + 1, r + 1)
    for j in range(r + 1):
        for k in range(r + 1): Gp[j, k] = (Fp(j + k) + Fp(abs(j - k))) / 2
    print(f"readings to rel 1e-{s}: c^T G c / F(H) = {mp.nstr((c.T*Gp*c)[0]/Fp(0),6)}")
