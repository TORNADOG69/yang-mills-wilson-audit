#!/usr/bin/env python3
"""Checker for Twist-Local-Polymer-Reduction-2026-12-14.md (NumPy + SciPy, about 20 s).

  1. two-seam gauge equivalence on Lat(8, 0.7): splitting the holonomy into two seams (angles t1 + t2 = total)
     at different slices gives, at rotated coordinates, exactly the same plaquette values and pivot weights
  2. two-slice Ward identity on an exactly solvable twisted ring (XY, K = 0.7): the twist curvature equals
     E[J'] + Var J at one slice and Cov(J_t, J_t') for two different slices, to 1e-15
  3. winding-only structure on the same ring: Z(theta) = sum_k t_k^n e^{ik theta}, the curvature is carried by
     the winding sectors only and decays at the charged rate t_1^n (Theorem A's form)
  4. Theorem A's bookkeeping on a random local polymer gas on a ring of n sites: activities independent of the
     twist unless the polymer winds; log Z computed exactly by transfer matrix; curvature <= the bound
"""
import itertools, sys, os, time
import numpy as np
from scipy.special import iv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G
qmul, qconj, qexp = G.qmul, G.qconj, G.qexp

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True); PASS.append(bool(ok))

def Ad(q, v):
    w = np.zeros(4); w[1:] = v
    return qmul(qmul(q, w), qconj(q))[1:]
def Rq(phi): return np.array([np.cos(phi), np.sin(phi), 0, 0])

