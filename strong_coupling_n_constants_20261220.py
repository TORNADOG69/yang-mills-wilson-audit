#!/usr/bin/env python3
"""Constants for (N), see N.md.  Usage: python3 n_constants.py [--skip-finite] [--mc]
Part 0  finite check (Lemma N2): Gamma-sets with <= 8 plaquettes through a spatial plaquette are the 4 unit cubes
        (runs gamma_sets.py, ~15 s).  --mc adds a Monte Carlo sanity check of the cube character integral.
Part 1  CE constants, recomputed exactly as in strong_coupling_ce_constants_20261220.py Part 1 (zeta, a, R, K_s).
Part 2  exact cube term T(beta); envelopes; beta_N for cross-section girth g' = 3 (any torus) and g' = 4 (all sides >= 4).
Part 3  final beta range for Theorem SC: min(beta_0 of (R) from CE.md, beta_N).
"""
import sys, os, math, runpy
import mpmath as mp
mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- Part 0 ----------------
if '--skip-finite' not in sys.argv:
    sys_argv = sys.argv; sys.argv = ['check_strong_coupling_gamma_sets_20261220.py', '8']
    runpy.run_path(os.path.join(HERE, 'check_strong_coupling_gamma_sets_20261220.py'), run_name='__main__'); sys.argv = sys_argv
if '--mc' in sys.argv:
    import numpy as np
    rng = np.random.default_rng(1)
    def haar(n):
        q = rng.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1, keepdims=True)
        a = q[:, 0] + 1j * q[:, 3]; b = q[:, 2] + 1j * q[:, 1]
        M = np.empty((n, 2, 2), complex); M[:, 0, 0] = a; M[:, 0, 1] = -np.conj(b); M[:, 1, 0] = b; M[:, 1, 1] = np.conj(a)
        return M
    n = 400000
    a_ = [haar(n) for _ in range(4)]; b_ = [haar(n) for _ in range(4)]; v_ = [haar(n) for _ in range(4)]
    inv = lambda M: np.conj(np.swapaxes(M, 1, 2))
    mm = lambda *Ms: __import__('functools').reduce(lambda X, Y: X @ Y, Ms)
    def chi(U, j):  # character from trace: chi_1/2 = t, chi_1 = t^2 - 1
        t = np.trace(U, axis1=1, axis2=2).real
        return t if j == 0.5 else t * t - 1
    faces = [mm(*a_)] + [mm(inv(a_[i]), v_[i], b_[i], inv(v_[(i + 1) % 4])) for i in range(4)] + [mm(*b_)]
    for js in ([0.5] * 6, [1] * 6, [0.5] * 5 + [1]):
        prod = np.ones(n)
        for F, j in zip(faces, js): prod = prod * chi(F, j)
        exact = (1 / 2**4 if js == [0.5] * 6 else (1 / 3**4 if js == [1] * 6 else 0))
        print(f"[Part 0b MC] cube integral js={js[0]},..,{js[-1]}: {prod.mean():.5f} +- {prod.std()/math.sqrt(n):.5f}   (claimed {exact:.5f})")

# ---------------- Part 1: CE constants (same code path as ce_constants.py) ----------------
D = 20
def Tn(n): return mp.binomial(D * n, n - 1) / n
zc = mp.mpf(D - 1)**(D - 1) / mp.mpf(D)**D
def Tgf(z):
    t = mp.mpf(0)
    for _ in range(20000):
        t2 = z * (1 + t)**D
        if abs(t2 - t) < mp.mpf(10)**(-35): break
        t = t2
    return t2
def Phi0(z): return Tgf(z) - sum(Tn(n) * z**n for n in range(1, 6))
def u_gamma(beta):
    I1 = mp.besseli(1, beta)
    return mp.besseli(2, beta) / I1, mp.nsum(lambda n: n**2 * mp.besseli(n, beta) / I1, [2, mp.inf])
