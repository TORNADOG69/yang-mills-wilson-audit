#!/usr/bin/env python3
"""Best possible bound in the class 'X supported on bulk direction-1 links' (any Jacobian):
   inf_X Var(h_X) = Var(E[f | O]),  f = d_alpha(-beta S) at alpha=0,  O = all links except bulk direction-1 links,
because E[div_rho X | O] = 0 for every such X.  So delta* = Var(E[f|O]) - (logZ)''.
Estimate Var(E[f|O]) from above by <f, K^m f>, K = P0 P1 P0 (exact heat bath on parity-p direction-1 links = orthogonal
projections), decreasing in m.  Reported paired with H:  delta*_m = delta_H + (<f,K^m f> - E[G'_H^2]).
Usage: python3 -I rev3.py BETA L OUTER SEED"""
import sys, os, numpy as np, time
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
src = open(os.path.join(here, 'sf_pt.py')).read().split('kinds = [')[0]
beta_, L_, outer, seed_ = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
sys.argv = ['sf_pt.py', beta_, L_, L_, '0', '0', seed_]
exec(src)
ms = [m for m in [0, 1, 2, 4, 8, 16, 32] if m <= int(os.environ.get('MMAX', '32'))]; NR = int(os.environ.get('NR', '4'))
t0 = time.time()
for _ in range(300): sweep()
YB = frame('B')
def f_of(): return derivs(YB, 1e-3)[0]
recs = []
for i in range(outer):
    sweep(); sweep()
    g1H, g2H, _, _ = derivs(frame('H'), 1e-3)
    keep = U[1].copy(); f0 = f_of(); F = np.zeros((NR, len(ms)))
    for r in range(NR):
        U[1] = keep.copy(); F[r, 0] = f0; m = 0
        for j, mt in enumerate(ms[1:]):
            while m < mt:
                heatbath(1, 0); heatbath(1, 1); heatbath(1, 0); m += 1
            F[r, j + 1] = f_of()
    U[1] = keep
    pair = [(F[:, j].sum()**2 - (F[:, j]**2).sum())/(NR*(NR - 1)) for j in range(len(ms))]   # -> <f,K^{2m}f>
    recs.append([g1H, g2H] + list(F[:, :].mean(0)*f0) + pair)
R = np.array(recs); nb = 10; Bk = np.array_split(np.arange(len(R)), nb)
def stat(fn):
    v = np.array([fn(R[b]) for b in Bk]); return fn(R), v.std(ddof=1)/np.sqrt(nb)
dH = stat(lambda r: -r[:, 1].mean()); lz = stat(lambda r: r[:, 1].mean() + (r[:, 0]**2).mean())
out = f'FLOOR beta={beta} L={L} outer={len(R)} delta_H={dH[0]:.3f}+-{dH[1]:.3f} (logZ)\'\'_H={lz[0]:.3f}+-{lz[1]:.3f} |'
for j, m in enumerate(ms):
    c = stat(lambda r: r[:, 2 + j].mean()); k = 2 + len(ms) + j
    dd = stat(lambda r: -r[:, 1].mean() + r[:, 2 + j].mean() - (r[:, 0]**2).mean())
    d2 = stat(lambda r: -r[:, 1].mean() + r[:, k].mean() - (r[:, 0]**2).mean())
    out += f' m={m}: <fK^mf>={c[0]:.3f} d*<={dd[0]:.3f}+-{dd[1]:.3f}, 2m: <fK^2mf>={r_[0] if False else R[:, k].mean():.3f} d*<={d2[0]:.3f}+-{d2[1]:.3f} ;\n'
print(out, flush=True); print('time', time.time() - t0)
