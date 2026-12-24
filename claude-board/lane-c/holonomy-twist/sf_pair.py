#!/usr/bin/env python3
"""Boundary-holonomy (Schroedinger-functional type) twist for 4D SU(2) Wilson.
Lattice: spatial torus L^3 (directions 1,2,3), Euclidean time t = 0..T with Dirichlet slices at t=0 and t=T.
Slice 0: all spatial links = 1. Slice T: direction-1 links = exp(alpha k / L) (k a unit imaginary quaternion),
other spatial links = 1. Holonomy along x1 at t=T is exp(alpha k); all temporal links and the bulk are free.
Measures dlogZ/dalpha = beta * sum over (1,4) plaquettes touching slice T of d/dalpha (1/2) Re tr U_p.
Variant sf_pair.py: BOTH Dirichlet slices carry the same holonomy (slice 0 and slice T direction-1 links = exp(alpha k/L)),
i.e. a paired (diagonal) continuous twist. Measures dlogZ/dalpha = sum of the two boundary currents.
Usage: python3 -I sf_pair.py BETA L T ALPHA SWEEPS SEED"""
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
U[1, :, 0] = 0.0; U[1, 0, 0] = np.cos(th); U[1, 3, 0] = np.sin(th)   # slice-0 x1 links exp(th k) as well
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
    # slice-0 boundary layer: plaquette U_1(x,0) U_4(x+e1,0) U_1(x,1)^dag U_4(x,0)^dag, d/dalpha acts on U_1(x,0)
    P0 = qmul(qmul(dq, np.roll(U[0][:, 0], -1, axis=1)), qmul(qconj(U[1][:, 1]), qconj(U[0][:, 0])))
    return beta*(P[0].sum() + P0[0].sum())
def plaq_avg():
    s = 0; c = 0
    for mu in range(4):
        for nu in range(mu+1, 4):
            P = qmul(qmul(U[mu], sh(U[nu], mu, 1)), qmul(qconj(sh(U[mu], nu, 1)), qconj(U[nu])))
            s += P[0][1:T-1].sum(); c += P[0][1:T-1].size
    return s/c
t0 = time.time(); therm = max(300, sweeps//4)
for _ in range(therm): sweep()
nb = 20; per = sweeps//nb; bm = []
for b in range(nb):
    acc = 0.0
    for _ in range(per):
        sweep(); acc += observable()
    bm.append(acc/per)
bm = np.array(bm)
print(f"PAIR beta={beta} L={L} T={T} alpha={alpha:.4f}  dlogZ/dalpha={bm.mean():.5f} +- {bm.std(ddof=1)/np.sqrt(nb):.5f}  plaq={plaq_avg():.4f}  time={time.time()-t0:.0f}s", flush=True)