best = None
for k in range(1, 400):
    z = zc * k / 400; a = (12 + mp.mpf(1) / 3) * Phi0(z); val = mp.log(z) - a
    if best is None or val > best[0]: best = (val, z, a)
_, zeta, a = best
beta_cap = mp.mpf('1e-3'); u_c, g_c = u_gamma(beta_cap)
s = zeta * mp.e**(-a); R = (s - g_c) / (1 + g_c - u_c + s * u_c)
K_s = 22 * Phi0(zeta)
C9 = K_s / R**2                                   # Lemma 9 constant R^{-2} K_s
print(f"[Part 1] zeta={mp.nstr(zeta,6)} a={mp.nstr(a,6)} R={mp.nstr(R,6)} K_s={mp.nstr(K_s,6)} R^-2 K_s={mp.nstr(C9,6)}"
      f"  e^-tau = gamma * {mp.nstr(mp.e**a/zeta,6)}")

# ---------------- Part 2 ----------------
def T_exact(beta):        # d_A d_B log(1 + w_Q) at 0, w_Q = sum_j b_j(l_A) b_j(l_B) a_j^4   (Lemma N3)
    I1 = mp.besseli(1, beta); A = lambda n: mp.besseli(n, beta) / I1      # a_j with n = d_j = 2j+1; A(1) = 1
    u = A(2); W = WA = WAB = mp.mpf(0)
    for n in range(2, 40):
        bp = (( (n - 1) * A(n - 1) + (n + 1) * A(n + 1)) / 2) - u * n * A(n)   # b_j'(0)
        W += (n * A(n))**2 * A(n)**4; WA += bp * n * A(n) * A(n)**4; WAB += bp**2 * A(n)**4
    return (WAB * (1 + W) - WA**2) / (1 + W)**2, u
for b in ('1e-3', '1e-6'):
    T, u = T_exact(mp.mpf(b)); print(f"[Part 2] exact cube term at beta={b}: T/u^4 = {mp.nstr(T/u**4, 12)}  (-> 1/4)")

def env(beta):            # PROVED elementary envelopes (N.md, Lemma N4)
    e2 = mp.e**(beta**2 / 4)
    ub = e2 * beta / 4; ul = beta / (4 * e2)
    gb = e2 * mp.nsum(lambda n: n**2 * (beta / 2)**(n - 1) / mp.factorial(n), [2, mp.inf])
    eb = gb * mp.e**a / zeta                         # upper bound on e^{-tau}
    return ub, ul, gb, eb
def shell(d): return 1 if d == 0 else 4 * d * d + 2   # #{y : d(x,y) = d} on any torus <= #Z^3 shell
def ssum(eb, nfun, d0):
    tot = mp.mpf(0)
    for d in range(d0, 300): tot += shell(d) * eb**nfun(d)
    return tot * (1 + mp.mpf(10)**-6)                # tail d >= 300 is < 1e-6 relative (n >= 1.5 d, eb < 1e-2)
def n1(gp): return lambda d: max(7, math.ceil(gp * (d + 3) / 2) - 2)   # C_inf(1), all non-cube clusters
def n0(gp): return lambda d: max(7, math.ceil(gp * (d + 2) / 2) - 2)   # C_inf(0), x != y, non-cube clusters
def margins(beta, gp):
    ub, ul, gb, eb = env(beta)
    E1 = C9 * ssum(eb, n1(gp), 0)
    X = (mp.mpf(1) / 2 - 2 * ub**2)**2 / (1 + gb * ub**5)
    m1 = X - mp.mpf(1) / 8 - (ub**8 * gb**2 + E1) / ul**4          # >= 0  =>  C_inf(1) >= L^3 u^4/16
    E0 = C9 * (2 * eb**4 + ssum(eb, n0(gp), 1))
    m0lo = mp.e**(-12 * beta) / 4 - E0 - mp.mpf(1) / 8                # >= 0  =>  C_inf(0) >= L^3/16
    m0hi = 2 - mp.e**(12 * beta) / 4 - E0                              # >= 0  =>  C_inf(0) <= L^3
    return m1, m0lo, m0hi, E1, E0
