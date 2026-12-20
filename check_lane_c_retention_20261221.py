#!/usr/bin/env python3
"""Checker for Lane-C-Source-Retention-2026-12-21.md.
Run: python3 -I check_lane_c_retention_20261221.py   (needs numpy, scipy, sympy)
Each block prints PASS or raises AssertionError."""
import itertools, numpy as np, sympy as sp
from scipy.linalg import eigh
rng = np.random.default_rng(20261221)
ok = 0

# ---------- 1. Lemma FP: vMF Poincare on S^3, lambda_1 >= 3 for every kappa >= 0 ----------
t, k, c = sp.symbols('theta kappa c', real=True)
V = -k*sp.cos(t) - 2*sp.log(sp.sin(t))           # radial potential of exp(k cos t) sin^2 t
psi = sp.sin(t)*sp.exp(c*sp.cos(t))
# radial sector, derivative (Chen) operator  Lt u = -u'' + V'u' + V''u
Lt = (-sp.diff(psi, t, 2) + sp.diff(V, t)*sp.diff(psi, t) + sp.diff(V, t, 2)*psi)/psi
assert sp.simplify(Lt - (3 + (5*c + 2*k)*sp.cos(t) - c*(c + k)*sp.sin(t)**2)) == 0
assert sp.simplify(Lt.subs(c, -2*k/5) - (3 + sp.Rational(6, 25)*k**2*sp.sin(t)**2)) == 0
# l = 1 sector  L1 g = -g'' + V'g' + 2 g / sin^2
L1 = (-sp.diff(psi, t, 2) + sp.diff(V, t)*sp.diff(psi, t) + 2*psi/sp.sin(t)**2)/psi
assert sp.simplify(L1 - (3 + (5*c + k)*sp.cos(t) - c*(c + k)*sp.sin(t)**2)) == 0
assert sp.simplify(L1.subs(c, -k/5) - (3 + sp.Rational(4, 25)*k**2*sp.sin(t)**2)) == 0
ok += 4

def sector_eigs(kap, l, n=1600):
    th = np.linspace(0, np.pi, n + 2)[1:-1]; h = th[1] - th[0]
    W = lambda s: np.exp(kap*(np.cos(s) - 1))*np.sin(s)**2
    w, wm, wp = W(th), W(th - h/2), W(th + h/2)
    main = (wm + wp)/h + l*(l + 1)*w/np.sin(th)**2*h
    main[0] -= wm[0]/h; main[-1] -= wp[-1]/h
    A = np.diag(main) + np.diag(-wp[:-1]/h, 1) + np.diag(-wp[:-1]/h, -1)
    return eigh(A, np.diag(w*h), eigvals_only=True, subset_by_index=[0, 2])
for kap in [0, 0.3, 1, 2, 4, 7, 11, 18, 30, 50, 80, 120]:
    r = sector_eigs(kap, 0); a = sector_eigs(kap, 1)
    assert r[1] > 3 - 2e-3 and a[0] > 3 - 2e-3, (kap, r, a)
    ok += 1
print('1. vMF Poincare (symbolic identities + 12 numeric kappas): PASS')

# ---------- helpers: a random strictly positive symmetric "transfer" T = M K M ----------
def random_transfer(n):
    X = rng.random((n, n)); K = X @ X.T + n*np.eye(n)*rng.random()   # positive definite, positive entries
    K = K/K.max(); M = np.diag(rng.uniform(0.3, 1.0, n))
    return M @ K @ M

