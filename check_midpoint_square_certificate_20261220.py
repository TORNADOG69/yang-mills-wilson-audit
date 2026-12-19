#!/usr/bin/env python3
"""Checker for the square (Christoffel) certificate on omega_delta(0).

Theorem SQ (MP.md): for nu = sum phi_a delta_{Delta_a} (the F-measure), any polynomial
R(z) = sum_{k<=r} c_k T_k(z), 2r <= H-b, with l = min_{z in [1,cosh delta]} R(z)^2 > 0:
   omega_delta(0) <= c^T G c / (l F(H)),  G_jk = (F~(j+k) + F~(|j-k|))/2,
   F~(x) = F(H-x) = B(H-x-b)+B(H-x+b)-2B(H-x)   (same-period readings only).
Here c is the Christoffel minimiser with R(cosh delta)=1 (computed in mpmath from
readings of a Delta-binned copy of the measure: only a choice, validity does not depend on it).
The numerator c^T G c = sum_a phi_a R(z_a)^2 is evaluated on the exact atoms as a
positive sum (R in product form), which is the same number without cancellation.
Usage: python3 check_midpoint_square_certificate_20261220.py L1 L2 beta[,..] P[,..] [b]
"""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, scipy.special as sp, mpmath as mp
from check_strong_coupling_z2_20261220 import sector_data
mp.mp.dps = 160

def atoms(res, P):
    H = P // 2
    logZ = sp.logsumexp(np.concatenate([-P * E for E, _ in res]))
    Ds, Ls = [], []
    for E, S in res:
        A2 = S ** 2; ok = A2 > 0
        Ds.append(np.abs(E[:, None] - E[None, :])[ok])
        Ls.append((-H * (E[:, None] + E[None, :]))[ok] + np.log(A2[ok]) - logZ)
    return np.concatenate(Ds), np.concatenate(Ls)   # log rho_a, |Delta_a|

def lcosh(x):  # log cosh, stable
    x = np.abs(x); return x + np.log1p(np.exp(-2 * x)) - np.log(2)

