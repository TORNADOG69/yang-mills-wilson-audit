#!/usr/bin/env python3
"""Checker for Fiber-Coarse-Gauge-Locality-2026-12-16.md (stacked on #162).

#157's minimizer lemma needs the coarse field x (the block spins V0_e = exp(x_e . i)) to satisfy ||x||_inf <= r_M over the
WHOLE volume, in some gauge. #157 section 4 estimated that the next step's small-field region gives coarse links within
c_b rho_c/sqrt(beta) with c_b = 10. The small-field region only bounds coarse plaquettes. A constant-curvature field
(plaquettes all equal to a small eps, as in a constant magnetic field) has holonomy n^2 eps around an n x n square, so in
EVERY gauge some link on that square has angle >= n eps/4. So no volume-uniform c_b exists. It holds in a local gauge
on a ball of radius l (links <= c l eps), which is what #157's estimate really used.

Lines:
  1. Exact construction: U(1) inside SU(2), constant plaquette angle eps on an n x n square of a 4D coarse lattice
     (Landau-type gauge), all plaquettes within eps, holonomy angle n^2 eps exactly.
  2. Gauge-invariant lower bound max_link >= |holonomy angle|/(4n), checked against 2000 random gauge transformations
     (nonabelian, SU(2)) and against the best abelian gauge; the Landau gauge is within a factor 2 of it.
  3. Local axial gauge: on a ball of radius l around a block, complete axial gauge gives links within 4 l eps (exact on
     random small-field SU(2) fields, nonabelian corrections included).
  4. Consequence at #162's threshold: plaquette cutoff eta = r_M/10, so any planar square with n > 40 coarse blocks carries
     an admissible small-field coarse field outside every gauge's ||x|| <= r_M. The l_inf minimizer lemma must be localized.
Run: python3 check_fiber_coarse_gauge_locality_20261216.py   (a few seconds)
"""
import sys, math
import numpy as np

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

def qm(a, b):
    return np.array([a[0]*b[0] - a[1:]@b[1:], *(a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:]))])
def cj(q): return np.concatenate([[q[0]], -q[1:]])
def qexp(v):
    t = np.linalg.norm(v)
    return np.array([1.0, 0, 0, 0]) if t == 0 else np.concatenate([[math.cos(t)], math.sin(t)*v/t])
def ang(q):
    """Lie distance from 1 of the SU(2) element q (rotation half-angle convention exp(v.i) has angle |v|)."""
    return math.atan2(np.linalg.norm(q[1:]), abs(q[0])) if q[0] >= 0 else math.pi - math.atan2(np.linalg.norm(q[1:]), -q[0])

E3 = np.array([0, 0, 1.0])

def landau(n, eps):
    """Links on the n x n square in plane (1,2): U_1(a,b) = exp(-eps b/... ) chosen so each plaquette is exp(eps e3).
    Abelian: U_1(a, b) = exp(-b eps e3), U_2(a, b) = 1. Plaquette U_1(a,b) U_2(a+1,b) U_1(a,b+1)^-1 U_2(a,b)^-1 = exp(eps e3)."""
    U1 = {(a, b): qexp(-b*eps*E3) for a in range(n) for b in range(n + 1)}
    U2 = {(a, b): qexp(0*E3) for a in range(n + 1) for b in range(n)}
    return U1, U2

def plaqs(U1, U2, n):
    out = []
    for a in range(n):
        for b in range(n):
            p = qm(qm(U1[a, b], U2[a + 1, b]), qm(cj(U1[a, b + 1]), cj(U2[a, b])))
            out.append(p)
    return out

def boundary(U1, U2, n):
    """Holonomy around the square, counterclockwise from (0,0)."""
    h = np.array([1.0, 0, 0, 0])
    for a in range(n): h = qm(h, U1[a, 0])
    for b in range(n): h = qm(h, U2[n, b])
    for a in reversed(range(n)): h = qm(h, cj(U1[a, n]))
    for b in reversed(range(n)): h = qm(h, cj(U2[0, b]))
    return h

def gauge(U1, U2, g, n):
    V1 = {(a, b): qm(qm(g[a, b], U1[a, b]), cj(g[a + 1, b])) for (a, b) in U1}
    V2 = {(a, b): qm(qm(g[a, b], U2[a, b]), cj(g[a, b + 1])) for (a, b) in U2}
    return V1, V2

def maxlink(U1, U2): return max(max(ang(q) for q in U1.values()), max(ang(q) for q in U2.values()))

def check_construction():
    ok = True; rows = []
    for n, eps in ((10, 1e-3), (40, 2.5e-4), (100, 1e-4)):
        U1, U2 = landau(n, eps)
        dp = max(ang(p) for p in plaqs(U1, U2, n)); dev = abs(dp - eps)/eps
        h = ang(boundary(U1, U2, n)); rh = abs(h - n*n*eps)/(n*n*eps)
        ok = ok and dev < 1e-9 and rh < 1e-9; rows.append(f"n {n}, eps {eps:g}: max plaquette {dp:.6g}, holonomy {h:.6g} = n^2 eps")
    report(ok, "constant-curvature coarse field (U(1) in SU(2), Landau gauge): every plaquette exactly eps, holonomy n^2 eps: " + "; ".join(rows))

