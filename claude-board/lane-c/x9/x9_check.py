#!/usr/bin/env python3
"""X9 checks on random finite positive transfer matrices (ground energy removed, E_0 = 0 unique, gap Delta = E_1):
 (S1) ratio bound: with D* Omega = (1 - T^b) A* Omega, U_l(s) = sum_n e^{-l E_n} <n| D e^{-sH} D* |n>, V_s = U's n = 0 term,
      U_{l-b}(s+b) / U_l(s) <= e^{-b Delta} + (U_{l0}(s)/V_s) e^{-Delta (l - b - l0)}  for l - b >= l0;
 (S2) K(l0,s) := U_{l0}(s)/V_s <= 1 + e^{-Delta (l0 - l1)} K(l1, s) for l1 <= l0;
 (S0) the bare normalization S = V_0 can lose: V_s/V_0 -> 0 when the source's weight sits at high energy (toy with a UV tower).
Here D acts as D = T^b A - A T^b on the full space (so D* Omega = (1 - T^b) A Omega up to sign for Hermitian A); H = -log T."""
import numpy as np
rng = np.random.default_rng(3); ok = 0
for trial in range(300):
    n = int(rng.integers(4, 9))
    E = np.sort(np.concatenate([[0.0], rng.random(n - 1)*3 + 0.2]))
    Delta = E[1]
    A = rng.normal(size=(n, n)); A = A + A.T          # Hermitian source in the energy basis
    b = int(rng.integers(1, 3)); s = int(rng.integers(0, 3))
    Tb = np.diag(np.exp(-b*E)); D = Tb@A - A@Tb
    def U(l, s):
        M = D@np.diag(np.exp(-s*E))@D.T             # D e^{-sH} D*
        return sum(np.exp(-l*E[k])*M[k, k] for k in range(n))
    def V(s):
        M = D@np.diag(np.exp(-s*E))@D.T; return M[0, 0]
    if V(s) <= 1e-12: continue
    for l0 in range(1, 5):
        for l in range(l0 + b, l0 + b + 6):
            lhs = U(l - b, s + b)/U(l, s); rhs = np.exp(-b*Delta) + U(l0, s)/V(s)*np.exp(-Delta*(l - b - l0))
            assert lhs <= rhs*(1 + 1e-9); ok += 1
        for l1 in range(0, l0 + 1):
            assert U(l0, s)/V(s) <= 1 + np.exp(-Delta*(l0 - l1))*U(l1, s)/V(s) + 1e-9; ok += 1
# (S3) three-part split: U_l(s) = V_s + V_l + R_l(s), and the refined bound
for trial in range(300):
    n = int(rng.integers(4, 9)); E = np.sort(np.concatenate([[0.0], rng.random(n - 1)*3 + 0.2])); Delta = E[1]
    A = rng.normal(size=(n, n)); A = A + A.T; b = int(rng.integers(1, 3)); Tb = np.diag(np.exp(-b*E)); D = Tb@A - A@Tb
    W = lambda l, s: sum(np.exp(-l*E[k] - s*E[j])*D[j, k]**2 for k in range(n) for j in range(n))
    Vv = lambda s: sum(np.exp(-s*E[j])*D[j, 0]**2 for j in range(n))
    Rr = lambda l, s: sum(np.exp(-l*E[k] - s*E[j])*D[j, k]**2 for k in range(1, n) for j in range(1, n))
    for s_ in range(0, 4):
        for l in range(1, 9):
            assert abs(W(l, s_) - (Vv(s_) + Vv(l) + Rr(l, s_))) < 1e-9*W(l, s_); ok += 1
            for l0 in range(1, max(2, l - b)):
                if l - b >= l0 and Vv(s_) > 1e-12:
                    rhs = np.exp(-b*Delta) + Vv(l - b)/Vv(s_) + np.exp(-Delta*(l - b - l0))*Rr(l0, s_)/Vv(s_)
                    assert W(l - b, s_ + b)/W(l, s_) <= rhs*(1 + 1e-9); ok += 1
# (S0) UV tower: one physical state (energy 1, weight 1) plus a UV tower whose total weight grows like a^-4 (number of UV modes a
#      bare lattice composite couples to), at energies >= 1/a. V_s/V_0 at fixed physical s = 1 then -> 0 as a -> 0.
for a in [0.5, 0.25, 0.125, 0.0625]:
    lam = np.concatenate([[1.0], 1/a + np.arange(50)*0.5/a]); w = np.concatenate([[1.0], np.full(50, a**-4/50)])
    V0 = w.sum(); Vs = (w*np.exp(-1.0*lam)).sum()
    print(f"a = {a}: V_s/V_0 = {Vs/V0:.3e} at physical s = 1 (bare normalization S = V_0 loses as a -> 0)")
print(f"X9 checks: {ok} PASS")