def run(res, P, b):
    H = P // 2
    E0, S0 = res[0]; iv = np.argmin(E0); w0 = S0[iv] ** 2
    sig = (w0 > 1e-24 * w0.max()) & (E0 > 1e-10); m_s = E0[sig].min(); d = m_s / 2
    D, lr = atoms(res, P)
    pos = D > 1e-13                         # Delta = 0 atoms carry phi = 0
    lB_H = sp.logsumexp(lr)                 # B(H) = mu total
    D, lr = D[pos], lr[pos]
    lphi = lr + np.log(4.0) + 2 * np.log(np.sinh(b * D / 2))   # 2(cosh bD - 1) = 4 sinh^2(bD/2)
    lF = sp.logsumexp(lphi)                 # F(H) = nu total
    small = D < d
    om_true = np.exp(sp.logsumexp(lphi[small]) - lF) if small.any() else 0.0
    MP = 2 * (np.cosh(b * d) - 1) * np.exp(lB_H - lF)
    # --- readings of a binned copy (node choice only) ---
    key = np.round(D, 3)
    u, inv = np.unique(key, return_inverse=True)
    lw = np.full(len(u), -np.inf); np.logaddexp.at(lw, inv, lphi - lF)
    # weighted-mean Delta per bin
    wt = np.exp(lphi - lF - lw[inv]); Dm = np.bincount(inv, wt * D) / np.bincount(inv, wt)
    keep = lw + lcosh(H * Dm) > -np.log(10) * 140
    Dm, lw = Dm[keep], lw[keep]
    xs = range(0, H - b + 1)
    Fx = [mp.fsum(mp.exp(mp.mpf(float(l))) * mp.cosh(mp.mpf(float(x)) * mp.mpf(float(dd)))
                  for l, dd in zip(lw, Dm)) for x in xs]   # F~(x)/F(H), binned copy
    zd = mp.cosh(mp.mpf(d))
    best = (1.0, 0)
    rmax = (H - b) // 2
    lphi_n = lphi - lF; z = np.cosh(D)
    for r in range(1, rmax + 1):
        G = mp.matrix(r + 1, r + 1)
        for j in range(r + 1):
            for k in range(r + 1):
                G[j, k] = (Fx[j + k] + Fx[abs(j - k)]) / 2
        v = mp.matrix([mp.chebyt(k, zd) for k in range(r + 1)])
        try:
            y = mp.lu_solve(G, v)
        except ZeroDivisionError:
            continue
        c = y / (v.T * y)[0]
        # monomial coefficients of R, then roots
        mono = [mp.mpf(0)] * (r + 1)
        for k in range(r + 1):
            tk = mp.taylor(lambda t: mp.chebyt(k, t), 0, k)
            for i, a in enumerate(tk): mono[i] += c[k] * a
        try:
            rts = mp.polyroots(mono[::-1], maxsteps=400, extraprec=600)
        except mp.libmp.libhyper.NoConvergence:
            continue
        lead = mono[-1]
        rts_c = np.array([complex(t) for t in rts])
        # log R(z_a)^2 on exact atoms, product form
        with np.errstate(divide='ignore'):
          lR2 = 2 * float(mp.log(abs(lead))) + np.sum(2 * np.log(np.abs(z[:, None] - rts_c[None, :])), axis=1)
        num = sp.logsumexp(lphi_n + lR2)
        # variant (f): keep only real roots > zd, R_f = prod (q - z)/(q - zd) >= 1 on [1, zd], l = 1
        qf = [mp.re(t) for t in rts if abs(mp.im(t)) < mp.mpf(10) ** -40 and mp.re(t) > zd]
        if qf:
            qf_np = np.array([float(q) for q in qf]); nf = np.array([float(q - zd) for q in qf])
            with np.errstate(divide='ignore'):
                lRf = np.sum(2 * np.log(np.abs(qf_np[None, :] - z[:, None]) / nf[None, :]), axis=1)
            bf = float(np.exp(sp.logsumexp(lphi_n + lRf)))
            if bf < best[0]: best = (bf, r)
        # l = min of R^2 on [1, zd]: endpoints + real critical points
        dmono = [i * mono[i] for i in range(1, r + 1)]
        cands = [mp.mpf(1), zd]
        # minima of R^2 sit at endpoints, real roots of R, or real roots of R'
        if any(abs(mp.im(t)) < mp.mpf(10) ** -40 and 1 <= mp.re(t) <= zd for t in rts):
            continue                               # l = 0: certificate useless
        if r >= 2:
            for t in mp.polyroots(dmono[::-1], maxsteps=400, extraprec=600):
                if abs(mp.im(t)) < mp.mpf(10) ** -40 and 1 <= mp.re(t) <= zd: cands.append(mp.re(t))
        ev = lambda t: lead * mp.fprod([t - q for q in rts])
        ell = min(abs(ev(t)) ** 2 for t in cands)
        if ell <= 0: continue
        bnd = float(mp.e ** (mp.mpf(num)) / ell)
        if bnd < best[0]: best = (bnd, r)
    return dict(m_s=m_s, om=om_true, MP=MP, SQ=best[0], r=best[1], rmax=rmax)

if __name__ == '__main__':
    L1, L2 = int(sys.argv[1]), int(sys.argv[2])
    betas = [float(v) for v in sys.argv[3].split(',')]
    Ps = [int(v) for v in sys.argv[4].split(',')]
    b = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    for beta in betas:
        res = sector_data(L1, L2, beta)
        for P in Ps:
            o = run(res, P, b)
            ok = o['om'] <= o['SQ'] * (1 + 1e-9) and o['om'] <= o['MP'] * (1 + 1e-9)
            print(f"L={L1}x{L2} beta={beta} b={b} P={P:3d} m_s={o['m_s']:.4f} omega0={o['om']:.3e} "
                  f"MP={o['MP']:.3e} SQ={o['SQ']:.3e} (r={o['r']}/{o['rmax']}) "
                  f"{'OK' if ok else 'VIOLATION'}", flush=True)