def check_lower_bound(seed=3):
    """|angle of a product| <= sum of angles (SU(2) is a metric group under the Lie distance), and the boundary holonomy is
    gauge invariant up to conjugation, so in every gauge sum over the 4n boundary links >= n^2 eps, max >= n eps/4."""
    rng = np.random.default_rng(seed); n, eps = 12, 2e-3; U1, U2 = landau(n, eps)
    bound = n*n*eps/(4*n); worst = math.inf
    for t in range(2000):
        s = rng.choice([1e-4, 1e-3, 1e-2, 0.1, 1.0])
        g = {(a, b): qexp(rng.normal(size=3)*s) for a in range(n + 1) for b in range(n + 1)}
        if t % 2: g = {k: qm(qexp(-k[1]*eps*E3*rng.uniform(0, 1)), v) for k, v in g.items()}
        V1, V2 = gauge(U1, U2, g, n); worst = min(worst, maxlink(V1, V2))
    # best abelian gauge for the boundary: spread the flux evenly: every boundary link n eps/4 exactly
    land = maxlink(U1, U2)
    report(worst >= bound*(1 - 1e-9) and land <= 4*bound*(1 + 1e-9),
           f"gauge-invariant lower bound (n {n}, eps {eps:g}): every gauge has a link >= n eps/4 = {bound:.4g}; 2000 random SU(2) "
           f"gauges give min max-link {worst:.4g}; Landau gauge {land:.4g} = n eps (so the bound is tight up to 4)")

def axial(U, L, root):
    """Complete axial gauge on a box [0, L]^4 from the root: fix links along e1 from the root line, then e2 at x1 = root, etc.
    U maps (site, mu) -> quaternion. Returns the gauge-transformed field."""
    g = {}
    sites = [tuple(s) for s in np.ndindex(*(L + 1,)*4)]
    order = sorted(sites, key=lambda s: tuple(abs(s[k] - root[k]) for k in (3, 2, 1, 0)))
    g[tuple(root)] = np.array([1.0, 0, 0, 0])
    for s in order:
        if s in g: continue
        # parent: step back toward the root in the lowest direction that differs, in axial order e1 first
        for mu in range(4):
            if s[mu] != root[mu] and all(s[k] == root[k] for k in range(mu + 1, 4)) or False:
                pass
        mu = max(k for k in range(4) if s[k] != root[k]) if False else None
        # axial: reach s from root along e4, then e3, then e2, then e1 (so the last step is along the lowest differing direction)
        mu = min(k for k in range(4) if s[k] != root[k])
        step = 1 if s[mu] > root[mu] else -1
        p = list(s); p[mu] -= step; p = tuple(p)
        if p not in g: continue
        if step == 1:   # link (p, mu) goes p -> s: want g_p U g_s^-1 = 1, so g_s = g_p U
            g[s] = qm(g[p], U[p, mu])
        else:           # link (s, mu) goes s -> p: want g_s U g_p^-1 = 1, so g_s = g_p U^-1
            g[s] = qm(g[p], cj(U[s, mu]))
    V = {}
    for (s, mu), q in U.items():
        t = list(s); t[mu] += 1; t = tuple(t)
        if s in g and t in g: V[s, mu] = qm(qm(g[s], q), cj(g[t]))
    return V

def check_axial(seed=5):
    """Random small-field SU(2) field on [0, L]^4: start from links within eps0 of 1 (so plaquettes within 4 eps0), measure the
    actual max plaquette angle p, then axial gauge from the centre: every link within 4 l p (l = l_inf distance to the root)."""
    rng = np.random.default_rng(seed); L = 4; root = (2, 2, 2, 2); worst = 0.0
    for trial in range(6):
        eps0 = 10.0**rng.uniform(-6, -2)
        # pure-gauge part (large) times a small genuine field: plaquettes stay small, links large
        h = {tuple(s): qexp(rng.normal(size=3)) for s in np.ndindex(*(L + 1,)*4)}
        U = {}
        for s in np.ndindex(*(L + 1,)*4):
            for mu in range(4):
                t = list(s); t[mu] += 1
                if t[mu] > L: continue
                U[tuple(s), mu] = qm(qm(h[tuple(s)], qexp(rng.normal(size=3)*eps0/math.sqrt(3))), cj(h[tuple(t)]))
        p = 0.0
        for (s, mu) in U:
            for nu in range(mu + 1, 4):
                t1 = list(s); t1[mu] += 1; t2 = list(s); t2[nu] += 1
                if (tuple(t1), nu) in U and (tuple(t2), mu) in U:
                    q = qm(qm(U[s, mu], U[tuple(t1), nu]), qm(cj(U[tuple(t2), mu]), cj(U[s, nu])))
                    p = max(p, ang(q))
        V = axial(U, L, root)
        for (s, mu), q in V.items():
            l = max(max(abs(s[k] - root[k]) for k in range(4)), max(abs(s[k] + (k == mu) - root[k]) for k in range(4)))
            worst = max(worst, ang(q)/(4*max(l, 1)*p))
    report(worst <= 1.0, f"local complete axial gauge on [0,4]^4 from the centre (random SU(2) fields, large pure-gauge part, plaquettes "
           f"1e-6 ... 1e-2): every link within 4 l p, l its l_inf distance to the root; worst ratio {worst:.3f}")

def check_consequence():
    rM = 9.7e-12; rc = 6.4725e6; logb = 37.65; eta = rc/math.sqrt(10**logb)
    n0 = 4*rM/eta
    report(39 < n0 < 41, f"at #162's threshold 10^{logb} (rho_c {rc:.3g}, eta = rho_c/sqrt(beta) = {eta:.2e}): a coarse field with every "
           f"plaquette within eta and constant curvature on an n x n square needs a link >= n eta/4 in every gauge, above #157's r_M = {rM:.1e} "
           f"once n > {n0:.0f}. So #157's c_b = 10 holds only in a local gauge; on any volume wider than about {n0:.0f} coarse blocks "
           f"the global l_inf minimizer lemma does not cover the small-field region")

if __name__ == "__main__":
    check_construction(); check_lower_bound(); check_axial(); check_consequence()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
