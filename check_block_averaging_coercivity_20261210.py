#!/usr/bin/env python3
"""Checks for Balaban-Free-Block-Averaging-Coercivity-2026-12-10.md.

Abelian free lattice gauge field on Z^d (d=4 unless stated), block size L.
Q_s: scalar block average, (Q_s f)(y) = L^{-d/2} sum_{x in B(y)} f(x).
Q:   gauge averaging, (Q A)_mu(y) = L^{-d/2} L^{-1} sum_{x in B(y)} sum_{j<L} A_mu(x + j e_mu),
     i.e. block average of the straight-path line integral of length L.
c_L = 4 sin^2(pi/(2L)).
Claims checked:
 1  Bloch fibre formula equals brute force (d=2,3,4).
 2  S1(k) = sum_m 1/(D_m - c_L) = 0, S2(k) = sum_m 1/(D_m(D_m-c_L)) < 0.
 3  1D: D + c_L P_u >= c_L for scalar (w=|g|^2) and gauge (w=|g|^4) weights.
 4  4D: inf spec of -Delta on ker Q equals c_L (grid, L=2,3,4).
 5  Composite averaging Q o Q at block size L equals one step at block size L^2 (1D and 2D).
 6  Lattice Hodge identity delta*delta + d delta* = -Delta on 1-forms; Landau-gauge coercivity >= c_L.
 7  Combes-Thomas decay bound |G(x,x')| <= e^{-gamma |x-x'|_inf}/(lambda - eps(gamma)) in d=2.
All numerical; the analytic proofs are in the note.
"""
import itertools, sys, numpy as np

def cL(L): return 4*np.sin(np.pi/(2*L))**2
def g(P, L):
    r = np.arange(L); return np.mean(np.exp(1j*np.asarray(P)[..., None]*r), axis=-1)

def fiber(K, L, d, mu=None):
    """K: (B,d). Returns D (B,L^d) and v (B,L^d). mu=None: scalar averaging."""
    ms = np.array(list(itertools.product(range(L), repeat=d)))
    P = (K[:, None, :] + 2*np.pi*ms[None]) / L
    D = np.sum(4*np.sin(P/2)**2, axis=2)
    G = g(P, L); v = np.prod(G, axis=2)
    if mu is not None: v = v*G[:, :, mu]
    return D, v

# ---------- 1 brute force
def brute(d, L, N, mu):
    n = N*L; sites = list(itertools.product(range(n), repeat=d)); idx = {s: i for i, s in enumerate(sites)}
    V = len(sites); Lap = np.zeros((V, V))
    for s in sites:
        i = idx[s]; Lap[i, i] = 2*d
        for nu in range(d):
            for sg in (1, -1):
                t = list(s); t[nu] = (t[nu]+sg) % n; Lap[i, idx[tuple(t)]] -= 1
    cs = list(itertools.product(range(N), repeat=d)); Q = np.zeros((len(cs), V))
    for ci, y in enumerate(cs):
        for r in itertools.product(range(L), repeat=d):
            for j in (range(L) if mu is not None else [0]):
                x = [(L*y[nu]+r[nu]) % n for nu in range(d)]
                if mu is not None: x[mu] = (x[mu]+j) % n
                Q[ci, idx[tuple(x)]] += L**(-d/2)/(L if mu is not None else 1)
    return Lap, Q

def bloch_spec(d, L, N, a, mu):
    K = 2*np.pi*np.array(list(itertools.product(range(N), repeat=d)))/N
    D, v = fiber(K, L, d, mu)
    M = np.einsum('bm,mn->bmn', D, np.eye(D.shape[1])) + a*v[:, :, None]*v[:, None, :].conj()
    return np.sort(np.linalg.eigvalsh(M).ravel())

