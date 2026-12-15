#!/usr/bin/env python3
"""Checks for OpenAI-Polyakov-Transfer-2026-12-15.md.

1. The two Lie-algebra identities behind OpenAI's Prop 2.2 (2D O(3)):
   B = log(e^X e^(Y-X) e^(-Y)) = [X,Y]/2 + O(3), and the mixed fourth
   derivative of B in the generator pattern (a,b,a,b) vanishes.
2. The abelian (spin-wave) twist cost of a 2D square annulus N..2N does
   NOT go to zero: the lattice capacity tends to a constant. So the 1/log N
   decay in their Prop 3.1 must come from [a,b]=c, as the paper says.
3. The RG window: an a priori mixing length exp(c*beta) can be carried to
   the continuum by an L^-d-contracting RG only if c < 2*c0, c0 the true
   exponent. Values for 2D O(3) (their numbers) and 4D SU(2).
Needs numpy, scipy, mpmath. Runs in a few seconds.
"""
import math, sys
import numpy as np
import mpmath as mp
import scipy.sparse as sp
import scipy.sparse.linalg as spla

ok = True
def report(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + extra if extra else ""))

# ---------- 1. BCH identities -------------------------------------------
mp.mp.dps = 50
def gen(i):
    m = mp.zeros(3, 3)
    j, k = (i + 1) % 3, (i + 2) % 3
    m[k, j], m[j, k] = 1, -1          # cross product with e_i
    return m
a, b, c = gen(0), gen(1), gen(2)
report("[a,b]=c", mp.norm(a*b - b*a - c) < mp.mpf(10)**-40)

def B(X, Y):
    return mp.logm(mp.expm(X) * mp.expm(Y - X) * mp.expm(-Y))

rng = np.random.default_rng(1)
X = sum(mp.mpf(float(v)) * g for v, g in zip(rng.normal(size=3), (a, b, c)))
Y = sum(mp.mpf(float(v)) * g for v, g in zip(rng.normal(size=3), (a, b, c)))
h = mp.mpf(10)**-6
err = mp.norm(B(h*X, h*Y) - h*h*(X*Y - Y*X)/2) / h**2
report("B = [X,Y]/2 + O(3)", err < mp.mpf(10)**-5, "rel err %.1e" % float(err))

# mixed 4th derivative of B at 0 for F_x = s1 f1 a + s2 f2 b + s3 f3 a + s4 f4 b,
# F_y likewise with g's; extracted by a 4-fold central difference in mpmath.
f = [mp.mpf(float(v)) for v in rng.normal(size=4)]
g = [mp.mpf(float(v)) for v in rng.normal(size=4)]
def mixed4(pattern, step=mp.mpf(10)**-8):
    tot = mp.zeros(3, 3)
    for e in range(16):
        sg = [1 if (e >> r) & 1 else -1 for r in range(4)]
        Fx = sum(sg[r]*step*f[r]*pattern[r] for r in range(4))
        Fy = sum(sg[r]*step*g[r]*pattern[r] for r in range(4))
        tot += (sg[0]*sg[1]*sg[2]*sg[3]) * B(Fx, Fy)
    return tot / (16 * step**4)
m_abab = mp.norm(mixed4((a, b, a, b)))
m_abac = mp.norm(mixed4((a, b, a, c)))
report("D1234 B = 0 for pattern (a,b,a,b)", m_abab < mp.mpf(10)**-10,
       "|D|=%.1e vs (a,b,a,c) control %.2e" % (float(m_abab), float(m_abac)))
report("control pattern (a,b,a,c) nonzero", m_abac > mp.mpf(10)**-6)

# ---------- 2. abelian annulus capacity ----------------------------------
def capacity(N):
    """min sum_edges (u_y-u_x)^2 on the square annulus N<=|x|_inf<=2N with
    u=1 on the inner layer, u=0 on the outer layer (discrete harmonic)."""
    R = 2*N
    idx = {}
    pts = [(x, y) for x in range(-R, R+1) for y in range(-R, R+1)
           if N <= max(abs(x), abs(y)) <= R]
    inner = lambda p: max(abs(p[0]), abs(p[1])) == N
    outer = lambda p: max(abs(p[0]), abs(p[1])) == R
    free = [p for p in pts if not inner(p) and not outer(p)]
    for i, p in enumerate(free): idx[p] = i
    n = len(free)
    rows, cols, vals = [], [], []
    rhs = np.zeros(n)
    for p in free:
        i = idx[p]
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            q = (p[0]+d[0], p[1]+d[1])
            if max(abs(q[0]), abs(q[1])) < N or max(abs(q[0]), abs(q[1])) > R:
                continue
            rows.append(i); cols.append(i); vals.append(1.0)
            if q in idx:
                rows.append(i); cols.append(idx[q]); vals.append(-1.0)
            elif inner(q):
                rhs[i] += 1.0
    A = sp.csr_matrix((vals, (rows, cols)), shape=(n, n))
    u = spla.spsolve(A, rhs)
    full = dict((p, u[idx[p]]) for p in free)
    for p in pts:
        if inner(p): full[p] = 1.0
        if outer(p): full[p] = 0.0
    E = 0.0
    for p in pts:
        for d in ((1,0),(0,1)):
            q = (p[0]+d[0], p[1]+d[1])
            if q in full and not (inner(p) and inner(q)) and not (outer(p) and outer(q)):
                E += (full[q]-full[p])**2
    return E
caps = [(N, capacity(N)) for N in (8, 16, 32, 64)]
print("   abelian annulus capacity:", ", ".join("N=%d %.4f" % t for t in caps))
report("abelian twist cost stays O(1) (no 1/log N decay)",
       abs(caps[-1][1] - caps[-2][1]) < 0.02*caps[-1][1] and caps[-1][1] > 5,
       "continuum value of a round annulus 2pi/log2 = %.4f" % (2*math.pi/math.log(2)))

# ---------- 3. RG window -------------------------------------------------
# lattice correlation length xi(beta) ~ exp(c0 beta); at depth K the bare
# coupling is beta_K with c0*beta_K = K log L + const, and a_K = L^-K.
# A priori length exp(c beta): a_K X(beta_K) = L^{K(c/c0 - 1)}; the RG
# error in a box of side M is ~ M^d L^{-(d-u)K}; both fit iff c < 2 c0.
c0_O3 = 2*math.pi
c_O3 = 4*math.pi                       # their preliminary exponent is 4pi - eta
report("O(3): paper's 4pi-eta sits just inside 2*c0", c_O3 <= 2*c0_O3 + 1e-12,
       "a_K X(beta_K) = L^{(1 - eta/2pi)K} as in their Sec 1.4")
b0 = 11*2/(3*16*math.pi**2)            # SU(2) one loop, beta = 4/g^2
c0_SU2 = 1/(2*b0) / 4                  # xi ~ exp(1/(2 b0 g^2)) = exp(beta/(8 b0))
report("SU(2) 4D: c0 = 3 pi^2/11", abs(c0_SU2 - 3*math.pi**2/11) < 1e-12,
       "c0 = %.4f, a priori window c < %.4f" % (c0_SU2, 2*c0_SU2))
print("   our one-step constants need beta >= 1e40; no a priori all-beta bound exists here")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
