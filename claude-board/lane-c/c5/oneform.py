#!/usr/bin/env python3
"""C5 numerics: Balaban's adjoint 1-form fluctuation operator at block scale M on a 3D torus with 't Hooft twist m=(1,1,1),
   F_U(a) = |d_U a|^2 + |delta_U a|^2 + (a_par/M^2) |Q_U a|^2,
with P4c's covariant curl/divergence and P4c's line-averaged, parallel-transported block average Q_U (block side M, comb tree).
Background: the twisted flat connection (Ad Gamma_i on the wrap links of direction i; centre signs drop out in the adjoint), times
exp(A) with random adjoint A, |A_e| <= eps/M (scaled small field), then optionally a random gauge transformation.
Reports lambda_min(F_U) M^2, max_x |G(x,x)| (3x3 block norm, G = F_U^{-1}), G decay per block along x0, and (dense, small L)
the weighted accretivity alpha'_true = min eig of Sym(e^phi F e^-phi) relative to F_U + M^-2, phi = mu dist(., y)/M.
Usage: python3 -I oneform.py L M a_par eps mu seed [dense]"""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, scipy.linalg as la
L, M, apar, eps, muw, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
dense = "dense" in sys.argv
rng = np.random.default_rng(seed); d = 3; assert L % M == 0
dims = (L,)*d; N = L**d; idx = np.arange(N).reshape(dims); X = np.indices(dims)
def rot(v):                       # SO(3) rotation exp(skew(v)), v (...,3)
    th = np.linalg.norm(v, axis=-1)[..., None, None]; n = v/np.where(th[..., 0] > 0, th[..., 0], 1)
    K = np.zeros(v.shape[:-1] + (3, 3)); K[..., 0, 1] = -n[..., 2]; K[..., 0, 2] = n[..., 1]; K[..., 1, 0] = n[..., 2]
    K[..., 1, 2] = -n[..., 0]; K[..., 2, 0] = -n[..., 1]; K[..., 2, 1] = n[..., 0]
    return np.eye(3) + np.sin(th)*K + (1 - np.cos(th))*(K @ K)
R = np.tile(np.eye(3), (d,) + dims + (1, 1))                      # R[mu][x]: maps a vector at x+mu to x
for i in (range(d) if '--untwisted' not in sys.argv else []):
    G = -np.eye(3); G[i, i] = 1.0                                   # Ad(Gamma_i): rotation by pi about axis i
    R[i][X[i] == L - 1] = G
if '--hol' in sys.argv:                                            # flat background with random commuting holonomies
    nax = rng.normal(size=3); nax /= np.linalg.norm(nax)
    for i in range(d):
        R[i][X[i] == L - 1] = rot(rng.uniform(0, 2*np.pi)*nax)
if eps > 0:
    v = rng.normal(size=(d,) + dims + (3,)); v *= (eps/M)*rng.random((d,) + dims + (1,))**(1/3)/np.linalg.norm(v, axis=-1, keepdims=True)
    R = R @ rot(v)
if '--gauge' in sys.argv:
    g = rot(rng.normal(size=dims + (3,))*2.0)
    for mu in range(d):
        R[mu] = g @ R[mu] @ np.swapaxes(np.roll(g, -1, axis=mu), -1, -2)
def lid(x, mu): return (mu*N + x)*3                                 # 1-form dof (x, mu, color)
def sid(x): return x*3
shift = [np.roll(idx, -1, axis=mu) for mu in range(d)]
def blocks(rows, cols, vals, r0, c0, B):                           # add 3x3 blocks B (n,3,3) at row/col offsets
    n = len(r0)
    for a in range(3):
        for b in range(3):
            rows.append(r0 + a); cols.append(c0 + b); vals.append(B[:, a, b])
I3 = np.tile(np.eye(3), (N, 1, 1)); xs = idx.ravel()
# curl rows: plaquette (x; mu<nu): a(x,mu) + R(x,mu) a(x+mu,nu) - R(x,nu) a(x+nu,mu) - a(x,nu)
rows = []; cols = []; vals = []; npl = 0
for mu in range(d):
    for nu in range(mu + 1, d):
        r0 = (npl*N + xs)*3
        blocks(rows, cols, vals, r0, lid(xs, mu), I3)
        blocks(rows, cols, vals, r0, lid(shift[mu].ravel(), nu), R[mu].reshape(N, 3, 3))
        blocks(rows, cols, vals, r0, lid(shift[nu].ravel(), mu), -R[nu].reshape(N, 3, 3))
        blocks(rows, cols, vals, r0, lid(xs, nu), -I3); npl += 1
