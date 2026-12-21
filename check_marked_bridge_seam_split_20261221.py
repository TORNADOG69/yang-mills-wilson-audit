"""Checker for Wilson-Marked-Bridge-Seam-Split-2026-12-21.md (Lane B).
Run: python3 -I check_marked_bridge_seam_split_20261221.py   (numpy, scipy)
Exact identities and finite toys only; not evidence about the 4D bound."""
import numpy as np
from scipy.special import ive
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(20261221)
mp = np.linalg.matrix_power

# ---------- (i) Lemma MB on random finite positive transfers ----------
def lemma_mb(trials=200):
    worst_id = worst_tr = 0.0; cnt = 0
    for _ in range(trials):
        n = int(rng.integers(3, 8))
        B = rng.random((n, n)) + 0.05; T = B @ B.T; T /= np.linalg.eigvalsh(T).max()
        X = rng.random((n, n)) * rng.uniform(0, 4); X = (X + X.T) / 2
        th = rng.uniform(0.05, 0.5); Tth = T * np.exp(th * X)
        ell = 1; k = int(rng.choice([8, 10, 12])); P = k; H = P // 2
        s = int(rng.integers(2, H - ell)); r = H - ell - s
        if r < 1: continue
        A = (np.diag(rng.normal(size=n)) @ T + T @ np.diag(rng.normal(size=n))) / 2
        J = mp(T, s) @ A @ mp(T, r); J1 = mp(T, s - 1) @ A @ mp(T, r); J2 = mp(T, s - 2) @ A @ mp(T, r)
        K = mp(T, H); Kp = mp(T, H - 1); K2 = mp(T, H - 2); Z = np.trace(mp(T, P))
        m, m1, m2 = J / K, J1 / Kp, J2 / K2
        Q = (J**2 * (Tth @ Kp) / K).sum() / Z
        Qtr = np.trace(J.T @ Tth @ J1) / Z
        Gam = np.einsum('xy,xz,zy,xzy->', J, Tth, Kp, m[:, None, :] - m1[None, :, :]) / Z
        # martingale form j=2: -E_ring[M0 (M2-M0) e^{thX}]
        W = np.einsum('xy,xz,zw,wy->xzwy', K, T, T, K2) / Z
        g2 = -np.einsum('xzwy,xy,xzwy,xz->', W, m, m2[None, None, :, :] - m[:, None, None, :], np.exp(th * X))
        worst_id = max(worst_id, abs(Q - Qtr - Gam) / max(1, abs(Q)), abs(g2 - Gam) / max(1, abs(Gam)))
        L = np.linalg.cholesky(T + 1e-13 * np.eye(n)); Li = np.linalg.inv(L)
        Rth = np.linalg.eigvalsh(Li @ Tth @ Li.T).max()
        sv = np.linalg.svd(A, compute_uv=False); Rk = ((sv**k).sum() / Z)**(2 / k)
        if np.linalg.eigvalsh((Tth + Tth.T) / 2).min() >= -1e-12:   # Holder/Weyl step needs T_theta PSD
            worst_tr = max(worst_tr, abs(Qtr) - Rth * Rk); cnt += 1
    assert worst_id < 1e-9 and worst_tr <= 1e-12, (worst_id, worst_tr)
    assert cnt >= 20, cnt
    print(f"(i) Lemma MB: identity on all cases, trace bound on {cnt} PSD cases, max rel identity error {worst_id:.1e}, Holder trace bound holds")

# ---------- (ii) Lemma C ----------
def Ares(k): return ive(2, k) / ive(1, k)
def logZ1(k): return np.log(2 * ive(1, k) / k) + k
def unit(v): return v / np.linalg.norm(v, axis=-1, keepdims=True)
def stats(beta, S, th):
    V = S.sum(0); nv = np.linalg.norm(V); Vh = V / nv; c = Vh @ S[0]
    D = sum(1 - S[0] @ S[q] for q in range(1, 6))
    mean = beta * (1 - Ares(beta * nv) * c)
    lmgf = th * beta + logZ1(beta * np.linalg.norm(V - th * S[0])) - logZ1(beta * nv)
    g2 = Ares(beta * nv)**2 * (1 - c**2)
    return mean, lmgf, g2, D
def vmf(beta, V, n):
    kap = beta * np.linalg.norm(V); mu = V / np.linalg.norm(V); p = 4
    b = (-2 * kap + np.sqrt(4 * kap**2 + 9)) / 3; x0 = (1 - b) / (1 + b); c = kap * x0 + 3 * np.log(1 - x0**2)
    out = []
    while sum(len(o) for o in out) < n:
        z = rng.beta(1.5, 1.5, size=n); u = rng.random(n); w = (1 - (1 + b) * z) / (1 - (1 - b) * z)
        out.append(w[kap * w + 3 * np.log(1 - x0 * w) - c >= np.log(u)])
    w = np.concatenate(out)[:n]
    v = rng.normal(size=(n, 4)); v -= (v @ mu)[:, None] * mu; v = unit(v)
    return w[:, None] * mu + np.sqrt(1 - w**2)[:, None] * v
