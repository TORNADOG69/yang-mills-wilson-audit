#!/usr/bin/env python3
"""Monte Carlo test of the Fisher-information (FI) hypothesis of PR #286 Open (iii) at beta ~ 1.
Half-space SU(2) Wilson lattice: spatial torus L^3, time slices 0..T, slice 0 and the 0->1 temporal
layer pinned to the identity (unprojected Doob kernel p(x,.) with x = 1), open top end.
Measures the slice-1 covariance spectrum of Im(y_e) (the kinetic score direction at x = 1):
S(k) = 3x3 direction block of the Fourier-transformed covariance, color-averaged.
(FI) at x=1  <=>  sup_k lambda_max(S(k)) bounded uniformly in L.
Usage: python3 -I fi_mc.py BETA L T SWEEPS SEED"""
import sys, numpy as np, time
beta, L, T, sweeps, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed)
shape = (T + 1, L, L, L)

def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0])
def qconj(a): return np.stack([a[0], -a[1], -a[2], -a[3]])
def sh(a, mu, d):  # value at s + d*e_mu  (axis 1+mu of the 5-d array: 0 is the quaternion index)
    return np.roll(a, -d, axis=1 + mu)

U = np.zeros((4, 4) + shape); U[:, 0] = 1.0          # identity start
U[0, :, T] = 0.0                                      # no temporal link out of the top slice
fixed = np.zeros((4,) + shape, bool); fixed[:, 0] = True   # slice 0 spatial links and 0->1 temporal links
fixed[0, T] = True
par = np.indices(shape).sum(0) % 2

def staple(mu):
    A = np.zeros((4,) + shape)
    for nu in range(4):
        if nu == mu: continue
        # forward: U_nu(s+mu) U_mu(s+nu)^dag U_nu(s)^dag
        A += qmul(qmul(sh(U[nu], mu, 1), qconj(sh(U[mu], nu, 1))), qconj(U[nu]))
        # backward: U_nu(s+mu-nu)^dag U_mu(s-nu)^dag U_nu(s-nu)
        Ub = sh(U[nu], nu, -1)
        A += qmul(qmul(qconj(sh(Ub, mu, 1)), qconj(sh(U[mu], nu, -1))), Ub)
    return A
# weight exp(beta * Re[(U A)_0]) = exp(beta * U . conj(A)); write conj(A) = k n, U = X n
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
    X = np.vstack([x, np.sqrt(1 - x**2)*v])
    new = qmul(X, n)
    for c in range(4):
        Uc = U[mu, c]; Uc[mask] = new[c]
def sweep():
    for mu in range(4):
        for p in (0, 1): heatbath(mu, p)

t0 = time.time(); therm = max(200, sweeps//5)
for _ in range(therm): sweep()
acc = np.zeros((L, L, L, 3, 3), complex); nmeas = 0; plaq = []
for it in range(sweeps):
    sweep()
    Y = U[1:, 1:, 1]                    # spatial dirs 1..3, imaginary parts, slice t=1: shape (3 dir, 3 color, L,L,L)
    F = np.fft.fftn(Y, axes=(2, 3, 4))  # (dir, color, k)
    # color-averaged direction block, normalised by volume
    acc += np.einsum('icxyz,jcxyz->xyzij', F, F.conj())/(3*L**3)
    nmeas += 1
S = acc/nmeas
lam = np.linalg.eigvalsh(S)            # per k, ascending
lmax = lam[..., -1]; k0 = lmax[0, 0, 0]
single = (U[1:, 1:, 1]**2).mean()      # crude per-component variance (last config)
print(f"beta={beta} L={L} T={T} sweeps={sweeps}  sup_k lam_max={lmax.max():.4f} at k={np.unravel_index(lmax.argmax(), lmax.shape)}  "
      f"lam_max(k=0)={k0:.4f}  min_k lam_max={lmax.min():.4f}  per-comp var~{single:.4f}  time={time.time()-t0:.0f}s")
