#!/usr/bin/env python3
"""Checks for Balaban-Free-Gaussian-Step-2026-12-10.md.

Scalar averaging Q (QQ^T = I) and straight-path gauge averaging, as in the P1 note.
 1  min_phi a||Phi-Q phi||^2 + <phi,-Delta phi> = <Phi, Delta_a Phi>, Delta_a = a - a^2 Q G Q^T, and
    Bloch form Delta_a(k) = 1/(1/a + s(k)), s = sum_m |v_m|^2/D_m      (brute force, d=2)
 2  covariance recursion: two soft steps b1 (fine->mid), b2 (mid->coarse) equal one composite step with
    1/a = 1/(b1) + 1/b2 for scalar averaging; for gauge averaging the extra term is b1^-1 Q Q^T, not b1^-1  (d=1,2)
 3  heat-kernel factorization of s(k) and convergence of N^-2 s_N(k) to the continuum sum (d=4)
 4  fixed point: N^2 Delta_N(k) with alpha = N^2 a fixed converges as N grows, and ~ |k|^2 at small k
 5  coarse kernel bound |N^2 Delta(y,y') - alpha delta| <= (2 alpha^2/m) e^{2 theta} e^{-theta |y-y'|}  (d=2)
"""
import itertools, warnings, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
warnings.filterwarnings("ignore")
from scipy.integrate import quad

def g(P, N): r = np.arange(N); return np.mean(np.exp(1j*np.asarray(P)[..., None]*r), axis=-1)

def brute(d, L, nc, mu):
    n = nc*L; sites = list(itertools.product(range(n), repeat=d)); idx = {s: i for i, s in enumerate(sites)}
    V = len(sites); Lap = np.zeros((V, V))
    for s in sites:
        i = idx[s]; Lap[i, i] = 2*d
        for nu in range(d):
            for sg in (1, -1):
                t = list(s); t[nu] = (t[nu]+sg) % n; Lap[i, idx[tuple(t)]] -= 1
    cs = list(itertools.product(range(nc), repeat=d)); Q = np.zeros((len(cs), V))
    for ci, y in enumerate(cs):
        for r in itertools.product(range(L), repeat=d):
            for j in (range(L) if mu is not None else [0]):
                x = [(L*y[nu]+r[nu]) % n for nu in range(d)]
                if mu is not None: x[mu] = (x[mu]+j) % n
                Q[ci, idx[tuple(x)]] += L**(-d/2)/(L if mu is not None else 1)
    return Lap, Q

print("1. Gaussian step and Bloch closed form")
for d, L, nc in ((1, 2, 6), (2, 2, 4), (2, 3, 3)):
    for mu in (None, 0):
        Lap, Q = brute(d, L, nc, mu); a = 0.7
        G = np.linalg.inv(Lap + a*Q.T@Q); Dc = a*np.eye(Q.shape[0]) - a*a*Q@G@Q.T
        Phi = np.random.default_rng(0).normal(size=Q.shape[0])
        phi = a*G@Q.T@Phi                       # minimizer H Phi
        val = a*np.sum((Phi - Q@phi)**2) + phi@Lap@phi
        assert abs(val - Phi@Dc@Phi) < 1e-9
        # Bloch eigenvalues
        ks = 2*np.pi*np.array(list(itertools.product(range(nc), repeat=d)))/nc
        ms = np.array(list(itertools.product(range(L), repeat=d))); ev = []
        for k in ks:
            P = (k + 2*np.pi*ms)/L; D = np.sum(4*np.sin(P/2)**2, axis=1); G1 = g(P, L)
            v = np.prod(G1, axis=1)*(G1[:, mu] if mu is not None else 1)
            w = np.abs(v)**2; s = np.sum(np.where(D > 1e-14, w/np.where(D > 1e-14, D, 1), np.inf*(w > 1e-14)))
            ev.append(0.0 if np.isinf(s) else 1/(1/a + s))
        assert np.max(np.abs(np.sort(ev) - np.sort(np.linalg.eigvalsh(Dc)))) < 1e-9
print("   pass (d=1,2; scalar and gauge)")

print("2. covariance recursion")
for d, mu in ((1, None), (2, None), (1, 0), (2, 0)):
    L, nc = 2, 3
    Lap, Q1 = brute(d, L, nc*L, mu)     # fine (n=12 or 12x12) -> mid
    _, Q2 = brute(d, L, nc, mu)         # mid -> coarse
    _, Q12 = brute(d, L*L, nc, mu)      # composite
    b1, b2 = 0.9, 0.3
    C = np.linalg.pinv(Lap)             # massless covariance on the non-constant modes
    P0 = np.eye(Lap.shape[0]) - np.ones_like(Lap)/Lap.shape[0]
    cov2 = Q2@(Q1@C@Q1.T + np.eye(Q1.shape[0])/b1)@Q2.T + np.eye(Q2.shape[0])/b2
    if mu is None:
        target = Q12@C@Q12.T + np.eye(Q2.shape[0])*(1/b1 + 1/b2)
    else:
        target = Q12@C@Q12.T + Q2@Q2.T/b1 + np.eye(Q2.shape[0])/b2
    assert np.max(np.abs(cov2 - target)) < 1e-10
    if mu is not None:
        assert np.max(np.abs(Q2@Q2.T - np.eye(Q2.shape[0]))) > 1e-3   # QQ^T != I for gauge averaging
print("   pass: scalar 1/a_k = sum_j 1/b_j; gauge picks up Q Q^T factors")