def lemma_c():
    kk = np.logspace(-3, 4, 4000); assert (Ares(kk) >= 1 - 1.5 / kk).all()
    for beta in (2.0, 30.0, 300.0):
        S = unit(unit(rng.normal(size=4)) + 0.3 * rng.normal(size=(6, 4)))
        Xs = vmf(beta, S.sum(0), 400000); d = 1 - Xs @ S[0]
        mean, lmgf, _, _ = stats(beta, S, 0.3)
        assert abs((beta * d).mean() / mean - 1) < 0.01 and abs(np.exp(0.3 * beta * d).mean() / np.exp(lmgf) - 1) < 0.03
    w3 = w4 = w5 = -1e9
    for t in range(20000):
        beta = 10**rng.uniform(-1, 3.3); sp = 10**rng.uniform(-3, 0.5)
        S = unit(unit(rng.normal(size=4)) + sp * rng.normal(size=(6, 4)))
        if t % 7 == 0: S[1:] = unit(rng.normal(size=(5, 4)))
        for th in (0.05, 0.2, 0.5):
            mean, lmgf, g2, D = stats(beta, S, th)
            w3 = max(w3, mean - (0.5 + 2 * beta / 3 * D)); w4 = max(w4, lmgf - (np.log(1.32) + 2 * th / 3 * beta * D)); w5 = max(w5, g2 - 2 * D / 3)
    S_of = lambda p: unit(p.reshape(6, 4))
    for t in range(150):
        beta = 10**rng.uniform(-1, 3); th = float(rng.choice([0.1, 0.3, 0.5]))
        p0 = np.tile(rng.normal(size=4), 6) + rng.normal(size=24) * 10**rng.uniform(-3, 0)
        for idx, off in ((0, 0.5 + 0), (1, 0), (2, 0)):
            def f(p):
                mean, lmgf, g2, D = stats(beta, S_of(p), th)
                return -[mean - (0.5 + 2 * beta / 3 * D), lmgf - (np.log(1.32) + 2 * th / 3 * beta * D), g2 - 2 * D / 3][idx]
            r = minimize(f, p0, method='Nelder-Mead', options={'maxiter': 2000})
            if idx == 0: w3 = max(w3, -r.fun)
            elif idx == 1: w4 = max(w4, -r.fun)
            else: w5 = max(w5, -r.fun)
    assert w3 <= 0 and w4 <= 0 and w5 <= 1e-12, (w3, w4, w5)
    print(f"(ii) Lemma C: MC matches (C1),(C2); worst margins C3 {w3:.3f}, C4 {w4:.3f} (log), C5 {w5:.2e}")

# ---------- (iii) exact 1+1D SU(2) control ----------
def twod(beta, L, H, src, theta=0.5, ell=2, ng=400):
    bp = (1 - theta) * beta; nmax = int(12 * np.sqrt(beta / L)) + 12; n = np.arange(nmax)
    a = (2 / beta) * ive(n + 1, beta); ath = (2 / bp) * ive(n + 1, bp)
    lam = a**L; lamth = a**(L - 1) * ath; c0 = lam[0]; lam = lam / c0; lamth = lamth / c0
    S = np.zeros((nmax, nmax))
    for mm in range(nmax):
        for cc in range(abs(mm - src), mm + src + 1, 2):
            if cc < nmax: S[cc, mm] = 1
    S = (S + S.T) / 2; D = lambda k: np.diag(lam**k)
    A = D(1) @ S @ D(1); s = (H - ell) // 2; r = H - ell - s; P = 2 * H; k = P // ell
    J = D(s) @ A @ D(r); J1 = D(s - 1) @ A @ D(r); Z = (lam**P).sum()
    Rk = ((np.abs(np.linalg.eigvalsh(A))**k).sum() / Z)**(2 / k)
    Qtr = np.trace(J.T @ np.diag(lamth) @ J1) / Z
    xg, wg = leggauss(ng); ph = (xg + 1) * np.pi / 2; w = wg * np.sin(ph)**2
    chi = np.array([np.sin((j + 1) * ph) / np.sin(ph) for j in range(nmax)])
    G = lambda M: chi.T @ M @ chi
    Kg = G(D(H)); Kth = G(np.diag(lamth) @ D(H - 1))
    Q = (np.outer(w, w) * G(J)**2 * Kth / Kg).sum() / Z
    return Q / Rk, (Q - Qtr) / Rk, (Kth / Kg).max()
def control():
    print("(iii) 1+1D SU(2): beta=4s^2, L=2s, H=8s, theta=1/2, sources chi_1, chi_2")
    prev = None
    for s in (1, 2, 3, 4, 6, 8):
        q, g, sup = twod(4.0 * s * s, 2 * s, 8 * s, 1); q2, _, _ = twod(4.0 * s * s, 2 * s, 8 * s, 2)
        print(f"   s={s}: Q/Rk={q:.4f}  Gamma/Rk={g:.2e}  sup Kth/K={sup:.3f}  (chi_2: Q/Rk={q2:.1e})")
        assert q < 0.05 and sup < 3.0 and (prev is None or g < prev); prev = g
lemma_mb(); lemma_c(); control(); print("ALL CHECKS PASSED")
