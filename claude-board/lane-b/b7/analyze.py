import numpy as np, glob, sys
from scipy.integrate import quad
rng=np.random.default_rng(0)
def haar_tail(t,g): return quad(lambda x:(2/np.pi)*np.sqrt(1-x*x),t,1)[0] if g=='su2' else np.arccos(t)/np.pi
for f in sorted(glob.glob('infl_*.npy')):
    g=f.split('_')[1]; r=np.load(f); m,e,fm=r[:,0],r[:,1],r[:,2]; faces=r[:,3:].ravel()
    def infl(sel):
        if sel.sum()<6: return np.nan,np.nan
        v=lambda idx: np.var(m[idx],ddof=1)-np.mean(e[idx]**2)
        idx=np.where(sel)[0]; base=v(idx)
        bs=[v(rng.choice(idx,idx.size)) for _ in range(400)]
        return base,np.std(bs)
    print(f"== {f}: NBC={len(m)}; single-face loop: mean {faces.mean():+.3f} (Haar 0), P(>0.5)={np.mean(faces>0.5):.3f} (Haar {haar_tail(0.5,g):.3f}), P(>0.8)={np.mean(faces>0.8):.3f} (Haar {haar_tail(0.8,g):.3f})")
    a,da=infl(np.ones(len(m),bool)); print(f"   all bcs: influence^2 = {a:.2e} +- {da:.1e}")
    for tau in [0.2,0.4,0.6,0.8]:
        sel=fm<=tau; z=1-sel.mean(); zh=1-(1-haar_tail(tau,g))**6
        b,db=infl(sel); print(f"   tau={tau}: frac ordered z~{z:.2f} (Haar-indep {zh:.2f}); disordered n={sel.sum()}: influence^2 = {b:.2e} +- {db:.1e}")
