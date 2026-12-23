#!/usr/bin/env python3
"""X1 numbers. (1) Wilson character ratios a_j = I_{2j+1}(beta)/I_1(beta) and rho_W(beta) = sum_{j>=1/2} d_j^2 a_j (sup norm of the
nontrivial single-plaquette part). (2) The KP threshold rho* of Prop A in d = 4 and the Wilson beta where rho_W = rho*.
(3) Scale map a sqrt(sigma)(beta) by two-loop running anchored at a sqrt(sigma)(2.5) = 0.188 (C, standard), and the number of
b = 2 blocking steps between couplings.  Labels: (1),(2) V as arithmetic; (3) C (two-loop is a crossover extrapolation)."""
import numpy as np
from scipy.special import iv
def rhoW(beta, jmax=40):
    return sum((2*j + 1)**2*iv(2*j + 1, beta)/iv(1, beta) for j in [k/2 for k in range(1, 2*jmax + 1)])
def a_half(beta): return iv(2, beta)/iv(1, beta)
D = 20; e = np.e
rho_star = 1/(24*e + D*e*e)
print(f"Prop A threshold (d=4, a=1): rho* = 1/(24e + 20e^2) = {rho_star:.5f}")
lo, hi = 1e-6, 5.0
for _ in range(200):
    mid = (lo + hi)/2
    lo, hi = (mid, hi) if rhoW(mid) < rho_star else (lo, mid)
print(f"Wilson beta with rho_W = rho*: {lo:.5f}  (a_1/2 = I2/I1 = {a_half(lo):.5f})")
for b in [0.5, 1.0, 1.12, 1.886, 2.3, 2.5, 4.0, 10.0]:
    print(f"beta={b:6.3f}: I2/I1={a_half(b):.4f}  rho_W={rhoW(b):.3f}")
b0 = 22/(48*np.pi**2); b1 = 34*4/(3*(16*np.pi**2)**2); p = b1/(2*b0**2)
def asig(beta):  # two-loop, anchored at beta 2.5
    f = lambda bb: np.exp(-bb/(8*b0))*(bb)**p
    return 0.188*f(beta)/f(2.5)
print(f"two-loop: b0={b0:.5f}, b1/(2 b0^2)={p:.3f}")
for b in [2.3, 2.5, 3.0, 4.0, 6.0, 10.0, 40.0]:
    print(f"beta={b:5.1f} (g^2={4/b:.3f}): a sqrt(sigma) ~ {asig(b):.3e}  (anchor check: 2.3 -> {asig(2.3):.3f} vs 0.369)")
for (b, lab) in [(4.0, 'g^2 = 1'), (10.0, 'g^2 = 0.4'), (40.0, 'g^2 = 0.1')]:
    for (lt, lab2) in [(0.8, 'absolute threshold r<0.414 (D10/D11)'), (2.5, 'KP-type r<~0.1 (D11)')]:
        print(f"steps of b=2 from {lab} to l sqrt(sigma) = {lt} ({lab2}): {np.log2(lt/asig(b)):.1f}")
