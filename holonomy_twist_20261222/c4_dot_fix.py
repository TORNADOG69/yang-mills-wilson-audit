#!/usr/bin/env python3
"""C4.3 correction after Dot's remark (2026-12-23-dot-bo-untwisted-small-box-adversarial-audit.md): the decay exponent of a filtered thermal
pair (n, m) in sector e is a_n + a_m, which is bounded below by DeltaE*_e = min(DeltaE_e, 2 g_e), g_e = the sector's first excitation (any
coupling), not by DeltaE_e (first level coupled to the sector vacuum). String model (GUESS as a model), units sqrt(sigma): the lowest
excitations of a flux sector are the transverse-momentum states q = 1 (A at zero momentum couples q -> q, so a pair of q = 1 states counts),
g_e = sqrt(x^2 - 2pi/3 + (2pi/x)^2) - e0. Recomputes the NG column of c4_rate.py with DeltaE* = min(e1 - e0, 2 g_e); the worst case (DeltaE = 0)
is unchanged."""
import numpy as np
m0 = 3.7
def e0(x): return x*np.sqrt(np.clip(1 - 2*np.pi/(3*x*x), 0, None))
def e1(x): return x*np.sqrt(1 + 8*np.pi/(x*x) - 2*np.pi/(3*x*x))
def g(x): return np.sqrt(x*x - 2*np.pi/3 + (2*np.pi/x)**2) - e0(x)
print("   x    e1-e0   g_e   DeltaE*  W(x)       eps*/kappa old NG   new NG    worst")
for x in [2.0, 2.5, 3.0, 3.5, 4.0, 5.0]:
    W = 3*np.exp(-x*e0(x)); dE = e1(x) - e0(x); ds = min(dE, 2*g(x))
    print(f" {x:4.1f}  {dE:5.2f}  {g(x):5.2f}  {ds:5.2f}  {W:9.2e}  {W*np.exp(x/2*max(0, m0 - dE)):9.2e}   {W*np.exp(x/2*max(0, m0 - ds)):9.2e}  {W*np.exp(x/2*m0):9.2e}")
xs = np.linspace(1.5, 8, 6501)
for thr in [0.1, 0.01]:
    f = lambda x, d: 3*np.exp(-x*e0(x))*np.exp(x/2*max(0, m0 - d))
    old = next(x for x in xs if f(x, e1(x) - e0(x)) < thr); new = next(x for x in xs if f(x, min(e1(x) - e0(x), 2*g(x))) < thr)
    wc = next(x for x in xs if f(x, 0) < thr)
    print(f"threshold {thr}: old NG x >= {old:.2f}, corrected NG x >= {new:.2f}, worst case x >= {wc:.2f}")