print("1. Bloch fibre vs brute force")
for d, L, N in [(2, 2, 3), (2, 3, 2), (3, 2, 2), (4, 2, 2)]:
    for mu in (None, 0):
        Lap, Q = brute(d, L, N, mu)
        for a in (0.7, 3.0):
            err = np.max(np.abs(np.sort(np.linalg.eigvalsh(Lap + a*Q.T@Q)) - bloch_spec(d, L, N, a, mu)))
            assert err < 1e-10, (d, L, N, mu, a, err)
print("   pass (d=2,3,4; scalar and gauge)")

# ---------- 2 trig identity
print("2. S1 = 0 and S2 < 0")
rng = np.random.default_rng(1)
for L in range(2, 11):
    c = cL(L)
    for k in rng.uniform(1e-3, np.pi-1e-3, 50):
        D = 4*np.sin((k+2*np.pi*np.arange(L))/(2*L))**2
        assert abs(np.sum(1/(D-c))) < 1e-8*max(1, np.max(np.abs(1/(D-c))))
        assert np.sum(1/(D*(D-c))) < 0
print("   pass L=2..10")

# ---------- 3 one-dimensional operator inequality
print("3. 1D: D + c P_u >= c")
ks = np.linspace(0, np.pi, 4001)
for L in range(2, 11):
    c = cL(L); worst = {}
    for pw in (1, 2):
        mn = np.inf
        for k in ks:
            p = (k + 2*np.pi*np.arange(L))/L; D = 4*np.sin(p/2)**2
            u = g(p, L)**pw; u = u/np.linalg.norm(u)
            mn = min(mn, np.linalg.eigvalsh(np.diag(D) + c*np.outer(u, u.conj()))[0] - c)
        assert mn > -1e-11, (L, pw, mn); worst[pw] = mn
print("   pass L=2..10 (scalar and gauge weights)")

# ---------- 4 four-dimensional infimum
print("4. 4D inf spec of -Delta on ker Q")
for L, n in ((2, 10), (3, 6), (4, 4)):
    gr = np.linspace(0, np.pi, n+1)
    K = np.array([k for k in itertools.product(gr, repeat=4) if k[1] <= k[2] <= k[3]])
    for mu in (None, 0):
        D, v = fiber(K, L, 4, mu); mn = np.inf
        for Db, vb in zip(D, v):
            u = vb/np.linalg.norm(vb); Pp = np.eye(len(u)) - np.outer(u, u.conj())
            mn = min(mn, np.sort(np.linalg.eigvalsh(Pp@np.diag(Db)@Pp))[1])
        assert abs(mn - cL(L)) < 1e-9, (L, mu, mn, cL(L))
    print(f"   L={L}: inf = {mn:.6f} = 4 sin^2(pi/{2*L}) = {cL(L):.6f}")

# ---------- 5 composite averaging
print("5. composite averaging equals one step at L^2")
for d, mu in ((1, 0), (1, None), (2, 0), (2, None)):
    L, N = 2, 2
    _, Q1 = brute(d, L, N*L, mu)        # fine n=8 -> coarse 4
    _, Q2 = brute(d, L, N, mu)          # coarse 4 -> 2
    _, Q4 = brute(d, L*L, N, mu)        # fine 8 -> 2 at block size 4
    assert np.max(np.abs(Q2@Q1 - Q4)) < 1e-12, (d, mu)
print("   pass (d=1,2; scalar and gauge)")

# ---------- 6 Hodge identity and Landau gauge
print("6. Hodge identity and Landau-gauge coercivity")
d, n = 4, 3
sites = list(itertools.product(range(n), repeat=d)); idx = {s: i for i, s in enumerate(sites)}; V = len(sites)
def shift(s, nu, sg): t = list(s); t[nu] = (t[nu]+sg) % n; return idx[tuple(t)]
dd = np.zeros((V*d, V))                     # (d f)_mu(x) = f(x+mu) - f(x)
for s in sites:
    for mu in range(d):
        dd[mu*V+idx[s], shift(s, mu, 1)] += 1; dd[mu*V+idx[s], idx[s]] -= 1
