#!/usr/bin/env python3
"""k-body cumulant decay for the smoothed small-field fiber measure (stacked on #120).

Run:  python3 -W error::RuntimeWarning check_fiber_k_body_20261214.py     (~40 s, numpy)

Checks
 1. Lemma N (nested-P recursion): kappa_k is the sum of exactly (k-1)! covariances of nested observables
    P(F,G) = <grad F, A^-1 grad G>; term count for k = 3..8 by symbolic recursion.
 2. Lemma N exactly in 1D (explicit A^-1 grad): recursion vs direct cumulants for k = 3, 4, 5.
 3. Lemma D (pointwise domination): sup |A^-1 grad F| <= sup |grad F| / inf Hess V, 1D convex examples.
 4. Septic retraction profile (C^3 smoothstep, T in C^4): |D^j T| for j <= 4 by exact Taylor jets.
 5. Toy chain: exact kappa_4 and kappa_5 decay at least at the full Helffer-Sjostrand rate.
 6. Wilson constants with the septic profile: beta threshold, tau3, tau4, full rate.
"""
import itertools, sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_three_body_20261214 as TB

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---------------------------------------------------------------- Lemma N: symbolic recursion
def dexp(e, W):
    if e[0] == 'L': return []
    F, G = e[1], e[2]
    return [('P', f, G) for f in dexp(F, W)] + [('P', F, g) for g in dexp(G, W)] + [('P', F, ('P', ('L', W), G))]
def dterm(t, W):
    F, G = t[1], t[2]
    out = [('Cov', G, ('P', ('L', W), F)), ('Cov', ('L', W), ('P', G, F))]
    return out + [('Cov', f, G) for f in dexp(F, W)] + [('Cov', F, g) for g in dexp(G, W)]
def expand(names):
    terms = [('Cov', ('L', names[0]), ('L', names[1]))]
    for W in names[2:]: terms = [s for t in terms for s in dterm(t, W)]
    return terms
def depth(e): return 0 if e[0] == 'L' else 1 + max(depth(e[1]), depth(e[2]))
def nP(e): return 0 if e[0] == 'L' else 1 + nP(e[1]) + nP(e[2])

def check_count():
    ok = True; rows = []
    for k in range(3, 9):
        ts = expand([f"X{i}" for i in range(k)])
        ok &= len(ts) == math.factorial(k-1) and all(nP(t[1]) + nP(t[2]) == k-2 for t in ts)
        rows.append(f"k={k}: {len(ts)}")
    report(ok, "Lemma N term count = (k-1)!, each term has exactly k-2 nested P's (one binary tree with k leaves): " + ", ".join(rows))

# ---------------------------------------------------------------- Lemma N exactly in 1D
class OneD:
    def __init__(s, V, n=320001, X=8.0):
        s.x = np.linspace(-X, X, n); s.h = s.x[1]-s.x[0]; v = V(s.x)
        s.w = np.exp(-(v - v.min())); s.w /= s.w.sum(); s.mk = s.w > 1e-40
        s.V2 = np.gradient(np.gradient(v, s.h), s.h)
    def E(s, f): return (f*s.w).sum()
    def c(s, f): return f - s.E(f)
    def G(s, F):
        g = s.c(F)*s.w; left = np.cumsum(g) - g/2; right = np.cumsum(g[::-1])[::-1] - g/2
        num = np.where(s.x < 0, -left, right); u = np.zeros_like(s.x); u[s.mk] = s.h*num[s.mk]/s.w[s.mk]; return u
    def d(s, f): return np.gradient(f, s.h)
    def ev(s, e, obs):
        if e[0] == 'L': return obs[e[1]]
        return s.d(s.ev(e[1], obs))*s.G(s.ev(e[2], obs))
    def cumulant(s, fs):
        fs = [s.c(f) for f in fs]; k = len(fs)
        def parts(lst):
            if not lst: yield []; return
            a = lst[0]
            for p in parts(lst[1:]):
                for i in range(len(p)): yield p[:i] + [[a] + p[i]] + p[i+1:]
                yield [[a]] + p
        tot = 0.0
        for p in parts(list(range(k))):
            if any(len(b) == 1 for b in p): continue
            val = (-1)**(len(p)-1)*math.factorial(len(p)-1)
            for b in p: val *= s.E(np.prod([fs[i] for i in b], axis=0))
            tot += val
        return tot

