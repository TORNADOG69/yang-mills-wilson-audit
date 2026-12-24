#!/usr/bin/env python3
"""C3 (restricted): flow-defined twist frames with a genuine Jacobian, #318 lattice.
Frame F_n: stout-smear the whole configuration n steps (rho = 0.1, fixed boundary links kept), then take the
covariant-harmonic frame H of the SMEARED (2,3,4)-links.  Y now depends on the direction-1 links, so the substitution
U_1 -> e^{eps Y(U)} U_1 is not Haar-preserving.  Use the flow form (Lane B): with X the right-invariant field Y on bulk
direction-1 links, Psi_eps its flow,
   (log Z)'' = E[G''] + Var(h),   h = d_alpha log rho + X.grad log rho + div X,   E[h] = (log Z)' = 0 at alpha = 0.
So the frame's curvature bound is delta_X = -E[G''] = Var(h) - (log Z)''.  Var(h) is estimated without bias by
E[h1 h2] with two independent Hutchinson probes for div X (z Gaussian on bulk x1 links; central differences).
(log Z)'' is taken from frame H on the same configurations: (log Z)'' = E[G''_H] + E[G'_H^2].
Prints delta for H (Jacobian 1, as in sf_pt.py) and for F_n. The identity estimator has heavy-tailed errors;
prefer the direct estimator c3_review/rev2.py (review, Dec 23).
Usage: python3 -I sf_flow.py BETA L SWEEPS SEED NSMEAR"""
import sys, os, numpy as np, time
argv = sys.argv; beta_, L_, sweeps, seed_, nsm = argv[1], argv[2], int(argv[3]), argv[4], int(argv[5])
sys.argv = ['sf_pt.py', beta_, L_, L_, '0', '0', seed_]
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'sf_pt.py')).read().split('kinds = [')[0])
sweeps, nsm = int(argv[3]), int(argv[5])
rho = 0.1
def stout(V):
    global U
    keep = U; W = V.copy()
    for _ in range(nsm):
        U = W; new = W.copy()
        for mu in range(4):
            A = staple(mu); M = qmul(qconj(A), qconj(W[mu])); v = M.copy(); v[0] = 0.0
            upd = qmul(qexp_im(rho*v), W[mu])
            new[mu] = np.where(fixed[mu][None], W[mu], upd)
        W = new
    U = keep
    return W
def Yflow(V):
    global U
    keep = U; U = stout(V); Y = harmonic(); U = keep
    return Y
bulk = np.zeros(shape, bool); bulk[1:T] = True
def divhut(V, z, hh=1e-3):
    Vp = V.copy(); Vm = V.copy()
    zz = np.where(bulk[None], z, 0.0); zq = np.concatenate([np.zeros((1,) + shape), zz])
    Vp[1] = qmul(qexp_im(hh*zq), V[1]); Vm[1] = qmul(qexp_im(-hh*zq), V[1])
    yp = Yflow(Vp); ym = Yflow(Vm)
    return (np.where(bulk[None], z*(yp[1:] - ym[1:]), 0.0)).sum()/(2*hh)
t0 = time.time(); therm = max(300, sweeps//4)
for _ in range(therm): sweep()
# NOTE (review): this check is trivial (harmonic() never reads U[1]); real divergence tests are in c3_review/rev1.py
z = rng.normal(size=(3,) + shape)
def divH(V, z, hh=1e-3):
    global U
    keep = U; Vp = V.copy(); Vm = V.copy(); zq = np.concatenate([np.zeros((1,) + shape), np.where(bulk[None], z, 0)])
    Vp[1] = qmul(qexp_im(hh*zq), V[1]); Vm[1] = qmul(qexp_im(-hh*zq), V[1])
    U = Vp; yp = harmonic(); U = Vm; ym = harmonic(); U = keep
    return (z*(yp[1:] - ym[1:])).sum()/(2*hh)
sanity = divH(U.copy(), z)
recs = []
for i in range(sweeps):
    sweep()
    YH = frame('H'); g1H, g2H, _, _ = derivs(YH, 1e-3)
    YF = Yflow(U); g1F, g2F, _, _ = derivs(YF, 1e-3)
    d1 = divhut(U, rng.normal(size=(3,) + shape)); d2 = divhut(U, rng.normal(size=(3,) + shape))
    recs.append((g1H, g2H, g1F + d1, g1F + d2, g1F, g2F))
R = np.array(recs); nb = 10; Bk = np.array_split(np.arange(len(R)), nb)
def stat(f):
    v = np.array([f(R[b]) for b in Bk]); return v.mean(), v.std(ddof=1)/np.sqrt(nb)
lz = stat(lambda r: r[:, 1].mean() + (r[:, 0]**2).mean())
dH = stat(lambda r: -r[:, 1].mean())
vH = stat(lambda r: (r[:, 0]**2).mean())
vF = stat(lambda r: (r[:, 2]*r[:, 3]).mean())
vF0 = stat(lambda r: (r[:, 4]**2).mean())
dFm = stat(lambda r: (r[:, 2]*r[:, 3]).mean() - (r[:, 1].mean() + (r[:, 0]**2).mean()))
diff = stat(lambda r: (r[:, 2]*r[:, 3]).mean() - (r[:, 0]**2).mean())
print(f"FLOW beta={beta} L={L} nsmear={nsm} rho={rho} configs={len(R)}  (logZ)''={lz[0]:.3f}+-{lz[1]:.3f}  "
      f"delta_H={dH[0]:.3f}+-{dH[1]:.3f}  Var_H={vH[0]:.3f}+-{vH[1]:.3f}  Var(h_F)={vF[0]:.3f}+-{vF[1]:.3f}  "
      f"[no-div E G'_F^2={vF0[0]:.3f}]  delta_F={dFm[0]:.3f}+-{dFm[1]:.3f}  delta_F-delta_H={diff[0]:.3f}+-{diff[1]:.3f}  "
      f"divH-sanity={sanity:.1e}  time={time.time()-t0:.0f}s", flush=True)
