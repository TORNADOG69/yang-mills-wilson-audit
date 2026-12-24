# two-sided Jacobian-1 frames: U_1(x) -> exp(eps s Z(x)) U_1(x) exp(eps (1-s) Z(x+1)), Z independent of direction-1 links
import sys, numpy as np, time
argv = sys.argv; beta_, L_, sweeps_, seed_ = argv[1], argv[2], int(argv[3]), argv[4]
sys.argv = ['sf_pt.py', beta_, L_, L_, '0', '0', seed_]
src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'sf_pt.py')).read().split('kinds = [')[0]
exec(src)
def derivs2(Z, s, h=1e-3):
    g = []
    Zr = sh(Z, 1, 1)
    for e in (-h, 0.0, h):
        U1 = qmul(qmul(qexp_im(e*s*Z), U[1]), qexp_im(e*(1 - s)*Zr))
        g.append(G_of(U1))
    return (g[2] - g[0])/(2*h), (g[2] + g[0] - 2*g[1])/h**2
t0 = time.time()
for _ in range(300): sweep()
# sanity: boundary slice T maps to alpha+eps exactly for any s
Z = frame('H'); Zr = sh(Z, 1, 1)
U1 = qmul(qmul(qexp_im(0.3*0.5*Z), U[1]), qexp_im(0.3*0.5*Zr))
th = 0.3/L; assert np.allclose(U1[:, T], np.array([np.cos(th), 0, 0, np.sin(th)])[:, None, None, None]) and np.allclose(U1[:, 0], U[1][:, 0])
ss = [1.0, 0.75, 0.5]
d1s = {s: [] for s in ss}; d2s = {s: [] for s in ss}
for _ in range(sweeps_):
    sweep(); Z = frame('H')
    for s in ss:
        a, b = derivs2(Z, s); d1s[s].append(a); d2s[s].append(b)
nb = 10; per = sweeps_//nb
for s in ss:
    g1 = np.array(d1s[s]); g2 = np.array(d2s[s])
    bm = np.array([g2[i*per:(i+1)*per].mean() for i in range(nb)]); m0 = np.array([(g1[i*per:(i+1)*per]**2).mean() for i in range(nb)])
    se = lambda z: z.std(ddof=1)/np.sqrt(nb)
    print(f"beta={beta} L={L} s={s}: delta=-E[G'']={-bm.mean():.4f}+-{se(bm):.4f}  E[G'^2]={m0.mean():.3f}+-{se(m0):.3f}  logZ''={bm.mean()+m0.mean():.3f}+-{np.hypot(se(bm),se(m0)):.3f}")
print(f"time {time.time()-t0:.0f}s", flush=True)
