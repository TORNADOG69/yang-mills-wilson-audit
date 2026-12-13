#!/usr/bin/env python3
"""Checker for Small-Field-Winding-Cluster-2026-12-13.md.

The note proves an abstract theorem: for a twisted Gaussian field whose infinite-line
covariance decays at rate m, perturbed by a small, local, rotation-invariant factor
that is analytic and bounded on a strip, the twist curvature of log Z decays at
rate m - delta for every delta > 0 once the perturbation is small enough, with
explicit constants, uniformly in the spatial volume.

This script checks the ingredients and tests the statement on a toy model where
everything is exact (a charged scalar on a ring, solved by transfer matrices).

  1. Tree counting identity used in the activity bound (Pruefer sequences).
  2. Method-of-images formula for the twisted ring covariance.
  3. Mayer + BKAR two-vertex identity, exact (series of Gaussian integrals).
  4. Cauchy derivative bound for the toy vertex function on real fields.
  5. The lifting argument: the twist dependence of the two-vertex activity with
     vertices half a ring apart is e^{-mn}, not e^{-mn/2}.
  6. Toy ring, exact: interacting curvature obeys the theorem's explicit bound,
     and the true rate shift is linear in eps (the theorem's delta is lossy).

Needs numpy and scipy. Runs in about a minute.
"""
import itertools, math, sys
import numpy as np
from collections import Counter
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.laguerre import laggauss
from numpy.polynomial.hermite import hermval
from scipy.special import ive

ok = True
def report(name, good, msg):
    global ok
    ok &= bool(good)
    print(("PASS " if good else "FAIL ") + name + ": " + msg)

# ---------------------------------------------------------------- 1. trees
for k in range(2, 9):
    tot = 0
    for seq in itertools.product(range(k), repeat=k - 2):
        c = Counter(seq)
        tot += math.prod(math.factorial(c[x] + 1) for x in range(k))
    exact = math.factorial(k - 2) * math.comb(3 * k - 3, k - 2)
    if tot != exact:
        report("tree identity", False, f"k={k}: {tot} != {exact}")
        break
else:
    report("tree identity", True,
           "sum over labeled trees of prod d_x! = (k-2)! C(3k-3,k-2) for k=2..8, "
           "so sum_T prod d_x!/(k-1)! <= 8^(k-1)")

# ---------------------------------------------------------------- toy model
kap, mu2 = 1.0, 0.5
m = math.acosh(1 + mu2 / (2 * kap))          # = log 2
g0 = 1 / (2 * kap * math.sinh(m))            # G(0), line covariance per component
def gline(t): return g0 * math.exp(-m * abs(t))
def R(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])

def ring_cov_direct(n, al):
    H = np.zeros((2 * n, 2 * n))
    for t in range(n):
        H[2*t:2*t+2, 2*t:2*t+2] += (2 * kap + mu2) * np.eye(2)
        s = (t + 1) % n
        B = -kap * (R(al) if s == 0 else np.eye(2))
        H[2*s:2*s+2, 2*t:2*t+2] += B
        H[2*t:2*t+2, 2*s:2*s+2] += B.T
    return np.linalg.inv(H)

def ring_cov_images(n, al, J=60):
    G = np.zeros((2 * n, 2 * n))
    for t in range(n):
        for s in range(n):
            G[2*t:2*t+2, 2*s:2*s+2] = sum(gline(t - s - j * n) * R(-j * al)
                                          for j in range(-J, J + 1))
    return G

# ---------------------------------------------------------------- 2. images
err = max(np.abs(ring_cov_direct(n, al) - ring_cov_images(n, al)).max()
          for n in (3, 5, 8) for al in (0.0, 0.37, 2.1))
report("images", err < 1e-13,
       f"twisted ring covariance = sum_j G_line(t-s-jn) R^-j, max err {err:.1e}")

# ---------------------------------------------------------------- 3. BKAR
EPS = 0.3; KMAX = 30
acoef = np.array([0.0] + [(-EPS) ** k / math.factorial(k) for k in range(1, KMAX)])
bcoef = -2 * np.arange(KMAX) * acoef     # grad f = phi * sum b_k e^{-k|phi|^2}

def gexp(C, D):
    M = np.eye(len(C)) + 2 * C @ D
    return np.linalg.det(M) ** -0.5, np.linalg.solve(M, C)

def Ef(Gxx): return sum(acoef[k] * gexp(Gxx, k * np.eye(2))[0] for k in range(1, KMAX))
def Eff(C):
    return sum(acoef[k] * acoef[l] * gexp(C, np.diag([k, k, l, l]))[0]
               for k in range(1, KMAX) for l in range(1, KMAX))