def check_recursion_1d():
    o = OneD(lambda x: 0.5*x*x + 0.35*np.cos(1.3*x - 0.7) + 0.0125*x**4)
    x = o.x
    obs = {'A': np.sin(x), 'B': x + 0.3*x**2, 'C': np.tanh(x - 0.5), 'D': np.cos(0.7*x), 'F': x**2/(1 + x**2)}
    names = ['A', 'B', 'C', 'D', 'F']; worst = 0; rows = []
    for k in (3, 4, 5):
        ts = expand(names[:k])
        val = sum(o.E(o.c(o.ev(t[1], obs))*o.c(o.ev(t[2], obs))) for t in ts)
        ex = o.cumulant([obs[n] for n in names[:k]])
        rel = abs(val - ex)/abs(ex); worst = max(worst, rel); rows.append(f"k={k}: {val:.6e} vs {ex:.6e}")
    report(worst < 1e-5, "Lemma N in 1D (recursion vs direct cumulant): " + "; ".join(rows) + f"; worst relative error {worst:.1e}")

def check_domination():
    worst = 0; rows = []
    for V, F in [(lambda x: 0.5*x*x + 0.2*np.cos(x), lambda x: np.sin(2*x)),
                 (lambda x: 0.8*x*x + 0.05*x**4 + 0.3*np.sin(x), lambda x: np.tanh(3*x)),
                 (lambda x: 0.6*x*x + 0.25*np.cos(2*x - 1), lambda x: np.cos(x) + 0.5*np.sin(3*x))]:
        o = OneD(V, n=160001); f = F(o.x); u = o.G(f)
        lam = o.V2[o.mk].min(); r = np.abs(u[o.mk]).max()/(np.abs(o.d(f)[o.mk]).max()/lam)
        worst = max(worst, r); rows.append(f"{r:.3f}")
    report(worst <= 1 + 1e-6, "Lemma D in 1D: sup|A^-1 grad F| / (sup|grad F| / inf V'') = " + ", ".join(rows) + " (all <= 1)")

# ---------------------------------------------------------------- septic profile, exact jets
ORD = 5
def smul(a, b): return np.convolve(a, b)[:ORD]
def ssqrt(a):
    r = np.zeros(ORD); r[0] = np.sqrt(a[0])
    for n in range(1, ORD): r[n] = (a[n] - sum(r[k]*r[n-k] for k in range(1, n)))/(2*r[0])
    return r
def sinv(a):
    r = np.zeros(ORD); r[0] = 1/a[0]
    for n in range(1, ORD): r[n] = -sum(a[k]*r[n-k] for k in range(1, n+1))/a[0]
    return r
S7 = np.polynomial.Polynomial([0, 0, 0, 0, 35, -84, 70, -20])
Hint = (np.polynomial.Polynomial([1]) - S7).integ()    # int_0^x (1 - S7)
def hser(sser, s0, w):
    s = sser[0]
    if s <= s0: return sser.copy()
    if s >= s0 + w:
        r = np.zeros(ORD); r[0] = s0 + w*Hint(1.0); return r
    xs = (sser - np.eye(ORD)[0]*s0)/w
    out = np.zeros(ORD); p = np.zeros(ORD); p[0] = 1
    for cf in Hint.coef:
        out += cf*p; p = smul(p, xs)
    return s0*np.eye(ORD)[0] + w*out
def DT_norms(s0=1.0, w=1.0, seed=3):
    rng = np.random.default_rng(seed); M = np.zeros(ORD)
    for s in np.concatenate([np.linspace(0.95, 2.05, 89), [1.25, 1.5, 1.75]]):
        for _ in range(40):
            b = rng.normal(size=3); b *= s/np.linalg.norm(b); v = rng.normal(size=3); v /= np.linalg.norm(v)
            ss = ssqrt(np.array([b@b, 2*b@v, 1.0, 0, 0]))
            phi = smul(hser(ss, s0, w), sinv(ss))
            T = np.array([smul(phi, np.array([b[i], v[i], 0, 0, 0])) for i in range(3)])
            for j in range(1, ORD): M[j] = max(M[j], math.factorial(j)*np.linalg.norm(T[:, j]))
    return M        # |D^j T| = sup_v |D^j T[v^j]| for symmetric multilinear forms (Banach)

def check_profile():
    M = DT_norms(); bnd = {1: 1.0, 2: 2.6, 3: 14.0, 4: 110.0}
    report(all(M[j] <= bnd[j] + 1e-9 for j in (1, 2, 3, 4)),
           "septic retraction (s0 = w = 1), exact jets: |DT| {:.3f} <= 1, |D2T| {:.3f} <= 2.6, |D3T| {:.2f} <= 14, |D4T| {:.1f} <= 110 (bounds used below, scale as s0^(1-j))".format(M[1], M[2], M[3], M[4]))
    return bnd