pairs = [(m, nu) for m in range(d) for nu in range(m+1, d)]
d1 = np.zeros((V*len(pairs), V*d))          # (dA)_{mu nu}(x)
for pi, (m, nu) in enumerate(pairs):
    for s in sites:
        r = pi*V+idx[s]
        d1[r, nu*V+shift(s, m, 1)] += 1; d1[r, nu*V+idx[s]] -= 1
        d1[r, m*V+shift(s, nu, 1)] -= 1; d1[r, m*V+idx[s]] += 1
assert np.max(np.abs(d1@dd)) < 1e-12
lap0 = dd.T@dd
H = d1.T@d1 + dd@dd.T
assert np.max(np.abs(H - np.kron(np.eye(d), lap0))) < 1e-12
print("   Hodge identity: pass")
# Landau gauge via Bloch fibre: field A_mu on fibre, constraints Q_mu (4) and delta* per fine momentum
def landau_min(K, L):
    d = 4; ms = np.array(list(itertools.product(range(L), repeat=d))); M = len(ms); out = np.inf
    for k in K:
        P = (k + 2*np.pi*ms)/L; D = np.sum(4*np.sin(P/2)**2, axis=1); G = g(P, L)
        C = []
        for mu in range(d):
            row = np.zeros(d*M, complex); row[mu*M:(mu+1)*M] = (np.prod(G, axis=1)*G[:, mu]).conj(); C.append(row)
        for i in range(M):
            row = np.zeros(d*M, complex)
            for mu in range(d): row[mu*M+i] = (np.exp(1j*P[i, mu]) - 1).conj()
            C.append(row)
        C = np.array(C); _, s, Vh = np.linalg.svd(C); rank = np.sum(s > 1e-10)
        Nb = Vh[rank:].conj().T
        out = min(out, np.linalg.eigvalsh(Nb.conj().T@np.diag(np.tile(D, d))@Nb)[0])
    return out
for L, nn in ((2, 6), (3, 3)):
    gr = np.linspace(0, np.pi, nn+1); K = np.array(list(itertools.product(gr, repeat=4)))
    lm = landau_min(K, L); assert lm >= cL(L) - 1e-9
    print(f"   L={L}: Landau-gauge inf on grid = {lm:.4f} >= c_L = {cL(L):.4f}")

# ---------- 7 Combes-Thomas
print("7. Combes-Thomas decay, d=2, gauge component mu=0")
d, L, N, a = 2, 2, 10, 1.0
Lap, Q = brute(d, L, N, 0); Mop = Lap + a*Q.T@Q; Gm = np.linalg.inv(Mop)
lam = np.linalg.eigvalsh(Mop)[0]
vmin = np.min([np.sum(np.abs(g((k+2*np.pi*np.arange(L))/L, L))**4) for k in np.linspace(0, np.pi, 2001)])
lam_lb = min(cL(L), a*vmin)
assert lam >= lam_lb - 1e-12
Rp = L - 1
eps = lambda gm: 2*np.sinh(gm) + a*(np.exp(2*gm*Rp) - 1)
gams = np.linspace(1e-4, 1, 100000); gam = gams[np.argmax(eps(gams) > lam_lb/2) - 1]
n = N*L; sites = list(itertools.product(range(n), repeat=d)); x0 = sites.index((0, 0)); worst = 0
for i, s in enumerate(sites):
    dist = max(min(s[0], n-s[0]), min(s[1], n-s[1]))
    if dist <= n//4:
        worst = max(worst, abs(Gm[x0, i])*np.exp(gam*dist)*(lam_lb - eps(gam)))
assert worst <= 1 + 1e-9, worst
print(f"   lambda_min={lam:.4f} >= bound {lam_lb:.4f}; gamma={gam:.4f}; max |G| e^(gamma r)(lam-eps) = {worst:.3f} <= 1")
print("all checks pass")