def Edd(C, Gxy):
    tot = 0.0
    for k in range(1, KMAX):
        for l in range(1, KMAX):
            z, Cm = gexp(C, np.diag([k, k, l, l]))
            tot += bcoef[k] * bcoef[l] * z * np.trace(Gxy.T @ Cm[0:2, 2:4])
    return tot

def acts(n, y, al, ns=24):
    G = ring_cov_images(n, al)
    Gxx, Gyy, Gxy = G[0:2, 0:2], G[2*y:2*y+2, 2*y:2*y+2], G[0:2, 2*y:2*y+2]
    sn, sw = leggauss(ns); sn = (sn + 1) / 2; sw = sw / 2
    Axy = sum(w * Edd(np.block([[Gxx, s * Gxy], [s * Gxy.T, Gyy]]), Gxy)
              for s, w in zip(sn, sw))
    return Ef(Gxx), Ef(Gyy), Axy, G

errs = []
for n, y, al in ((6, 3, 0.4), (6, 1, 0.4), (9, 4, 1.3), (5, 4, 0.9)):
    A1, A2, Axy, G = acts(n, y, al)
    full = 1 + A1 + A2 + Eff(np.block([[G[0:2,0:2], G[0:2,2*y:2*y+2]],
                                        [G[0:2,2*y:2*y+2].T, G[2*y:2*y+2,2*y:2*y+2]]]))
    errs.append(abs(full - (1 + A1 + A2 + A1 * A2 + Axy)))
report("Mayer+BKAR", max(errs) < 1e-14,
       f"E[(1+f_x)(1+f_y)] = 1 + A_x + A_y + A_x A_y + A_xy with A_xy the s-integral, "
       f"max err {max(errs):.1e}")

# ---------------------------------------------------------------- 4. Cauchy
# f = exp(-EPS e^{-|phi|^2}) - 1.  On the strip |Im phi_a| <= df, |e^{-phi.phi}| <= e^{2 df^2},
# so |f| <= eps_f := exp(EPS e^{2 df^2}) - 1, and Cauchy gives |d^d f| <= eps_f (d/df)^d.
dfw = 0.5
eps_f = math.exp(EPS * math.exp(2 * dfw ** 2)) - 1
def dpart(i, x, k):    # d^i/dx^i e^{-k x^2} = (-sqrt k)^i H_i(sqrt k x) e^{-k x^2}
    c = np.zeros(i + 1); c[i] = 1
    return (-math.sqrt(k)) ** i * hermval(math.sqrt(k) * x, c) * math.exp(-k * x * x)
worst = 0.0
rng = np.random.default_rng(3)
for _ in range(300):
    x, y = rng.normal(0, 1.2, 2)
    for i in range(5):
        for j in range(5 - i):
            d = i + j
            val = sum(acoef[k] * dpart(i, x, k) * dpart(j, y, k) for k in range(1, KMAX))
            bound = eps_f * ((d / dfw) ** d if d else 1.0)
            worst = max(worst, abs(val) / bound)
report("Cauchy bound", worst <= 1,
       f"|partial^d f| / (eps_f (d/delta_f)^d) <= {worst:.3f} over 300 real points, d <= 4")

