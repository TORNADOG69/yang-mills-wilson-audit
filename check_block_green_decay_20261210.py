#!/usr/bin/env python3
"""Checks for Balaban-Free-Green-Decay-Uniform-2026-12-10.md.

G_N = (-Delta + a Q_N^T Q_N)^{-1}, N = L^k the composite block size, a = alpha/N^2,
Q_N gauge (straight path along mu=0) or scalar averaging, normalization as in the P1 note.
Claims:
 1  |v(k)|^2 >= (2/pi)^4 for all k and N (gauge); = 1 for scalar.
 2  lambda_min(-Delta + a Q^TQ) >= N^-2 min(8, alpha (2/pi)^4)  (4D Bloch scan, N=2..16).
 3  Hermitian part of the conjugated operator changes by at most eta (2D, explicit matrices).
 4  |G_N(x,x')| <= 2N^2/m * exp(-theta |x-x'|_inf / N) in 2D for N=2,4,8; coarse-unit decay rate ~ const.
 5  H_N = a G_N Q^T obeys the companion bound.
"""
import itertools, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla

def g(P, N): r = np.arange(N); return np.mean(np.exp(1j*np.asarray(P)[..., None]*r), axis=-1)

# ---- 1
print("1. |v|^2 lower bound")
for N in (2, 3, 4, 8, 16, 64, 256):
    ks = np.linspace(-np.pi, np.pi, 4001)
    P = (ks[:, None] + 2*np.pi*np.arange(N))/N
    v2 = np.sum(np.abs(g(P, N))**4, axis=1); s2 = np.sum(np.abs(g(P, N))**2, axis=1)
    assert v2.min() >= (2/np.pi)**4 - 1e-12 and np.allclose(s2, 1)
    print(f"   N={N}: min sum|g|^4 = {v2.min():.4f} >= {(2/np.pi)**4:.4f}")

# ---- 2  4D Bloch scan of lambda_min, using the tensor structure only for speed of D and v
def lam_min_4d(N, a, n=5):
    gr = np.linspace(0, np.pi, n+1); best = np.inf
    m1 = np.arange(N)
    for k in itertools.product(gr, repeat=4):
        if not (k[1] <= k[2] <= k[3]): continue
        P = [(k[nu] + 2*np.pi*m1)/N for nu in range(4)]
        Dn = [4*np.sin(p/2)**2 for p in P]; gn = [g(p, N) for p in P]
        D = Dn[0][:, None, None, None] + Dn[1][None, :, None, None] + Dn[2][None, None, :, None] + Dn[3][None, None, None, :]
        v = (gn[0]**2)[:, None, None, None]*gn[1][None, :, None, None]*gn[2][None, None, :, None]*gn[3][None, None, None, :]
        D = D.ravel(); v = v.ravel()
        # smallest eigenvalue of diag(D) + a v v^*: it lies in [d1, d2] (interlacing)
        w = np.abs(v)**2; order = np.argsort(D); D = D[order]; w = w[order]
        ud, inv = np.unique(np.round(D, 12), return_inverse=True); wd = np.bincount(inv, weights=w)
        if wd[0] < 1e-14: best = min(best, ud[0]); continue
        d1 = ud[0]; d2 = ud[1] if len(ud) > 1 else d1 + a*wd.sum() + 1
        f = lambda x: 1 + a*np.sum(wd/(ud - x))
        lo, hi = d1 + 1e-15*(1+d1), d2 - 1e-15*(1+d2)
        if f(hi) < 0: best = min(best, d2); continue
        for _ in range(100):
            mid = (lo+hi)/2
            if f(mid) < 0: lo = mid
            else: hi = mid
        best = min(best, lo)
    return best
print("2. lambda_min >= N^-2 min(8, alpha (2/pi)^4)")
for alpha in (0.5, 1.0, 4.0):
    for N in (2, 4, 8, 16):
        lm = lam_min_4d(N, alpha/N**2, n=4 if N >= 8 else 6)
        bound = min(8, alpha*(2/np.pi)**4)/N**2
        assert lm >= bound*(1 - 1e-9), (alpha, N, lm, bound)
        print(f"   alpha={alpha} N={N}: N^2 lambda_min ~ {N*N*lm:.4f} >= {N*N*bound:.4f}")

# ---- 2D operators
def ops2d(N, nb, gauge=True):
    n = N*nb; V = n*n; idx = lambda x, y: (x % n)*n + (y % n)
    rows, cols, vals = [], [], []
    for x in range(n):
        for y in range(n):
            i = idx(x, y); rows += [i]; cols += [i]; vals += [4.0]
            for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                rows += [i]; cols += [idx(x+dx, y+dy)]; vals += [-1.0]
    Lap = sp.csr_matrix((vals, (rows, cols)), shape=(V, V))
    rows, cols, vals = [], [], []
    for Y in range(nb):
        for Z in range(nb):
            ci = Y*nb+Z
            for r in itertools.product(range(N), repeat=2):
                for j in (range(N) if gauge else [0]):
                    rows += [ci]; cols += [idx(N*Y+r[0]+j, N*Z+r[1])]; vals += [N**(-1.0)/(N if gauge else 1)]
    Q = sp.csr_matrix((vals, (rows, cols)), shape=(nb*nb, V))
    return Lap, Q, n