# ---------- 2. Theorem VR: E Var(f(U)|V,W) <= ||f||^2 - ||Pf||^2 = <W,(1-T^2)W> ----------
for trial in range(200):
    n = rng.integers(3, 7); T = random_transfer(n)
    ev, Q = np.linalg.eigh(T); lam = ev[-1]; psi0 = np.abs(Q[:, -1])
    pi = psi0**2
    P = T*psi0[None, :]/(lam*psi0[:, None])           # Doob kernel, rows sum to 1
    assert np.allclose(P.sum(1), 1)
    f = rng.normal(size=n)
    # stationary three-slice law (V,U,W)
    law = pi[:, None, None]*P[:, :, None]*P[None, :, :]
    EVW = (law*f[None, :, None]).sum(1)/law.sum(1)
    evar = (law*(f[None, :, None] - EVW[:, None, :])**2).sum()
    innov = pi @ f**2 - pi @ (P @ f)**2
    Wv = psi0*f; That = T/lam
    assert np.isclose(innov, Wv @ Wv - Wv @ That @ That @ Wv)
    assert evar <= innov + 1e-12
    # band version: project f onto the top-b eigenvectors of That (a "band"), bound 1-e^{-2a Lam}
    m = rng.integers(1, n); Wb = Q[:, -m:] @ (Q[:, -m:].T @ Wv); fb = Wb/psi0
    low = (ev[-m]/lam)**2
    lawb = (law*(fb[None, :, None] - (law*fb[None, :, None]).sum(1)[:, None, :]/law.sum(1)[:, None, :])**2).sum()
    assert lawb <= (1 - low)*(Wb @ Wb) + 1e-12
    ok += 1
print('2. vacuum retention VR (200 random positive transfers, incl. band bound): PASS')

# ---------- 3. Theorem RA: same-ring one-step forecast is an unequal-arc quotient ----------
for trial in range(40):
    n = rng.integers(2, 4); T = random_transfer(n); H = 3
    A = rng.normal(size=(n, n)); A = A + A.T          # signed insertion in the marked cell, ell = 1
    s, r = 1, 1                                       # s + r + ell = H
    J = np.linalg.matrix_power(T, s) @ A @ np.linalg.matrix_power(T, r)
    K = np.linalg.matrix_power(T, H); Z = np.trace(np.linalg.matrix_power(T, 2*H))
    # brute force over ring paths U_0..U_{2H-1}
    num = np.zeros((n, n)); den = np.zeros((n, n))   # indexed by (U_1, U_H)
    tot_m2 = 0.0
    for path in itertools.product(range(n), repeat=2*H):
        wgt = np.prod([T[path[i], path[(i + 1) % (2*H)]] for i in range(2*H)])/Z
        U0, U1, UH = path[0], path[1], path[H]
        mval = J[U0, UH]/K[U0, UH]
        num[U1, UH] += wgt*mval; den[U1, UH] += wgt; tot_m2 += wgt*mval**2
    lhs = (num**2/den).sum()
    TJ = T @ J; Tm = np.linalg.matrix_power(T, H - 1); Tp = np.linalg.matrix_power(T, H + 1)
    rhs = (TJ**2*Tm/Tp).sum()/Z
    assert np.isclose(lhs, rhs, rtol=1e-10)
    assert np.isclose(tot_m2, (J**2).sum()/Z, rtol=1e-10)
    ok += 1
print('3. ring identity RA (40 brute-force rings): PASS')

# ---------- 4. one-lattice-step innovation: Gaussian AR(1) retention fraction ----------
for rho in [0.5, 0.9, 0.99, 0.999]:
    C = np.array([[1, rho, rho**2], [rho, 1, rho], [rho**2, rho, 1]])   # stationary (V,U,W)
    v_one = 1 - rho**2                                                  # Var(U|V)
    S = C[[0, 2]][:, [0, 2]]; cvec = C[1, [0, 2]]
    v_two = 1 - cvec @ np.linalg.solve(S, cvec)                        # Var(U|V,W)
    assert np.isclose(v_two, (1 - rho**2)/(1 + rho**2))
    ok += 1
print('4. AR(1): Var(U|V,W)/Var(U|V) = 1/(1+rho^2) -> 1/2: PASS')
print(f'ALL {ok} checks PASS')
