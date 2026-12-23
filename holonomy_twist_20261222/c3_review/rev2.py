#!/usr/bin/env python3
"""Direct E[G''] of the TRUE flow for frame F_n, vs the identity-based delta_F = Var(h) - (logZ)''_H.
G''_flow = G''_frozen(Y) + D(-beta S)[Ydot] + X.grad divX,  Ydot = X.grad Y.
Usage: python3 -I rev2.py BETA L SWEEPS SEED NSMEAR [NPROBE_DIV]"""
import sys, os, numpy as np, time
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
src = open(os.path.join(here, 'sf_flow.py')).read()
head = src.split('t0 = time.time(); therm')[0]
npr = int(sys.argv[6]) if len(sys.argv) > 6 else 0
sys.argv = sys.argv[:6]
__file__ = os.path.join(here, 'sf_flow.py')
exec(head)
t0 = time.time()
for _ in range(300): sweep()
s = 1e-3
def moved(V, Y, e):
    Vn = V.copy(); Yb = np.where(bulk[None], Y[1:], 0.0); Vn[1] = qmul(qexp_im(e*np.concatenate([np.zeros((1,)+shape), Yb])), V[1]); return Vn
recs = []
for i in range(sweeps):
    sweep()
    YH = frame('H'); g1H, g2H, _, _ = derivs(YH, 1e-3)
    YF = Yflow(U); g1F, g2F, _, _ = derivs(YF, 1e-3)
    Up, Um = moved(U, YF, s), moved(U, YF, -s)
    Yd = (Yflow(Up) - Yflow(Um))/(2*s); Yd[:, 0] = 0; Yd[:, T] = 0
    gp = G_of(qmul(qexp_im(s*Yd), U[1])); gm = G_of(qmul(qexp_im(-s*Yd), U[1]))
    t2 = (gp - gm)/(2*s)
    z = rng.normal(size=(3,) + shape)
    t3 = (divhut(Up, z) - divhut(Um, z))/(2*s)
    d1 = divhut(U, rng.normal(size=(3,) + shape)); d2 = divhut(U, rng.normal(size=(3,) + shape))
    dm = np.mean([divhut(U, rng.normal(size=(3,) + shape)) for _ in range(npr)]) if npr else np.nan
    recs.append((g1H, g2H, g1F, g2F, t2, t3, d1, d2, dm))
R = np.array(recs); nb = 10; Bk = np.array_split(np.arange(len(R)), nb)
def stat(f):
    v = np.array([f(R[b]) for b in Bk]); return f(R), v.std(ddof=1)/np.sqrt(nb)
fmt = lambda p: f'{p[0]:.3f}+-{p[1]:.3f}'
lzH = stat(lambda r: r[:, 1].mean() + (r[:, 0]**2).mean())
dH = stat(lambda r: -r[:, 1].mean())
dFdir = stat(lambda r: -(r[:, 3] + r[:, 4] + r[:, 5]).mean())
dFfroz = stat(lambda r: -r[:, 3].mean())
t2s = stat(lambda r: r[:, 4].mean()); t3s = stat(lambda r: r[:, 5].mean())
vh = stat(lambda r: ((r[:, 2] + r[:, 6])*(r[:, 2] + r[:, 7])).mean())
dFid = stat(lambda r: ((r[:, 2] + r[:, 6])*(r[:, 2] + r[:, 7])).mean() - r[:, 1].mean() - (r[:, 0]**2).mean())
lzF = stat(lambda r: (r[:, 3] + r[:, 4] + r[:, 5]).mean() + ((r[:, 2] + r[:, 6])*(r[:, 2] + r[:, 7])).mean())
idgap = stat(lambda r: (r[:, 3] + r[:, 4] + r[:, 5]).mean() + ((r[:, 2] + r[:, 6])*(r[:, 2] + r[:, 7])).mean() - r[:, 1].mean() - (r[:, 0]**2).mean())
divpart = stat(lambda r: ((r[:, 2] + r[:, 6])*(r[:, 2] + r[:, 7])).mean() - (r[:, 2]**2).mean())
meanh = stat(lambda r: (r[:, 2] + r[:, 6]).mean())
print(f'REV2 beta={beta} L={L} n={nsm} configs={len(R)} delta_H={fmt(dH)} delta_F(direct G\'\')={fmt(dFdir)} '
      f'[frozen only {fmt(dFfroz)}, Ydot term {fmt(t2s)}, X.grad divX {fmt(t3s)}]  delta_F(identity)={fmt(dFid)}  '
      f'(logZ)\'\'_H={fmt(lzH)} (logZ)\'\'_F={fmt(lzF)} gap={fmt(idgap)}  Var(h_F)={fmt(vh)} divpart={fmt(divpart)} E[h]={fmt(meanh)}', flush=True)
if npr:
    dmv = R[:, 8]; print(f'   div X (mean of {npr} probes): mean {dmv.mean():.4f} std {dmv.std():.4f}; corr(g1F, divX) {np.corrcoef(R[:,2], dmv)[0,1]:.3f}; '
                       f'2E[g1F divX]={2*(R[:,2]*dmv).mean():.3f}', flush=True)
print('time', time.time() - t0, flush=True)