print("3. heat-kernel form and continuum limit of N^2 s_N(k), d=4")
def s_heat(k, N, mu=0, ncont=None):
    # s = int_0^inf prod_nu sum_m w_nu(m) e^{-t D_nu(m)} dt
    facs = []
    for nu in range(4):
        if ncont is None:
            p = (k[nu] + 2*np.pi*np.arange(N))/N; D = 4*np.sin(p/2)**2
            w = np.abs(g(p, N))**(4 if nu == mu else 2); facs.append((w, D))
        else:  # continuum: N^2 D -> q^2, |g| -> |sinc(q/2)|, q = k + 2 pi n
            q = k[nu] + 2*np.pi*np.arange(-ncont, ncont+1); D = q**2
            sc = np.sinc(q/(2*np.pi))**2; w = sc**(2 if nu == mu else 1); facs.append((w, D))
    # pull out the m=0 term exactly, integrate the rest in t = S*tau with S the scale of 1/D
    i0 = [int(np.argmin(D)) for w, D in facs]
    w0 = np.prod([w[i] for (w, D), i in zip(facs, i0)]); D0 = sum(D[i] for (w, D), i in zip(facs, i0))
    S = 1.0 if ncont is not None else float(N*N)
    f = lambda tau: S*(np.prod([np.sum(w*np.exp(-S*tau*D)) for w, D in facs]) - w0*np.exp(-S*tau*D0))
    rest = quad(f, 0, np.inf, limit=800, epsabs=1e-14, epsrel=1e-11)[0]
    return w0/D0 + rest
# direct sum vs heat-kernel for N=2,3
for N in (2, 3):
    k = np.array([0.3, 1.1, 2.0, 0.7]); ms = np.array(list(itertools.product(range(N), repeat=4)))
    P = (k + 2*np.pi*ms)/N; D = np.sum(4*np.sin(P/2)**2, axis=1); G1 = g(P, N)
    v = np.prod(G1, axis=1)*G1[:, 0]; direct = np.sum(np.abs(v)**2/D)
    assert abs(direct - s_heat(k, N)) < 1e-8*direct
kk = np.array([0.5, 0.2, 0.9, 1.3]); cont = s_heat(kk, None, ncont=60)
vals = [N*N*0 + s_heat(kk, N)/N**2 * N**2 for N in (2, 4, 8, 16, 32, 64)]
# N^2 s_N: s has units N^2 (D ~ q^2/N^2), so N^-2 s_N -> continuum
vals = [s_heat(kk, N)/N**2 for N in (2, 4, 8, 16, 32, 64)]
errs = [abs(v - cont) for v in vals]
print("   N^-2 s_N(k) for N=2..64:", [round(float(v), 6) for v in vals], " continuum:", round(float(cont), 6))
assert all(errs[i+1] < errs[i] for i in range(len(errs)-1)) and errs[-1] < 1e-3*cont

print("4. fixed point N^2 Delta_N(k) = 1/(1/alpha + N^-2 s_N)")
alpha = 1.0
for kmag in (0.05, 0.2, 1.0, 2.5):
    kv = np.array([kmag, 0, 0, 0]) + 1e-9
    seq = [1/(1/alpha + s_heat(kv, N)/N**2) for N in (2, 8, 32, 64)]
    fp = 1/(1/alpha + s_heat(kv, None, ncont=60))
    print(f"   |k|={kmag}: N^2 Delta_N = {[round(float(x), 5) for x in seq]} -> {fp:.5f}; fp/|k|^2 = {fp/kmag**2:.4f}")
    assert abs(seq[-1] - fp) < 2e-3*max(fp, 1e-6) + 1e-6
fp_small = 1/(1/alpha + s_heat(np.array([1e-3, 0, 0, 0]), None, ncont=60))
assert abs(fp_small/1e-6 - 1) < 1e-2   # coarse Laplacian at long distance

print("5. coarse kernel decay, d=2")
def ops2d(N, nb):
    n = N*nb; V = n*n; idx = lambda x, y: (x % n)*n + (y % n); r_, c_, v_ = [], [], []
    for x in range(n):
        for y in range(n):
            i = idx(x, y); r_ += [i]; c_ += [i]; v_ += [4.0]
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): r_ += [i]; c_ += [idx(x+dx, y+dy)]; v_ += [-1.0]
    Lap = sp.csr_matrix((v_, (r_, c_)), shape=(V, V)); r_, c_, v_ = [], [], []
    for Y in range(nb):
        for Z in range(nb):
            for rr in itertools.product(range(N), repeat=2):
                for j in range(N): r_ += [Y*nb+Z]; c_ += [idx(N*Y+rr[0]+j, N*Z+rr[1])]; v_ += [1.0/N/N]
    return Lap, sp.csr_matrix((v_, (r_, c_)), shape=(nb*nb, V))
m = min(8, alpha*(2/np.pi)**4); theta = 0.1607
for N, nb in ((2, 16), (4, 10)):
    Lap, Q = ops2d(N, nb); a = alpha/N**2; lu = sla.splu((Lap + a*Q.T@Q).tocsc())
    e0 = np.zeros(nb*nb); e0[0] = 1; col = a*e0 - a*a*(Q@lu.solve(Q.T@e0))
    Y = np.repeat(np.arange(nb), nb); Z = np.tile(np.arange(nb), nb)
    dist = np.maximum(np.minimum(Y, nb-Y), np.minimum(Z, nb-Z)); sel = dist <= nb//3
    off = N*N*np.abs(col - a*e0)
    ratio = off[sel]*np.exp(theta*dist[sel])/(2*alpha**2/m*np.exp(2*theta))
    assert ratio.max() <= 1
    print(f"   N={N}: max ratio to proved bound {ratio.max():.3f}; N^2 Delta row sum {N*N*col.sum():.2e} (zero mode)")
print("all checks pass")
