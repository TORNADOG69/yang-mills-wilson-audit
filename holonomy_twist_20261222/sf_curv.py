#!/usr/bin/env python3
"""Boundary-holonomy (Schroedinger-functional type) twist for 4D SU(2) Wilson.
Lattice: spatial torus L^3 (directions 1,2,3), Euclidean time t = 0..T with Dirichlet slices at t=0 and t=T.
Slice 0: all spatial links = 1. Slice T: direction-1 links = exp(alpha k / L) (k a unit imaginary quaternion),
other spatial links = 1. Holonomy along x1 at t=T is exp(alpha k); all temporal links and the bulk are free.
Measures dlogZ/dalpha = beta * sum over (1,4) plaquettes touching slice T of d/dalpha (1/2) Re tr U_p.
Usage: python3 -I sf_mc.py BETA L T ALPHA SWEEPS SEED"""
import sys, numpy as np, time
beta, L, T, alpha, sweeps, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
rng = np.random.default_rng(seed)
assert L % 2 == 0, 'checkerboard update needs even L'
shape = (T + 1, L, L, L)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
def qconj(a): return np.stack([a[0], -a[1], -a[2], -a[3]])
def sh(a, mu, d): return np.roll(a, -d, axis=1 + mu)
U = np.zeros((4, 4) + shape); U[:, 0] = 1.0
U[0, :, T] = 0.0                                         # no temporal link out of slice T
th = alpha/L
U[1, :, T] = 0.0; U[1, 0, T] = np.cos(th); U[1, 3, T] = np.sin(th)   # slice-T x1 links exp(th k)
fixed = np.zeros((4,) + shape, bool)
fixed[1:, 0] = True; fixed[1:, T] = True; fixed[0, T] = True
par = np.indices(shape).sum(0) % 2
def staple(mu):
    A = np.zeros((4,) + shape)
    for nu in range(4):
        if nu == mu: continue
        A += qmul(qmul(sh(U[nu], mu, 1), qconj(sh(U[mu], nu, 1))), qconj(U[nu]))
        Ub = sh(U[nu], nu, -1)
        A += qmul(qmul(qconj(sh(Ub, mu, 1)), qconj(sh(U[mu], nu, -1))), Ub)
    return A
def heatbath(mu, p):
    A = staple(mu); Ab = qconj(A)
    k = np.sqrt((Ab**2).sum(0)); mask = (par == p) & ~fixed[mu] & (k > 1e-12)
    kk = beta*k[mask]; n = Ab[:, mask]/k[mask]
    x = np.empty(kk.size); todo = np.arange(kk.size)
    while todo.size:
        u = rng.random(todo.size); kt = kk[todo]
        xt = 1 + np.log1p(-u*(-np.expm1(-2*kt)))/kt
        acc = rng.random(todo.size) < np.sqrt(np.clip(1 - xt**2, 0, 1))
        x[todo[acc]] = xt[acc]; todo = todo[~acc]
    v = rng.normal(size=(3, kk.size)); v /= np.linalg.norm(v, axis=0)
    new = qmul(np.vstack([x, np.sqrt(1 - x**2)*v]), n)
    for c in range(4):
        Uc = U[mu, c]; Uc[mask] = new[c]
def sweep():
    for mu in range(4):
        for p in (0, 1): heatbath(mu, p)
# plaquette in (1,4) plane between slices T-1 and T at site x (t = T-1):
#   U_1(x,T-1) U_4(x+e1,T-1) U_1(x,T)^dag U_4(x,T-1)^dag ;  d/dalpha of conj(U_1(x,T)) = conj(dq)/L
dq = np.zeros((4,) + shape[1:]); dq[0] = -np.sin(th)/L; dq[3] = np.cos(th)/L
def observable():
    A = qmul(U[1][:, T-1], np.roll(U[0][:, T-1], -1, axis=1))
    P = qmul(qmul(A, qconj(dq)), qconj(U[0][:, T-1]))
    return beta*P[0].sum()
def plaq_avg():
    s = 0; c = 0
    for mu in range(4):
        for nu in range(mu+1, 4):
            P = qmul(qmul(U[mu], sh(U[nu], mu, 1)), qmul(qconj(sh(U[mu], nu, 1)), qconj(U[nu])))
            s += P[0][1:T-1].sum(); c += P[0][1:T-1].size
    return s/c
def layer_terms():
    A = qmul(U[1][:, T-1], np.roll(U[0][:, T-1], -1, axis=1))
    q = U[1][:, T]
    tp = qmul(qmul(A, qconj(q)), qconj(U[0][:, T-1]))[0]          # t_p of the boundary-layer (1,4) plaquettes
    d1 = qmul(qmul(A, qconj(dq)), qconj(U[0][:, T-1]))[0]          # d t_p / d alpha
    return tp.sum(), d1.sum()
t0 = time.time(); therm = max(300, sweeps//4)
for _ in range(therm): sweep()
nb = 20; per = sweeps//nb; E1 = []; V2 = []; C = []
for b in range(nb):
    ts = []; ds = []
    for _ in range(per):
        sweep(); a_, b_ = layer_terms(); ts.append(a_); ds.append(b_)
    ts = np.array(ts); ds = np.array(ds)
    first = beta*ts.mean()/L**2              # beta E[Phi''] = (beta/L^2) E sum t_p
    second = beta**2*ds.var()                # beta^2 Var(sum dt_p/dalpha)
    E1.append(first); V2.append(second); C.append(second - first)
E1, V2, C = map(np.array, (E1, V2, C)); se = lambda x: x.std(ddof=1)/np.sqrt(nb)
print(f"CURV beta={beta} L={L} T={T} alpha={alpha:.3f}  Jensen term beta*E[Phi'']={E1.mean():.4f}+-{se(E1):.4f}  "
      f"beta^2 Var(Phi')={V2.mean():.4f}+-{se(V2):.4f}  (logZ)''={C.mean():.4f}+-{se(C):.4f}  time={time.time()-t0:.0f}s", flush=True)
