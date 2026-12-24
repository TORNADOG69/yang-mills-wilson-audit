#!/usr/bin/env python3
"""U(1) comparison for the boundary-holonomy twist (same geometry as sf_mc.py).
Links are phases; slice-T direction-1 links = exp(i alpha / L). Measures dlogZ/dalpha.
Usage: python3 -I u1_mc.py BETA L T ALPHA SWEEPS SEED"""
import sys, numpy as np, time
beta, L, T, alpha, sweeps, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
rng = np.random.default_rng(seed)
assert L % 2 == 0, 'checkerboard update needs even L'; shape = (T + 1, L, L, L)
U = np.ones((4,) + shape, complex); U[0, T] = 0.0; U[1, T] = np.exp(1j*alpha/L)
fixed = np.zeros((4,) + shape, bool); fixed[1:, 0] = True; fixed[1:, T] = True; fixed[0, T] = True
par = np.indices(shape).sum(0) % 2
sh = lambda a, mu, d: np.roll(a, -d, axis=mu)
def staple(mu):
    A = np.zeros(shape, complex)
    for nu in range(4):
        if nu == mu: continue
        A += sh(U[nu], mu, 1)*np.conj(sh(U[mu], nu, 1))*np.conj(U[nu])
        Ub = sh(U[nu], nu, -1)
        A += np.conj(sh(Ub, mu, 1))*np.conj(sh(U[mu], nu, -1))*Ub
    return A
def heatbath(mu, p):
    A = staple(mu); k = np.abs(A); mask = (par == p) & ~fixed[mu] & (k > 1e-12)
    # weight exp(beta Re(U A)) = exp(beta k cos(theta + arg A))
    th = rng.vonmises(0.0, beta*k[mask]) - np.angle(A[mask])
    U[mu][mask] = np.exp(1j*th)
def sweep():
    for mu in range(4):
        for p in (0, 1): heatbath(mu, p)
def observable():
    # plaquette U_1(x,T-1) U_4(x+e1,T-1) conj(U_1(x,T)) conj(U_4(x,T-1)); d/dalpha conj(U_1(x,T)) = -i/L conj(U_1(x,T))
    P = U[1, T-1]*np.roll(U[0, T-1], -1, axis=0)*np.conj(U[1, T])*np.conj(U[0, T-1])
    return beta*np.real(-1j/L*P).sum()
t0 = time.time()
for _ in range(max(300, sweeps//4)): sweep()
nb = 20; per = sweeps//nb; bm = []
for b in range(nb):
    acc = 0.0
    for _ in range(per): sweep(); acc += observable()
    bm.append(acc/per)
bm = np.array(bm)
print(f"U1 beta={beta} L={L} T={T} alpha={alpha:.4f}  dlogZ/dalpha={bm.mean():.5f} +- {bm.std(ddof=1)/np.sqrt(nb):.5f}  time={time.time()-t0:.0f}s", flush=True)
