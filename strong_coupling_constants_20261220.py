#!/usr/bin/env python3
"""Crude explicit constants for the 4D SU(2) strong-coupling statement (REPORT.md §4).
Inputs that are NOT proved here are flagged: K_s (source-cluster constant) is a GUESS.
Usage: python3 constants.py [K_s] [g] [b]
"""
import sys
import mpmath as mp
mp.mp.dps = 50
K_s = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
g = int(sys.argv[2]) if len(sys.argv) > 2 else 4          # girth min(4, L_min), L_min >= 3
b = int(sys.argv[3]) if len(sys.argv) > 3 else 1

def u_gamma(beta):
    I1 = mp.besseli(1, beta)
    u = mp.besseli(2, beta) / I1
    gam = mp.nsum(lambda n: n**2 * mp.besseli(n, beta) / I1, [2, mp.inf])
    return u, gam

D, Nstart, a = 20, 24, 1                    # 4D: plaquettes sharing a link with a plaquette; start points
zmax = D * mp.e / (Nstart + D * mp.e)        # KP: Nstart/(eD) * z/(1-z) <= a = 1
def consts(beta):
    u, gam = u_gamma(beta)
    tau = mp.log(zmax / (D * mp.e * mp.e**a * gam))
    tau1 = tau - 1
    m_g = g * tau1
    C1_ok = u**4 / 8 - (gam - 4*u)**4 - 2*K_s*mp.e**(-5*tau1) >= u**4 / 16
    m_up = 4*mp.log(1/u) + mp.log(16)
    rate_ok = 2*m_g - m_up
    return dict(u=u, gam=gam, tau1=tau1, m_g=m_g, m_up=m_up, C1_ok=C1_ok, margin=rate_ok)

print(f"zmax={float(zmax):.4f}  e^-tau = {float(D*mp.e**2/zmax):.1f}*gamma  (K_s={K_s}, g={g}, b={b})")
# find beta_0 by bisection on log beta
lo, hi = mp.mpf(-60), mp.mpf(0)
for _ in range(80):
    mid = (lo + hi) / 2
    c = consts(mp.e**mid)
    if c["C1_ok"] and c["margin"] > 0 and c["tau1"] > 0: lo = mid
    else: hi = mid
beta0 = mp.e**lo
c = consts(beta0)
eps_max = 48 * K_s                           # eps <= (3K_s/c_0) with c_0 = 1/16
y = c["m_g"] * b
omega = (mp.cosh(y/2) - 1) * (1 + eps_max/2) / (mp.cosh(y) - 1 - eps_max)
q = 1 - (1 - mp.sech(y/2)) * (1 - omega)
print(f"beta_0 = {mp.nstr(beta0,4)}   u = {mp.nstr(c['u'],4)}   gamma = {mp.nstr(c['gam'],4)}")
print(f"tau_1 = {mp.nstr(c['tau1'],5)}   m_g = g*tau_1 = {mp.nstr(c['m_g'],5)}   "
      f"m_up = {mp.nstr(c['m_up'],5)}   2m_g - m_up = {mp.nstr(c['margin'],4)}")
print(f"delta = m_g/2 = {mp.nstr(c['m_g']/2,5)}   eps <= {eps_max}   "
      f"sup omega <= {mp.nstr(omega,4)}   q <= {mp.nstr(q,6)}   P_0 = {2*b+2}")