D1 = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(3*npl*N, 3*d*N))
# gradient on 0-forms: (d0 l)(x,mu) = R(x,mu) l(x+mu) - l(x); delta_U = d0^T
rows = []; cols = []; vals = []
for mu in range(d):
    blocks(rows, cols, vals, lid(xs, mu), sid(shift[mu].ravel()), R[mu].reshape(N, 3, 3))
    blocks(rows, cols, vals, lid(xs, mu), sid(xs), -I3)
D0 = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(3*d*N, 3*N))
# Q_U: (Q a)(y,mu) = M^{-d/2} M^{-1} sum_{x in B(y)} sum_{j<M} W(corner <- x+j mu) a(x+j mu, mu)
# transport W(c <- z): along the comb tree from corner c to x (direction 0, then 1, then 2), then along mu from x to z = x + j mu
def step(W, w, mu, sgn):           # extend transport W(c <- w) to W(c <- w + sgn*mu); returns new W, new w
    if sgn > 0: return W @ R[mu][tuple(w)], tuple((np.array(w) + np.eye(d, dtype=int)[mu]) % L)
    w2 = tuple((np.array(w) - np.eye(d, dtype=int)[mu]) % L); return W @ R[mu][w2].T, w2
nbl = (L//M)**d; rows = []; cols = []; vals = []
for yb, yc in enumerate(np.ndindex((L//M,)*d)):
    c = tuple(M*np.array(yc))
    for off in np.ndindex((M,)*d):
        W = np.eye(3); w = c
        for i in range(d):
            for _ in range(off[i]): W, w = step(W, w, i, +1)
        for mu in range(d):
            Wz, z = W, w
            for j in range(M):
                rr = (mu*nbl + yb)*3; cc = lid(idx[z], mu)
                for a in range(3):
                    for b in range(3):
                        rows.append(rr + a); cols.append(cc + b); vals.append(Wz[a, b]/(M**(d/2)*M))
                Wz, z = step(Wz, z, mu, +1)
Q = sp.csr_matrix((vals, (rows, cols)), shape=(3*d*nbl, 3*d*N))
F = (D1.T @ D1 + D0 @ D0.T + (apar/M**2)*(Q.T @ Q)).tocsc()
lmin = sla.eigsh(F, k=1, sigma=-1e-6, which='LM', return_eigenvectors=False)[0]
lu = sla.splu(F)
def unit(k):
    e = np.zeros(3*d*N); e[k] = 1.0; return e
y = 0; cols3 = [lu.solve(unit(lid(y, 0) + a)) for a in range(3)]     # G e_{(y,0,a)}
Gc = np.stack(cols3, 1)                                                           # (3dN, 3)
def blk(x, mu): r = lid(x, mu); return np.linalg.norm(Gc[r:r + 3], 2)
def gdiag(xx, m_):
    r = lid(xx, m_); return np.linalg.norm(np.stack([lu.solve(unit(r + a))[r:r + 3] for a in range(3)], 1), 2)
diag = max(gdiag(xx, m_) for xx in [0, idx[L//2, 0, 0], idx[1, 2 % L, 3 % L]] for m_ in range(d))
line = np.array([max(blk(idx[r, 0, 0], m_) for m_ in range(d)) for r in range(L//2 + 1)])
r1 = L//2; r0 = max(1, r1 - M); rate = -np.log(line[r1]/line[r0])/((r1 - r0)/M)
out = ("HOL " if "--hol" in sys.argv else ("UNTW " if "--untwisted" in sys.argv else "TW ")) + f"L={L} M={M} a={apar} eps={eps}: lmin*M^2={lmin*M*M:.4f}  max|G(x,x)|={diag:.4f}  G rate/block={rate:.3f}"
if dense:
    dist = np.zeros(dims)
    for i in range(d): dist += np.minimum(X[i], L - X[i])
    ph = np.repeat(np.tile((muw*dist/M).ravel(), d)[None, :], 1, 0).ravel(); ph = np.repeat(ph, 3)        # phi per 1-form dof (base point), Lipschitz mu/M per step (l1 distance)
    Fd = F.toarray(); E = np.exp(ph)
    Aphi = (E[:, None]*Fd)/E[None, :]
    S = (Aphi + Aphi.T)/2
    Tm = Fd + np.eye(len(Fd))/M**2
    al = la.eigh(S, Tm, eigvals_only=True, subset_by_index=[0, 0])[0]
    out += f"  mu={muw}: alpha'_true={al:.4f}"
print(out, flush=True)
