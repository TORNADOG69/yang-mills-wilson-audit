"""(a) P-uniformity scan; (b) grid refinement of K; (c) UV-contact break model: X = X_IR + Lam*Y,
Y couples Omega to one high state E_UV = Lam^2 (contact term), thin exp tilt vs linear tilt, same slab operator."""
import numpy as np, sys
sys.path.insert(0, '/home/claude/lc/x51/solver')
from x51core import *
from run1 import analyse

rng = np.random.default_rng(7)
n = 6
E = np.array([0.0, 1.0, 1.4, 1.9, 2.6, 3.3])
U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
Xb = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); X0 = (Xb + Xb.conj().T) / 2

print("== (a) P scan, exp family tau=0.5, b=1, s=0.5, r_arm=1: best bound and K at fixed r")
M = Model(E, U, X0, 0.5, 'exp')
for P in [12, 16, 24, 32, 48]:
    ch = chain(M, 1.0, 0.5, float(P), 1.0)
    r = 0.3
    res = Wgrid(M, 1.0, 0.5, float(P), 1.0, r, Ng=20)
    K = np.log(max(np.abs(W).max() for _, W, _ in res)) / 4
    eb = 8 * np.exp(2 * K) * np.sqrt(ch['nu']) / (r * r * ch['Vs'])
    print(f"P={P}: r0={zeta_zero_radius(M,P):.4f} K(r=0.3)={K:.5f} Vs={ch['Vs']:.4e} nu={ch['nu']:.2e} err_actual={ch['err_actual']:.2e} err_X50={ch['err_x50']:.2e} bound={eb:.2e} ratio={ch['ratio']:.4f} e^-bm={np.exp(-1.0):.4f}")

print("== (b) grid refinement of K at r=0.3, P=16")
for Ng in [8, 12, 20, 28]:
    res = Wgrid(M, 1.0, 0.5, 16.0, 1.0, 0.3, Ng=Ng)
    print(Ng, np.log(max(np.abs(W).max() for _, W, _ in res)) / 4)

print("== (c) UV contact model. Hilbert space n+1, extra state E_UV=Lam^2; Y = |0><UV| + h.c. in H eigenbasis")
for Lam in [1, 3, 10, 30]:
    EU = np.concatenate([E, [float(Lam) ** 2 + 4]])
    UU = np.eye(n + 1, dtype=complex); UU[:n, :n] = U
    XI = np.zeros((n + 1, n + 1), complex); XI[:n, :n] = X0
    Yh = np.zeros((n + 1, n + 1), complex); Yh[n, 0] = Yh[0, n] = 1.0  # in H-eigenbasis
    Y = UU @ Yh @ UU.conj().T
    Xt = XI + Lam * Y
    for fam in ['thin', 'lin']:
        M2 = Model(EU, UU, Xt, 0.0, fam)
        ch, r0, idres, momres, best = analyse(M2, b=1.0, s=0.5, P=14.0, r_arm=1.0, Ng=16, nr=12, verbose=False)
        r, K, c4, b4, bcl, eb, k = best
        print(f"Lam={Lam:>3} fam={fam:4}: r0={r0:.4g} best r={r:.4g} K={K:.3g} r^2Vs={k:.3e} Vs={ch['Vs']:.4e} "
              f"Ccl/ZP={ch['Ccl']/ch['ZP']:.3e} Ccl/(ZP Vs^2)={ch['Ccl']/ch['ZP']/ch['Vs']**2:.3e} err_actual={ch['err_actual']:.2e} errbound={eb:.2e} idres={idres:.1e}")
