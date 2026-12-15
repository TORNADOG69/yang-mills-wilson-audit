#!/usr/bin/env python3
"""Checker for Fiber-Strip-Split-2026-12-16.md: proves #147's hypothesis (R) by splitting #123's analyticity
radius delta_f = 6/sqrt3 between #91's tree-line Cauchy estimates (radius delta_f - rho) and #147's Lemma H
(radius rho), then optimises rho. Uses the constants and route of #148.
1. The split: #91's Cauchy derivative bound at points with |Im| <= rho, on random complex points of an explicit
   analytic test factor (exact sup on the strip).
2. #123's KP threshold as a function of the radius left to #91 (proved and checked constants).
3. One-step thresholds with (R) proved, optimised over rho, for #148's proved (Lemma CS) and checked (symbol) constants.
Run: python3 check_fiber_strip_split_20261216.py   (numpy + scipy, under a minute)
"""
import math, sys
import numpy as np
import check_fiber_symbol_decay_20261216 as S

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

DF = 6/math.sqrt(3)

def lref_123(m1, K1, dfl, rhoT=238.6):
    R = 0.0345; M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45; Bsz, Ncomp = 81, 135; delta = m1/2
    r = np.arange(0, 400000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    s1 = float((cnt*(1 + r)*np.exp(-delta*r)).sum())
    W = (Bsz*Ncomp)**2*K1*math.exp(2*m1); coef = 8*math.e**2*W*s1/dfl**2
    def epsf(beta):
        t = math.sqrt(3)*rhoT/(R*math.sqrt(beta))
        return math.expm1(NPL*M*t**3/(1 - t) + (NPIV*0.439 + NLINK*4.1e-4)*t**2), t
    lo, hi = 5.0, 80.0
    for _ in range(200):
        mid = (lo + hi)/2; e_, t_ = epsf(10**mid)
        if t_ < 0.5 and math.e*coef*e_ <= 0.5 and e_*math.e/(1 - math.e*coef*e_) <= 0.5: hi = mid
        else: lo = mid
    return hi

def check_split():
    """f(b) = prod_c (1 + a cos b_c) on the strip |Im b| <= DF has sup (1 + a cosh DF)^n. #91 bounds d-th mixed
    derivatives at real points by eps (d/DF)^d; at points with |Im| <= rho the same Cauchy argument gives
    eps (d/(DF - rho))^d. Test on random complex points and random derivative multi-indices."""
    rng = np.random.default_rng(5); a, n = 0.3, 3; eps = (1 + a*math.cosh(DF))**n; worst = 0.0
    for _ in range(4000):
        rho = rng.uniform(0, DF*0.9); b = rng.normal(size=n) + 1j*rng.uniform(-rho, rho, size=n)
        orders = rng.integers(0, 4, size=n); d = int(orders.sum())
        if d == 0: continue
        val = 1.0
        for c in range(n):
            k = orders[c]   # k-th derivative of 1 + a cos b
            val *= abs((1 if k == 0 else 0) + a*math.cos(0) * [np.cos, lambda x: -np.sin(x), lambda x: -np.cos(x), np.sin][k % 4](b[c]))
        worst = max(worst, val/(eps*(d/(DF - rho))**d))
    report(worst <= 1, f"split: |d^d f| <= eps_f (d/(delta_f - rho))^d at random points with |Im b| <= rho (4000 tests, max ratio {worst:.2e})")

def main():
    check_split()
    lam_rw = 2/121 - 74*(math.cosh(0.02) - 1); K_rw = 1/lam_rw
    m123 = 0.0177; K123 = 1/(2/121 - 94.5*(math.cosh(m123) - 1))
    base_p = lref_123(m123, K123, DF); base_c = lref_123(S.GS, 1/S.LS, DF)
    rhos = [0.03, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
    shifts_p = {r: lref_123(m123, K123, DF - r) - base_p for r in rhos}
    shifts_c = {r: lref_123(S.GS, 1/S.LS, DF - r) - base_c for r in rhos}
    report(all(shifts_p[r] > 0 for r in rhos) and shifts_p[3.0] > shifts_p[1.5],
           "#123 KP threshold shift when #91 keeps radius delta_f - rho: " + ", ".join(f"rho {r}: {shifts_p[r]:+.2f}" for r in rhos)
           + f" decades (proved constants; checked constants differ by at most {max(abs(shifts_c[r] - shifts_p[r]) for r in rhos):.2f})")
    out = {}
    for name, args, shifts, dlc, cs in (("old", (0.02, K_rw, 1, 0.009, m123, K123), shifts_p, 0.0, False),
                                    ("P", (0.02, K_rw, 1, 0.009, m123, K123), shifts_p, 0.0, True),
                                    ("C", (S.GS, 1/S.LS, 8, S.GS/2, S.GS, 1/S.LS), shifts_c, base_c - lref_123(m123, K123, DF), True)):
        best = None
        for r in rhos:
            c = S.Consts(name, *args, 34.15 + dlc + shifts[r], cs=cs)
            Lp = 2*c.d0 + 1
            res = route_rho(c, Lp, Lp, r)
            if best is None or res['logb'] < best[0]['logb']: best = (res, r)
        out[name] = best
    o, p, c = out["old"], out["P"], out["C"]
    report(p[0]['logb'] < 51.0 and c[0]['logb'] < 42.0,
           f"one step with (R) proved: #147's constants 10^{o[0]['logb']:.2f} at rho = {o[1]} (#147 had 10^51.67 with a guessed cost at rho = 3); proved constants (Lemma CS) 10^{p[0]['logb']:.2f} at rho = {p[1]} (A_NG {p[0]['ANG']:.0f}, near {p[0]['dn']}, d* {p[0]['dstar']}); "
           f"checked symbol constants 10^{c[0]['logb']:.2f} at rho = {c[1]} (A_NG {c[0]['ANG']:.0f}, near {c[0]['dn']}, d* {c[0]['dstar']})")
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)

def route_rho(c, L, reach0, rho):
    D, Dm = S.D, S.Dm
    NL = np.where(D == 0, 0.0, (L + 2*D)**4 - (L + 2*D - 2)**4)
    lb = c.lref; rc = 1e4
    for _ in range(100):
        mu = 2*rc*c.tail*c.rowS
        q = 45*176*c.c**2/rho**2 + 2*mu/rho
        mn = np.minimum(2.0, q)
        ANG = 0.19 + c.sig*float(np.sum(NL*mn))/L**4; vf = 1 + float(np.sum(NL*mn))/L**4
        dn = int(np.argmax(q <= 2))
        def nu(ds):
            nn = np.arange(1, 400); qf = float(np.sum((nn + 2)**4*q[np.minimum((nn*ds/2).astype(int), Dm-1)]))
            far = vf*sum(S.bell[m+1]*math.factorial(2*m+2)*0.19*((2*m+2)/(c.kp*math.e))**(2*m+2)*qf**m for m in range(1, 10))
            return far + vf*4*0.19*math.exp(-c.kp*max(0, ds - 2*dn))
        ds = c.dG
        while nu(ds) > 1e-7: ds += 20
        Ebd = 94.5**2*45*rc**2*c.K*c.T1[ds]*c.Kp
        A = S.nb + S.alpha + S.AG + ANG + nu(ds) + Ebd
        rt = S.alpha/(2*(2*ds + 1)**4)
        ent = math.log(math.e*(2*(reach0 + ds) + 1)**4); need = math.log(2*L**4/rt)
        rc = math.sqrt(S.C_bad*(S.haar(lb) + L**4*A + ent + need + 1))
        lb = c.lref + 2*math.log10(rc/S.rref)
    return dict(logb=lb, ANG=ANG, dstar=ds, dn=dn)

if __name__ == "__main__":
    main()