# ---------------------------------------------------------------- toy chain: kappa_4, kappa_5
def check_toy():
    t = TB.Toy(); n = 14; xx = t.x
    gmax = max(g for g in np.linspace(0.005, 3, 600) if t.lam(g) > 0)
    def kap(sites):
        m = {s: t.E(n, {s: xx}) for s in set(sites)}
        def Eb(blk):
            d = {}
            for i in blk: d[sites[i]] = d.get(sites[i], 1)*(xx - m[sites[i]])
            return t.E(n, d)
        def parts(lst):
            if not lst: yield []; return
            a = lst[0]
            for p in parts(lst[1:]):
                for i in range(len(p)): yield p[:i] + [[a] + p[i]] + p[i+1:]
                yield [[a]] + p
        tot = 0.0
        for p in parts(list(range(len(sites)))):
            if any(len(b) == 1 for b in p): continue
            val = (-1)**(len(p)-1)*math.factorial(len(p)-1)
            for b in p: val *= Eb(b)
            tot += val
        return tot
    k4 = [abs(kap((0, 1, 2, s))) for s in range(6, 14)]
    k5 = [abs(kap((0, 1, 2, 3, s))) for s in range(7, 14)]
    r4 = -np.diff(np.log(k4)).min(); r5 = -np.diff(np.log(k5)).min()
    report(min(r4, r5) >= gmax and abs(kap((0, 1, 2, 3, 4))) > 1e-7,
           f"toy chain: exact kappa_4, kappa_5 (kappa_5(x0..x4) = {kap((0,1,2,3,4)):.2e}) decay in the Steiner length at {r4:.3f}, {r5:.3f} per site >= full HS rate {gmax:.3f}")

# ---------------------------------------------------------------- Wilson constants
def wilson(bnd):
    c = dict(Dmax=42, S=379, N=18, Jmax=21, JS=42, JN=2); Mc = 4.424; LAM = 2/121; Soff = 94.5
    rho = np.sqrt(14220); s0 = w = 2*rho; rhoT = s0 + w
    D2, D3, D4 = bnd[2]/s0, bnd[3]/s0**2, bnd[4]/s0**3
    jf = TB.jfun; out = []
    for name, R, g in (("flat", 0.0345, 0.0177), ("twisted", 0.0345/np.sqrt(2), 0.0177/np.sqrt(np.sqrt(2)))):
        Cw = Soff if name == "flat" else Soff*np.sqrt(2); lam = LAM - Cw*(np.cosh(g)-1); budget = lam/2/np.exp(g)
        def consts(beta):
            t = np.sqrt(3)*rhoT/(R*np.sqrt(beta)); jj = jf(t + 0.5)
            c1 = np.sqrt(beta)*8*Mc*t*t/(R*(1-2*t)); c2 = 54*Mc*t/(R*R*(1-3*t))
            c3 = 384*Mc/(R**3*(1-4*t))/np.sqrt(beta); c4 = 24*5**4*Mc/(R**4*(1-5*t))/beta
            q = R/4; j1, j2, j3, j4 = jj/q/np.sqrt(beta), 2*jj/q**2/beta, 6*jj/q**3/beta**1.5, 24*jj/q**4/beta**2
            delta = 3*c['S']*c2 + 3*c['JS']*j2 + 3*c['N']*3*c1*D2 + 3*c['JN']*3*j1*D2 + 1/beta
            e3 = lambda a1, a2, a3: a3 + 9*a2*D2 + 3*a1*D3
            e4 = lambda a1, a2, a3, a4: a4 + 6*a3*D2 + 4*a2*D3 + 3*a2*D2*D2 + a1*D4
            c3e, j3e = e3(c1, c2, c3), e3(j1, j2, j3); c4e, j4e = e4(c1, c2, c3, c4), e4(j1, j2, j3, j4)
            tau3 = np.sqrt(3*c['S']*c3e*9*c['Dmax']*c['S']*c3e) + np.sqrt(3*c['JS']*j3e*9*c['Jmax']*c['JS']*j3e) + beta**-1.5
            tau4 = np.sqrt(27*c['Dmax']**2*c['S']*c4e*3*c['N']*c['Dmax']*c4e) + np.sqrt(27*c['Jmax']**2*c['JS']*j4e*3*2*c['Jmax']*j4e) + beta**-2
            return delta, tau3, tau4
        lo, hi = 20.0, 60.0
        for _ in range(200):
            mid = (lo+hi)/2
            if consts(10**mid)[0] <= budget: hi = mid
            else: lo = mid
        beta = 10**hi; delta, tau3, tau4 = consts(beta); lp = lam - np.exp(g)*delta
        out.append((name, hi, g, lp, tau3, tau4))
        print(f"   {name:8s} beta >= 10^{hi:.2f}: rate {g:.4f}, lambda' = {lp:.5f}, delta' = {delta:.2e}, tau3 = {tau3:.2e}, tau4 = {tau4:.2e}")
    report(all(o[3] > 0 for o in out), f"Wilson constants with the septic profile: full rate {out[0][2]:.4f} / {out[1][2]:.4f} for every fixed k at beta >= 10^{out[0][1]:.2f} / 10^{out[1][1]:.2f}; tau4 = {out[0][5]:.1e}")

if __name__ == "__main__":
    check_count()
    check_recursion_1d()
    check_domination()
    bnd = check_profile()
    check_toy()
    wilson(bnd)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
