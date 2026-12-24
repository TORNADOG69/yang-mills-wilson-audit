#!/usr/bin/env python3
"""C4: flux-sector weight W' = sum_{e!=0} e^{-P(E_e0 - E_00)} ~ 3 e^{-P E_e} on the registered isotropic torus from
torelon energies, and the worst-case and string-model midpoint contamination of the filtered shear ratio.
Inputs: Lane D's D2(i) torelon / 0++ masses (N) and the standard SU(2) scale a*sqrt(sigma) (literature values, C).
3 e^{-P E_e} counts the three single-flux sectors at zero transverse momentum; diagonal-flux sectors cost about
e^{-sqrt2 x^2}; momentum states add ~1.5x at x = 3.
Nambu-Goto (GUESS as a model; D = 4), units sqrt(sigma), x = P sqrt(sigma): E^2 = x^2 + 4 pi (N + Nt - 1/6) + (2 pi q/x)^2.
Ground state e0 = sqrt(x^2 - 2pi/3); lowest zero-momentum excitation (N = Nt = 1) e1 = sqrt(x^2 + 8pi - 2pi/3).
The midpoint factor uses x/2 (watchpoints u + b <= P/2)."""
import numpy as np
asig = {2.3: 0.369, 2.4: 0.268, 2.5: 0.188}          # a sqrt(sigma), standard SU(2) values (C, literature)
m0 = 3.7                                              # m_0++ / sqrt(sigma) (C, literature; D2(i) consistent)
D2 = [(2.3, 6, 0.60, 1.1), (2.3, 8, 0.92, 1.17), (2.3, 10, 1.2, 1.3), (2.5, 6, 0.14, 1.0), (2.5, 8, 0.15, 0.6), (2.5, 10, 0.21, 0.63)]
def e0(x): return x*np.sqrt(np.clip(1 - 2*np.pi/(3*x*x), 0, None))
def e1(x): return x*np.sqrt(1 + 8*np.pi/(x*x) - 2*np.pi/(3*x*x))
print("Lattice data (D2(i), N): W = 3 exp(-L aE_e), worst-case midpoint factor exp((L/2) a m0++) (Delta E -> 0)")
print(" beta  L   x=L a sqrt(sigma)   aE_e   W            eps*_worst/kappa = W e^{L a m0/2}   NG W(x)")
for b, L, aE, am in D2:
    x = L*asig[b]; W = 3*np.exp(-L*aE)
    print(f" {b}  {L:2d}  {x:5.2f}            {aE:5.2f}  {W:9.2e}    {W*np.exp(L*am/2):9.2e}                       {3*np.exp(-x*e0(x)):9.2e}")
print("\nString model (GUESS as a model), units sqrt(sigma): W(x) = 3 exp(-x e0(x)); Delta E(x) = e1 - e0;")
print("midpoint contamination eps*/kappa = W(x) exp((x/2) max(0, m0 - Delta E)); worst case uses Delta E = 0")
print("   x     e0     dE    W(x)        eps*/kappa (NG)   eps*/kappa (worst)")
for x in [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]:
    W = 3*np.exp(-x*e0(x)); dE = e1(x) - e0(x)
    print(f" {x:4.1f}  {e0(x):5.2f}  {dE:5.2f}  {W:9.2e}   {W*np.exp(x/2*max(0, m0 - dE)):9.2e}         {W*np.exp(x/2*m0):9.2e}")
for thr in [0.1, 0.01]:
    xs = np.linspace(1.5, 8, 6501)
    ng = [x for x in xs if 3*np.exp(-x*e0(x))*np.exp(x/2*max(0, m0 - (e1(x) - e0(x)))) < thr]
    wc = [x for x in xs if 3*np.exp(-x*e0(x))*np.exp(x/2*m0) < thr]
    print(f"threshold eps*/kappa < {thr}: x >= {ng[0]:.2f} (NG Delta E), x >= {wc[0]:.2f} (worst case Delta E = 0)")
