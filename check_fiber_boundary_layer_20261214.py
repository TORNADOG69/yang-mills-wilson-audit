#!/usr/bin/env python3
"""Boundary layer: two-body decoupling of separated bad (large-field) components through the good region.

Run:  python3 -W error::RuntimeWarning check_fiber_boundary_layer_20261214.py   (~10 s, numpy)

Checks
 1. Width-1 corridor (exact enumeration on the 8^4 lattice, 2^4 blocks): every term of the fiber potential
    (plaquette with its pivot dependency sets) has all its fiber links within block sup-distance 1, so with a
    corridor of width 1 no term touches both a bad block and a good block.
 2. Lemma W with the sup-distance weight: on Dirichlet boxes of the real kernel, the Hermitian part of
    psi K psi^-1, psi = e^{gamma dist_sup(x, B)}, stays >= 2/121 - 94.5 (cosh gamma - 1).
 3. Theorem BL on the exact toy chain: bad sites restricted to the large-field window, corridor sites small
    field; |log Z(b,b) - log Z(b,g) - log Z(g,b) + log Z(g,g)| <= 4 rho^2 c^2 e^{-gamma(n-4)}/lambda'(gamma).
 4. Constants for the Wilson fiber: sup-weight gamma, and the separation d* beyond which the two-body
    interaction of two bad components is below e^{-1}, per corridor block.
"""
import itertools, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G
import check_wilson_integer_flat_kernel_20261213 as K80

LAM = 2/121
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