betaN = {}
for gp in (3, 4):
    lo, hi = mp.log(mp.mpf('1e-14')), mp.log(beta_cap)
    assert min(margins(mp.e**lo, gp)[:3]) > 0
    for _ in range(80):
        mid = (lo + hi) / 2
        if min(margins(mp.e**mid, gp)[:3]) > 0: lo = mid
        else: hi = mid
    bN = mp.e**lo; betaN[gp] = bN
    m1, m0lo, m0hi, E1, E0 = margins(bN, gp)
    grid = all(min(margins(bN * mp.mpf(10)**(-k / 4), gp)[:3]) > 0 for k in range(1, 41))
    ub, ul, gb, eb = env(bN)
    print(f"[Part 2] g'={gp}: beta_N={mp.nstr(bN,5)}  e^-tau<={mp.nstr(eb,4)}  E1/u^4={mp.nstr(E1/ul**4,4)}"
          f"  E0={mp.nstr(E0,3)}  margins(N1,N0lo,N0hi)=({mp.nstr(m1,2)},{mp.nstr(m0lo,3)},{mp.nstr(m0hi,3)})"
          f"  count at e^-7tau: {sum(shell(d) for d in range(0,30) if n1(gp)(d)==7)}  grid ok: {grid}")

# ---------------- Part 3 ----------------
# (R): 2 g tau_1 > m_up, tau_1 = tau - delta.  m_up = 4 log(1/u) + log 16 (report/CE.md);  optional sharper
# m_up' = 4 log(1/u) + log kappa, kappa = 2 e^{12 beta} + 8 E0bar >= 16 C_inf(0)/L^3 (N.md, Remark N7).
def rate_margin(beta, g, delta, sharp):
    u, gam = u_gamma(beta); t1 = mp.log(zeta / gam) - a - delta
    kap = 2 * mp.e**(12 * beta) + 8 * margins(beta, 3)[4] if sharp else mp.mpf(16)
    return 2 * g * t1 - (4 * mp.log(1 / u) + mp.log(kap))
def beta0(g, delta, sharp):
    lo, hi = mp.log(mp.mpf('1e-40')), mp.log(mp.mpf('1e-4'))
    for _ in range(90):
        mid = (lo + hi) / 2
        if rate_margin(mp.e**mid, g, delta, sharp) > 0: lo = mid
        else: hi = mid
    return mp.e**lo
def sup_omega(beta, g, delta, b=1):
    u, gam = u_gamma(beta); t1 = mp.log(zeta / gam) - a - delta; y = g * t1
    K2 = C9 * mp.e**delta * mp.coth(delta / 2)**3; eps = 48 * K2
    return (mp.cosh(b * y / 2) - 1) * (1 + eps / 2) / (mp.cosh(b * y) - 1 - eps), eps
for delta in (mp.mpf(1), mp.mpf(1) / 2):
    for g in (3, 4):
        bN = betaN[g]
        for sharp in (False, True):
            b0 = beta0(g, delta, sharp); fin = min(b0, bN)
            om, eps = sup_omega(fin * (1 - mp.mpf(10)**-6), g, delta)
            print(f"[Part 3] delta={mp.nstr(delta,2)} g={g} m_up{'_sharp' if sharp else '     '}: beta_0(R)={mp.nstr(b0,4)}"
                  f"  beta_N={mp.nstr(bN,4)}  => Theorem SC proved for 0<beta<{mp.nstr(fin,4)} (binding {'(R)' if b0 < bN else '(N)'});"
                  f"  at that beta, b=1: eps=48K_2={mp.nstr(eps,3)}, sup omega<={mp.nstr(om,3)}")
