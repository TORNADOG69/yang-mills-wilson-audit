#!/usr/bin/env python3
"""X3 numbers (N/V arithmetic). (1) Per-face ratio matching SU(2) r = I2/I1(beta) to U(1) r = I1/I0(beta_U1) and Z2 t = tanh(K).
(2) Coarse plaquette <1/2 tr> needed for Prop A' (Dobrushin, rho < 1/18) and Prop A (KP, rho* = 0.0047) on the Wilson curve, and the
l sqrt(sigma) where D11's blocked plaquette reaches them (log-linear extrapolation of D11 last two points: GUESS).
(3) Blocking steps (b = 2) from beta 2.5 (a sqrt(sigma) 0.188, D11) and from g^2 = 1 (two-loop, 0.004, X1)."""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
r2 = lambda b: iv(2, b)/iv(1, b)
r1 = lambda b: iv(1, b)/iv(0, b)
rhoW = lambda b: b*np.exp(b)/(2*iv(1, b)) - 1
print("U(1) 4D transition beta ~ 1.01 (N): r_U1 =", round(r1(1.01), 4), "-> SU(2) beta with same r:", round(brentq(lambda b: r2(b) - r1(1.01), .1, 10), 3))
for b in [1.5, 2.0, 2.5]:
    print(f"SU(2) beta {b}: r = {r2(b):.4f}; U(1) beta with same r = {brentq(lambda x: r1(x) - r2(b), .01, 10):.3f}")
bD = brentq(lambda b: rhoW(b) - 1/18, 1e-6, 1); bK = brentq(lambda b: rhoW(b) - 1/(24*np.e + 20*np.e**2), 1e-7, 1)
pD, pK = r2(bD), r2(bK)
print(f"Dobrushin: beta_eff {bD:.4f}, plaquette {pD:.4f};  KP: beta_eff {bK:.5f}, plaquette {pK:.5f}")
l1, p1, l2, p2 = 2.14, 0.088, 2.95, 0.057
s = np.log(p1/p2)/(l2 - l1)
for name, p in [("Dobrushin", pD), ("KP", pK)]:
    l = l2 + np.log(p2/p)/s
    print(f"{name}: D11 extrapolation l sqrt(sigma) ~ {l:.1f}; steps from beta 2.5: {np.log2(l/0.188):.1f}; from g^2=1: {np.log2(l/0.004043):.1f}")