def blk(lat, l): return tuple(c//2 for c in lat.sites[l//4])
def bdist(a, b, nb):
    return max(min((a[i]-b[i]) % nb, (b[i]-a[i]) % nb) for i in range(4))

def check_range():
    lat = G.Lat(8, 0.0); nb = 4
    fib = set(lat.fiber)
    dep = {}
    for e, p in lat.pivot.items():
        s = set()
        for pa in lat.paths[e]:
            s |= {l for l, _ in pa if l in fib}
        dep[p] = s
    worst = 0
    for pl in lat.plaq:
        links = set()
        for l, _ in pl:
            if l in fib: links.add(l)
            elif l in dep: links |= dep[l]
        bl = [blk(lat, l) for l in links]
        for a in bl:
            for b in bl: worst = max(worst, bdist(a, b, nb))
    # pivot Jacobian terms: the dependency set of each pivot
    for p, s in dep.items():
        bl = [blk(lat, l) for l in s]
        for a in bl:
            for b in bl: worst = max(worst, bdist(a, b, nb))
    report(worst <= 1, f"every plaquette (with pivot dependency sets) and every pivot Jacobian spans block sup-distance <= {worst}")

KK = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
def check_sup_weight():
    S_off = np.sum([np.abs(A) for d, A in KK.items() if d != (0, 0, 0, 0)], axis=0).sum(1).max()
    worst = 1e9
    rng = np.random.default_rng(5)
    for shape in ((5, 3, 1, 1), (4, 4, 2, 1), (3, 3, 3, 1)):
        sites = list(itertools.product(*[range(n) for n in shape])); idx = {s: i for i, s in enumerate(sites)}
        M = np.zeros((45*len(sites),)*2)
        for s in sites:
            for d, Kd in KK.items():
                y = tuple(s[i]+d[i] for i in range(4))
                if y in idx: M[idx[y]*45:idx[y]*45+45, idx[s]*45:idx[s]*45+45] = Kd
        for trial in range(3):
            Bset = [sites[i] for i in rng.choice(len(sites), 2, replace=False)]
            f = np.array([min(max(abs(s[i]-b[i]) for i in range(4)) for b in Bset) for s in sites], float)
            for g in (0.0177, 0.1, 0.3):
                psi = np.repeat(np.exp(g*f), 45)
                Z = M*psi[:, None]/psi[None, :]
                lm = np.linalg.eigvalsh((Z+Z.T)/2).min()
                worst = min(worst, lm - (LAM - S_off*(np.cosh(g)-1)))
    report(abs(S_off-94.5) < 1e-9 and worst >= -1e-12, f"off-diagonal Schur sum {S_off}; Hermitian part with the sup-distance weight >= 2/121 - 94.5(cosh g - 1), min margin {worst:.4f}")
    return S_off

class Toy:
    def __init__(s, m0=0.6, k=2.0, eps=0.15, eps2=0.05, rho=1.0, X=3.0, ngrid=1200):
        s.m0, s.k, s.eps, s.eps2, s.rho = m0, k, eps, eps2, rho
        s.x = np.linspace(-X, X, ngrid); h = s.x[1]-s.x[0]
        s.w = np.exp(-m0*s.x**2/2 - eps*np.cos(s.x))*h
        dx = s.x[:, None]-s.x[None, :]; s.T = np.exp(-k*dx**2/2 - eps2*np.cos(dx))
        s.SF = (np.abs(s.x) <= rho).astype(float); s.LF = 1 - s.SF
    def lam(s, g): return s.m0 - 2*s.k*(np.cosh(g)-1) - abs(s.eps) - 2*abs(s.eps2)*(1+np.exp(g))
    def logZ(s, masks):
        v = s.w*masks[0]; sc = 0.0
        for m in masks[1:]:
            v = s.w*m*(s.T @ v); mx = v.max(); v /= mx; sc += np.log(mx)
        return np.log(v.sum()) + sc

def check_toy():
    t = Toy(); ok = True; lines = []
    gs = np.linspace(0.01, 3, 600); lams = np.array([t.lam(g) for g in gs]); gs, lams = gs[lams > 0], lams[lams > 0]
    c = t.k + abs(t.eps2)                       # |d_corridor d_good W|
    for n in (5, 6, 8, 10, 12, 16):
        def masks(s1, s2):
            m = [t.SF]*(n+1)
            m = list(m); m[0] = t.LF if s1 else t.SF; m[n] = t.LF if s2 else t.SF
            return m
        Lbb, Lbg, Lgb, Lgg = t.logZ(masks(1, 1)), t.logZ(masks(1, 0)), t.logZ(masks(0, 1)), t.logZ(masks(0, 0))
        mix = Lbb - Lbg - Lgb + Lgg
        bnd = 4*t.rho**2*c**2*np.min(np.exp(-gs*(n-4))/lams)
        ok &= abs(mix) <= bnd; lines.append(f"n={n}: {abs(mix):.2e} <= {bnd:.2e}")
    report(ok, "Theorem BL on the toy (bad end sites in the large-field window, all else small field): " + "; ".join(lines))
    # the bad/good change itself is O(1) (so the test is not trivial)
    n = 6; m = [t.SF]*(n+1); m2 = list(m); m2[0] = t.LF
    report(abs(t.logZ(m2) - t.logZ(m)) > 0.5, f"one bad site changes log Z by {t.logZ(m2)-t.logZ(m):.3f} (O(1)), the two-body term is tiny")

def check_constants(S_off):
    # gamma with lambda_gamma = 0.00173 (same as #117's flat value) for the sup weight
    lam_t = 0.00173
    g = np.arccosh(1 + (LAM - lam_t)/S_off); lamp = lam_t/2
    rho = np.sqrt(14220); c = 176*(1+1e-6)
    pref = 4*rho**2*c**2*45/lamp                 # times sqrt(|C1||C2|), C in blocks
    dstar = np.log(pref*np.e)/g + 2
    print(f"   sup-weight gamma = {g:.4f}, lambda' = {lamp:.5f}, prefactor 4 rho^2 c^2 45/lambda' = {pref:.3e}; two-body term <= e^-1 sqrt(|C1||C2|) once d >= {dstar:.0f} blocks")
    report(g > 0.017 and dstar < 2000, f"constants: rate {g:.4f} per block, explicit separation d* = {dstar:.0f} blocks (+ log sqrt(|C1||C2|)/gamma)")

if __name__ == "__main__":
    check_range()
    S_off = check_sup_weight()
    check_toy()
    check_constants(S_off)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