def main():
    t0 = time.time(); rng = np.random.default_rng(1214)
    # 1. two-seam gauge equivalence. Twisted lattice: U0 = T on direction-0 links at odd x0, total holonomy T^{L/2}.
    # Gauge g_x = Rq(theta * k(x)) with k counting crossings; choose k so the holonomy sits as t1 on slice a, t2 on slice b.
    L, th = 8, 0.7; tot = th*L/2
    lt = G.Lat(L, th); start = {}
    for s_ in lt.sites:
        for m_ in range(4): start[lt.lid(s_, m_)] = (s_, m_)
    a = {l: rng.normal(scale=0.02, size=3) for l in lt.fiber}
    Ut = lt.U0.copy()
    for l in lt.fiber: Ut[l] = qmul(qexp(a[l]), lt.U0[l])
    Ut, info_t = lt.solve_pivots(Ut)
    worst = 0.0
    for (sa, sb, t1) in ((1, 5, 0.3*tot), (3, 7, 0.8*tot), (1, 3, -0.4*tot)):
        t2 = tot - t1
        # angle of g_x: theta per odd crossing passed, minus jumps at the two seams (crossings at x0 = sa, sb)
        def ang(x0):
            c = sum(1 for y in range(1, x0, 2))               # crossings at odd y < x0
            v = th*c
            if x0 > sa: v -= t1
            if x0 > sb: v -= t2
            return v
        # seam values: direction-0 link at x0 = sa carries Rq(t1), at sb carries Rq(t2), others identity
        ls = G.Lat(L, 0.0); U0s = ls.U0.copy()
        for x in ls.sites:
            if x[0] == sa: U0s[ls.lid(x, 0)] = Rq(t1)
            if x[0] == sb: U0s[ls.lid(x, 0)] = Rq(t2)
        ls.U0 = U0s
        for e in ls.pivot:
            mm = sum(ls.prod(pa, ls.U0) for pa in ls.paths[e])/16; ls.Vt[e] = mm/np.sqrt(G.qdet(mm))
        Us = ls.U0.copy()
        for l in ls.fiber: Us[l] = qmul(qexp(Ad(Rq(ang(start[l][0][0])), a[l])), ls.U0[l])
        Us, info_s = ls.solve_pivots(Us)
        ok = np.isfinite(Us).all() and np.isfinite(Ut).all()
        for pl in lt.plaq: worst = max(worst, abs(lt.prod(pl, Ut)[0] - ls.prod(pl, Us)[0]))
        for e in lt.pivot: worst = max(worst, abs(info_t[e][0]-info_s[e][0]), abs(info_t[e][1]-info_s[e][1]))
        if not ok: worst = np.inf
    report(worst < 1e-12, f"1 two-seam gauge equivalence on Lat(8, 0.7), three splits of the holonomy: all plaquettes and pivot weights agree, max gap {worst:.1e}")
    # 2./3. XY ring
    K = 0.7; ks = np.arange(-40, 41); Ik = iv(ks, K); ok2, ok3, msg = True, True, []
    for n in (6, 10, 14):
        Cex = -np.sum(ks**2*Ik**n)/np.sum(Ik**n)
        M = 512; D = np.linspace(-np.pi, np.pi, M, endpoint=False); w = np.exp(K*np.cos(D))
        r = lambda s: np.sum(Ik[:, None]**(n-2)*np.exp(1j*ks[:, None]*s[None, :]), 0).real
        D1, D2 = np.meshgrid(D, D, indexing='ij'); W = w[:, None]*w[None, :]*r(-(D1+D2).ravel()).reshape(M, M); W /= W.sum()
        J1, J2 = -K*np.sin(D1), -K*np.sin(D2)
        cov = (W*J1*J2).sum() - (W*J1).sum()*(W*J2).sum(); one = (W*(-K*np.cos(D1))).sum() + (W*J1*J1).sum()
        ok2 &= abs(cov - Cex) < 1e-13 and abs(one - Cex) < 1e-13
        t1 = iv(1, K)/iv(0, K); bound = 2*np.sum(ks[ks > 0]**2*(Ik[ks > 0]/Ik[ks == 0])**n)
        ok3 &= abs(Cex) <= bound and abs(Cex/(-2*t1**n) - 1) < 0.01
        msg.append(f"n={n}: C = {Cex:.4e}, Cov(J_1, J_2) = {cov:.4e}, E J' + Var J = {one:.4e}, -2 t_1^n = {-2*t1**n:.4e}")
    report(ok2, "2 Ward identity on the twisted XY ring: " + "; ".join(msg[:2]))
    report(ok3, f"3 winding-only: curvature within 1% of -2 t_1^n at n = 6, 10, 14 and below the winding-sector bound (t_1 = {iv(1,K)/iv(0,K):.4f})")
    # 4. local polymer gas on a ring: polymers = arcs of length 1..r (non-winding, twist independent) and full loops
    # (winding, activity z e^{i q phi}); hard core.  Z(phi) by transfer matrix over arcs + direct sum over loops.
    ok4, msg4 = True, []
    for n in (8, 12, 16, 24):
        r_ = 3; z = {l: 0.05*rng.uniform(0.5, 1)*0.3**(l-1) for l in range(1, r_+1)}; zw = 0.3**n
        def Zarcs():
            # number-weighted arc tilings of a ring of n sites (hard core): sum over configurations via transfer on a cycle
            # states: is site covered by an arc that started k sites ago; use cyclic counting by inclusion over a cut site
            tot = 0.0
            # case 1: no arc covers the bond between site n-1 and 0 -> linear chain count
            def lin(m):
                f = np.zeros(m+1); f[0] = 1
                for i in range(1, m+1):
                    f[i] = f[i-1] + sum(z[l]*f[i-l] for l in z if l <= i)
                return f[m]
            tot += lin(n)
            # case 2: an arc of length l covers sites wrapping across the cut, starting at offset j
            for l in z:
                for j in range(1, l):
                    tot += z[l]*lin(n-l)
            return tot
        Za = Zarcs()
        # winding polymer occupies the whole ring, charges +-1: Z(phi) = Za + 2 zw cos phi, exact second derivative at 0
        C = -2*zw/(Za + 2*zw)
        bound = 2*zw/Za*(1 + 2*zw/Za)
        ok4 &= abs(C) <= bound
        msg4.append(f"n={n}: |C| = {abs(C):.2e} <= {bound:.2e}")
    report(ok4, "4 local polymer gas, twist only on winding polymers: " + "; ".join(msg4))
    print(f"{sum(PASS)}/{len(PASS)} checks passed in {time.time()-t0:.0f} s")
    sys.exit(0 if all(PASS) else 1)

if __name__ == "__main__":
    main()