# ---- 3 Hermitian-part estimate on open (non-periodic) strip, explicit
print("3. Hermitian part of conjugated operator")
for N in (2, 4):
    alpha, theta = 1.0, 0.3
    a = alpha/N**2; gam = theta/N
    Lap, Q, n = ops2d(N, 6)
    # use coordinates x on a window to avoid wrap: build dense restricted to sites with x < n (no wrap terms in x)
    Lapd = Lap.toarray(); Qd = Q.toarray()
    xs = np.repeat(np.arange(n), n)
    # remove x-wrap couplings so conjugation is well defined (open in x, periodic in y)
    wrap = np.abs(xs[:, None] - xs[None, :]) > 1
    Lapd[wrap] = 0
    Xc = np.repeat(N*np.arange(6) + (N-1), 6)        # block-centre x coordinate for gauge (path along x)
    sup = (Qd != 0)
    # drop coarse rows whose support wraps in x
    ok = np.array([np.ptp(xs[sup[c]]) <= 2*N-2 for c in range(Qd.shape[0])]); Qd = Qd[ok]; Xc = Xc[ok]
    M = Lapd + a*Qd.T@Qd
    E = np.exp(gam*xs); Mg = (E[:, None]*M)/E[None, :]
    herm = (Mg + Mg.T.conj())/2
    dev = np.linalg.norm(herm - M, 2)
    eta = 2*(np.cosh(gam)-1) + a*(2*(np.cosh(theta)-1) + (np.exp(theta)-1)**2)
    assert dev <= eta + 1e-12, (N, dev, eta)
    print(f"   N={N}: ||Herm(M_gamma)-M|| = {dev:.2e} <= eta = {eta:.2e}")

# ---- 4,5 decay of G_N and H_N, uniform in N
print("4-5. decay of G_N and H_N in 2D")
alpha = 1.0; m = min(8, alpha*(2/np.pi)**4)
def eta_fn(th, N): return 2*(np.cosh(th/N)-1)*N**2 + alpha*(2*(np.cosh(th)-1) + (np.exp(th)-1)**2)
ths = np.linspace(1e-4, 2, 20001); theta = ths[np.argmax(eta_fn(ths, 2) > m/2) - 1]
print(f"   theta = {theta:.4f} (coarse units), constant 2N^2/m with m = {m:.4f}")
rates = {}
for N, nb in ((2, 16), (4, 8), (8, 5)):
    Lap, Q, n = ops2d(N, nb); a = alpha/N**2
    M = (Lap + a*(Q.T@Q)).tocsc(); lu = sla.splu(M)
    x0 = 0; e = np.zeros(n*n); e[x0] = 1; col = lu.solve(e)
    xs = np.repeat(np.arange(n), n); ys = np.tile(np.arange(n), n)
    dist = np.maximum(np.minimum(xs, n-xs), np.minimum(ys, n-ys))
    sel = dist <= n//3
    ratio = np.abs(col[sel])*np.exp(theta*dist[sel]/N)*m/(2*N**2)
    assert ratio.max() <= 1 + 1e-9, (N, ratio.max())
    # H column: H = a G Q^T e_y
    ey = np.zeros(nb*nb); ey[0] = 1; hcol = a*lu.solve(Q.T@ey)
    Xc, Yc = (N-1), (N-1)/2
    dh = np.maximum(np.abs(((xs - Xc + n/2) % n) - n/2), np.abs(((ys - Yc + n/2) % n) - n/2))
    selh = dh <= n//3
    hr = np.abs(hcol[selh])*np.exp(theta*dh[selh]/N)*m/(2*N**2*a*np.exp(theta))
    assert hr.max() <= 1 + 1e-9, (N, hr.max())
    # fitted coarse-unit decay rate along the x axis
    xa = np.arange(1, n//3); vals = np.abs(col[xa*n])
    rate = -np.polyfit(xa/N, np.log(vals), 1)[0]; rates[N] = rate
    print(f"   N={N}: max G ratio {ratio.max():.3f}, max H ratio {hr.max():.3f} (<=1); fitted rate {rate:.3f} per coarse spacing")
print("   proved rate theta =", round(theta, 4), "; fitted rates stay O(1) as N grows:", {k: round(v, 3) for k, v in rates.items()})
print("all checks pass")
