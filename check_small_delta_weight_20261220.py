#!/usr/bin/env python3
"""Checker for Section 'Small-Delta form of the target' (Prop SW, Lemma MP, Example 3L, Example PR).
F(x) = sum_k phi_k cosh(D_k x), phi_k >= 0, x = H - t.  rho(x) = F(x-b)/F(x) (the shear ratio).
omega_d(x) = (sum_{|D_k|<d} phi_k cosh(D_k x)) / F(x).
Prop SW: for x >= b,  e^{-d b} omega_d(x) <= rho(x) <= 1 - (1 - sech(d b)) (1 - omega_d(x)).
Lemma MP: omega_d(x) <= omega_d(0) <= 2(cosh(b d)-1) B(H)/F(H)  (midpoint is worst)."""
import numpy as np
rng = np.random.default_rng(7)
ok = True
# ---- Prop SW and Lemma MP on random spectral data built from a real transfer matrix
worst_lo = worst_hi = worst_mp = 1e9
for trial in range(300):
    n = rng.integers(3, 9); P = 2*rng.integers(4, 15); H = P//2; b = int(rng.integers(1, 3))
    E = np.sort(np.concatenate([[0.0], rng.uniform(0.02, 2.0, n-1)]))
    S = rng.normal(size=(n, n)); S = S + S.T; S[0, 0] = 0.0
    Z = np.exp(-P*E).sum()
    w = np.exp(-H*(E[:, None]+E[None, :]))*S**2/Z          # rho_ij
    D = E[:, None]-E[None, :]
    B = lambda t: (w*np.cosh(D*(H-t))).sum()
    # exact two-point function check B(t) = Tr(K^{P-t} S K^t S)/Z
    for t in range(0, P+1, 3):
        exact = np.trace(np.diag(np.exp(-(P-t)*E)) @ S @ np.diag(np.exp(-t*E)) @ S)/Z
        ok &= abs(exact-B(t)) <= 1e-10*max(1, abs(exact))
    phi = 2*(np.cosh(b*D)-1)*w
    F = lambda x: (phi*np.cosh(D*x)).sum()
    for d in [0.05, 0.2, 0.5, 1.0]:
        sm = np.abs(D) < d
        for x in range(b, H+1):
            om = (phi*np.cosh(D*x))[sm].sum()/F(x); r = F(x-b)/F(x)
            lo = np.exp(-d*b)*om; hi = 1-(1-1/np.cosh(d*b))*(1-om)
            worst_lo = min(worst_lo, r-lo); worst_hi = min(worst_hi, hi-r)
            om0 = phi[sm].sum()/F(0)
            mp = 2*(np.cosh(b*d)-1)*B(H)/F(0)
            worst_mp = min(worst_mp, om0-om, mp-om0)
        # filtered reading identity F(H-t) = B(t-b)+B(t+b)-2B(t)
        for t in range(b, P-b+1, 2):
            ok &= abs(F(H-t)-(B(t-b)+B(t+b)-2*B(t))) <= 1e-9*max(1, B(t))
ok &= worst_lo > -1e-12 and worst_hi > -1e-12 and worst_mp > -1e-12
print("Prop SW lower/upper slack min:", worst_lo, worst_hi, "; Lemma MP slack min:", worst_mp)
# ---- Example 3L: vacuum gap m fixed, q -> 1 at fixed period when the vacuum coupling eta -> 0
m, eps, b = 1.0, 1e-3, 1
E = np.array([0.0, m, m+eps])
print("Example 3L (gap m=1, eps=1e-3, b=1): eta, P, latest-watchpoint ratio, omega_{0.1}(b)")
rows = []
for eta in [1e-1, 1e-3, 1e-5]:
    S = np.array([[0, eta, 0], [eta, 0, 1.0], [0, 1.0, 0]])
    for P in [10, 20, 40, 80]:
        H = P//2; Z = np.exp(-P*E).sum()
        w = np.exp(-H*(E[:, None]+E[None, :]))*S**2/Z; D = E[:, None]-E[None, :]
        phi = 2*(np.cosh(b*D)-1)*w; F = lambda x: (phi*np.cosh(D*x)).sum()
        r = F(0)/F(b); om = (phi*np.cosh(D*b))[np.abs(D) < 0.1].sum()/F(b)
        rows.append((eta, P, r, om)); print(f"  {eta:.0e} {P:3d} {r:.6f} {om:.3e}")
# with eta = 1e-5: at P = 10 the ratio is ~1; at P = 80 it is ~sech(1)
r10 = [r for (e, P, r, o) in rows if e == 1e-5 and P == 10][0]
r80 = [r for (e, P, r, o) in rows if e == 1e-5 and P == 80][0]
ok &= r10 > 0.99 and abs(r80-1/np.cosh(1.0)) < 1e-3
# ---- Example PR: product transfer, S = sum of site terms: ratio independent of the number of sites
k1 = np.array([0.0, 1.0, 1.1]); s1 = np.array([[0, .3, .1], [.3, .2, 1.0], [.1, 1.0, -.4]])
def ratio_sites(Ns, P=12, b=1):
    H = P//2
    Es = np.zeros(1); Ss = None
    I = np.eye(3)
    # build total energies and S = sum_x s_x by Kronecker sums
    Etot = k1.copy(); Stot = s1.copy(); Id = I.copy()
    for _ in range(Ns-1):
        Etot = (Etot[:, None]+k1[None, :]).ravel()
        Stot = np.kron(Stot, I)+np.kron(Id, s1); Id = np.kron(Id, I)
    Z = np.exp(-P*Etot).sum()
    w = np.exp(-H*(Etot[:, None]+Etot[None, :]))*Stot**2/Z; D = Etot[:, None]-Etot[None, :]
    phi = 2*(np.cosh(b*D)-1)*w
    return [(phi*np.cosh(D*(x-b))).sum()/(phi*np.cosh(D*x)).sum() for x in range(b, H+1)]
rs = [ratio_sites(n) for n in (1, 2, 3)]
dev = max(abs(a-c) for r in rs[1:] for a, c in zip(r, rs[0]))
print("Example PR: max |ratio(N sites) - ratio(1 site)| over N=2,3:", dev)
ok &= dev < 1e-10
print("ALL PASS" if ok else "FAIL")