# ---------------------------------------------------------------- 5. lifting
rows = []
for n in (6, 8, 10, 12, 14):
    h = 2e-3
    vals = [acts(n, n // 2, a)[2] for a in (-h, 0.0, h)]
    d2 = (vals[0] - 2 * vals[1] + vals[2]) / h ** 2
    rows.append((n, vals[1], d2))
r_half = [d2 * math.exp(m * n / 2) for n, _, d2 in rows]
r_full = [d2 * math.exp(m * n) for n, _, d2 in rows]
spread = max(abs(r_full[i + 1] / r_full[i] - 1) for i in (2, 3))
print("   n   A_xy(y=n/2)   d2_alpha A_xy   x e^{mn/2}    x e^{mn}")
for (n, a, d2), rh, rf in zip(rows, r_half, r_full):
    print(f"  {n:2d}  {a: .4e}   {d2: .4e}   {rh: .4e}  {rf: .6f}")
report("lifting", spread < 1e-3 and abs(r_half[-1]) < abs(r_half[0]) / 8,
       f"twist curvature of a two-vertex activity half a ring apart scales like e^(-mn) "
       f"(successive ratios at n>=10 agree to {spread:.1e}), not e^(-mn/2), as the lifting argument says")

# ---------------------------------------------------------------- 6. toy ring
def transfer(eps, ell, Q=150):
    x, w = laggauss(Q)
    s = 0.5 * x; r = np.sqrt(s)
    a = kap * np.outer(r, r)
    K = 2 * math.pi * ive(ell, a) * np.exp(-(kap / 2 + mu2 / 4) * (s[:, None] + s[None, :]) + a)
    V = eps * np.exp(-s)
    K = K * np.exp(-(V[:, None] + V[None, :]) / 2)
    wt = 0.25 * w * np.exp(x)
    q = np.sqrt(wt)
    return q[:, None] * K * q[None, :]

def eig(eps, lmax=8):
    return {l: np.linalg.eigvalsh(transfer(eps, l)) for l in range(lmax + 1)}

def curv(ev, n):
    lam0 = ev[0].max()
    tr = {l: np.sum((ev[l] / lam0) ** n) for l in ev}
    Z = tr[0] + 2 * sum(tr[l] for l in ev if l > 0)
    return -2 * sum(l * l * tr[l] for l in ev if l > 0) / Z

ev0 = eig(0.0)
rate0 = math.log(ev0[0].max() / ev0[1].max())
report("toy free rate", abs(rate0 - m) < 1e-10,
       f"free charged gap {rate0:.12f} = m = log 2 = {m:.12f}")

epss = [0.05, 0.1, 0.15, 0.2]
rates = []
for e in epss:
    ev = eig(e)
    rates.append(math.log(ev[0].max() / ev[1].max()))
slope = np.polyfit(epss, np.array(rates) - m, 2)
print("   eps    rate      rate - m")
for e, r in zip(epss, rates):
    print(f"  {e:.2f}  {r:.6f}  {r - m: .6f}")
report("toy rate shift", abs(slope[1]) > 0.05 and abs(slope[0]) < 0.5 * abs(slope[1]),
       f"true rate = m + ({slope[1]:.4f}) eps + ({slope[0]:.4f}) eps^2: linear, O(eps)")

# theorem bound on the toy: lattice = Z (no space), N = 2, |B| = 1, r = 0, q = 1, K = g0
def S1(d): u = math.exp(-d); return 1 + 2 * (u / (1 - u) + u / (1 - u) ** 2)
def theorem_bound(eps_f, delta, n, K=g0, mm=m, N=2, Bsz=1, r=0, q=1, df=dfw, S=S1):
    W = (Bsz * N) ** 2 * K * math.exp(2 * mm * r)
    lam = 8 * math.e ** 2 * W * S(delta) * eps_f / df ** 2
    u = math.exp(-(mm - delta) * n)
    if math.e * lam > 0.5 or u > 0.5 or math.exp(-mm * n) > 0.5 or n <= 2 * r:
        return None
    B0 = eps_f * math.e / (1 - math.e * lam)
    if B0 > 0.5:
        return None
    ks = np.arange(1, 400)
    geo = eps_f * np.exp(ks) * lam ** (ks - 1.0)
    s1 = np.sum(ks ** 2 * (ks + 1) ** 2 * geo)
    s2 = np.sum(ks ** 4 * (ks + 3.0) ** 4 * geo)
    c1 = (Bsz * N) ** 2 * K * math.exp(2 * mm * r) / df ** 2
    B1 = 4 * math.e ** 2 * c1 * q * u * s1
    B2 = (12 * math.e ** 2 * c1 * q * q * u * s1
          + 14 * (1 + 2 / mm) * math.e ** 4 * c1 ** 2 * q * q * u * s2)
    return n * (B2 + 4 * B1 ** 2)

delta = 0.35
eps_small = 2e-7
ef_small = math.exp(eps_small * math.exp(2 * dfw ** 2)) - 1
evs = eig(eps_small)
worst = 0.0; shown = []
for n in range(4, 41, 4):
    cint = curv(evs, n) - curv(ev0, n)
    bd = theorem_bound(ef_small, delta, n)
    if bd is None:
        report("toy theorem bound", False, f"hypotheses fail at n={n}")
        break
    worst = max(worst, abs(cint) / bd)
    shown.append((n, cint, bd))
else:
    print("   n   C_int (exact)    theorem bound")
    for n, c, b in shown[::3]:
        print(f"  {n:2d}  {c: .4e}    {b:.4e}")
    report("toy theorem bound", worst <= 1,
           f"eps = {eps_small:g}, delta = {delta}: |C_int| / bound <= {worst:.1e} for n = 4..40")

# interacting curvature at moderate eps tracks the shifted rate, not m - delta
ev = eig(0.1)
ns = np.arange(500, 601)
ci = np.array([curv(ev, n) - curv(ev0, n) for n in ns])
fit = np.polyfit(ns, np.log(np.abs(ci)), 1)
report("toy C_int rate", abs(-fit[0] - rates[1]) < 1e-6,
       f"eps = 0.1: |C_int(n)| decays at {-fit[0]:.8f} for n = 500..600, exact charged gap "
       f"{rates[1]:.8f}; the theorem only needs rate m - delta with delta >> |shift|")

print("All checks passed." if ok else "SOME CHECKS FAILED.")
sys.exit(0 if ok else 1)
