#!/usr/bin/env python3
"""FSND: explicit clustering rates vs the rate condition (R), SU(2) d=4, repo convention weight exp((beta/2) chi(U_p)).
m_D   = -log(18 tanh beta)            Dobrushin/Foellmer rate per link-graph step (= per time slab), beta < artanh(1/18)
m_SZZ = max_c min(c, 2K_S/B(c))       my reading of SZZ's proof of Cor 4.11: B(c) least B with 2-log B+log C0+C0/B <= -2c,
                                      C0 = d(g)(a_ee + 6(d-1)a_eebar), a_eebar = N b_S sqrt(3), a_ee = 2(d-1)N b_S(sqrt3+sqrt2 sqrt N 3/sqrt2),
                                      b_S = beta/4, K_S = 1 - 12 beta, t = dist/B (so the L^2 term decays at 2K_S/B per unit distance)
4tau_t = 4 log(x_T/u_+), x_T = 0.041293   proved lower bound for inf supp sigma (girth 4, CE/IC, beta <= 2e-3)
4log(1/u)                              GUESS for the true signal rate m_true (strong-coupling series)
(R) needs 2 m_g > m* >= inf supp sigma; with m_g <= m_D (or m_SZZ) this fails wherever 2 m_D < 4 tau_t."""
import math
from scipy.special import iv
def u(b): return iv(2, b) / iv(1, b)
def mD(b): a = 18 * math.tanh(b); return -math.log(a) if a < 1 else float('nan')
def mSZZ(b):
    N, d, dg = 2, 4, 3; bS = b / 4
    aeb = N * bS * math.sqrt(dg); aee = 2 * (d - 1) * N * bS * (math.sqrt(dg) + math.sqrt(2) * math.sqrt(N) * 3 / math.sqrt(2))
    C0 = dg * (aee + 6 * (d - 1) * aeb); KS = 1 - 12 * b
    if KS <= 0: return float('nan')
    best = 0.0
    for k in range(1, 4000):
        c = k * 0.005
        f = lambda B: 2 - math.log(B) + math.log(C0) + C0 / B + 2 * c   # decreasing in B for B > C0
        lo, hi = C0, 1e300
        if f(hi) > 0: continue
        lo, hi = math.log(C0), math.log(1e300)
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(math.exp(mid)) <= 0: hi = mid
            else: lo = mid
        B = math.exp(hi); best = max(best, min(c, 2 * KS / B))
    return best
print("beta      m_D     m_SZZ   2m_D   4tau_t(proved, girth4)  4log(1/u)(GUESS)  (R) with m_D")
for b in [1e-6, 1e-5, 1e-4, 1.18e-4, 3e-4, 1e-3, 1.49e-3, 1e-2, 3e-2, 5e-2, 0.0556, 0.08]:
    ub = b / 4 * math.exp(b * b / 4)
    tt = 4 * math.log(0.041293 / ub) if b <= 2e-3 else float('nan')
    md = mD(b)
    r = "fails (proved)" if b <= 2e-3 and 2 * md < tt else ("fails (GUESS)" if not (2 * md > 4 * math.log(1 / u(b))) else "?")
    print(f"{b:8.3g} {md:7.3f} {mSZZ(b):7.3f} {2*md:7.3f} {tt:12.3f} {4*math.log(1/u(b)):18.3f}   {r}")
print("artanh(1/18) =", math.atanh(1 / 18))
# FS constants (Dobrushin): log(1+g(s)) <= 48 beta s p^3 alpha^floor((s-1)/2)/(1-alpha)
for b, p in [(1e-3, 16), (1e-2, 16), (1e-2, 64), (5e-2, 64)]:
    al = 18 * math.tanh(b); s = p - 2
    x = 48 * b * s * p**3 * al**((s - 1) // 2) / (1 - al)
    print(f"FS: beta={b} p={p} s=p-2: log(1+g) <= {x:.3e}")
