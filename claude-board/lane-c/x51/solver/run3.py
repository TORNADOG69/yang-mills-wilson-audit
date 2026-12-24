"""Centred linear family in the UV-contact model: zeta == 1 so no zero cap; W = multilinear polynomial in separated moments."""
import numpy as np, sys
sys.path.insert(0, '/home/claude/lc/x51/solver')
from x51core import *
rng = np.random.default_rng(7)
n = 6
E = np.array([0.0, 1.0, 1.4, 1.9, 2.6, 3.3])
U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
Xb = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); X0 = (Xb + Xb.conj().T) / 2
P=14.0; b=1.0; s=0.5; ra=1.0
for Lam in [1, 10, 30, 100]:
    EU = np.concatenate([E, [float(Lam) ** 2 + 4]])
    UU = np.eye(n + 1, dtype=complex); UU[:n, :n] = U
    XI = np.zeros((n + 1, n + 1), complex); XI[:n, :n] = X0
    Yh = np.zeros((n + 1, n + 1), complex); Yh[n, 0] = Yh[0, n] = 1.0
    Xt = XI + Lam * (UU @ Yh @ UU.conj().T)
    Mt = Model(EU, UU, Xt, 0.0, 'lin')
    ZP = np.exp(-P*EU).sum(); c = np.trace(Mt.Pt(P) @ Xt).real / ZP
    M = Model(EU, UU, Xt - c*np.eye(n+1), 0.0, 'lin')
    z = zeta_vals(M, P, [0.7, 3j, -5.0]); 
    ch = chain(M, b, s, P, ra)
    best=None
    for r in np.geomspace(0.2, 20, 25):
        res = Wgrid(M, b, s, P, ra, r, Ng=12)
        K = np.log(max(np.abs(W).max() for _, W, _ in res))/4
        eb = 8*np.exp(2*K)*np.sqrt(ch['nu'])/(r*r*ch['Vs'])
        if best is None or eb < best[2]: best=(r,K,eb)
    print(f"Lam={Lam}: max|zeta-1|={np.abs(z-1).max():.1e}  best r={best[0]:.3g} K={best[1]:.3g} r^2Vs={best[0]**2*ch['Vs']:.3g} errbound={best[2]:.3e} err_X50={ch['err_x50']:.2e} err_actual={ch['err_actual']:.2e}")
