# Cross-validated lower bound for the Hamming-DS quantity D = (1/|Λ|) Σ_{y free in ∂Λ} sup_r Σ_x TV_x.
# On half 1 choose, per boundary link y: the rotation r, and per x a test set A_x = {<u_x, m_x> > t_x} (t from a grid) or the mean test;
# on half 2 estimate Σ_x (P'(A_x) − P(A_x)) linearly, block jackknife on the total. Null: LW circularly shifted by NS/2.
import numpy as np, sys
cls=np.load('bnd_cls.npy'); free=(cls=='free')
T=np.linspace(-0.9,0.9,10)
def run(s,shift):
    D=np.load(f'ds_b3.0_s{s}.npz'); U=D['U'].astype(float); LW=D['LW'].astype(float); NS,nx,_=U.shape; ny,nr=LW.shape[1:]
    if shift: LW=np.roll(LW,NS//2,axis=0)
    h=NS//2; U1,U2=U[:h],U[h:]
    tot=0; var=0; nb=10; b2=(NS-h)//nb
    for i in np.where(free)[0]:
        best=None
        for r in range(nr):
            lw=LW[:,i,r]; w=np.exp(lw-lw.max())
            if w.sum()**2/(w**2).sum()<300: continue
            w1=w[:h]/w[:h].sum()
            d1=(w1[:,None,None]*U1).sum(0)-U1.mean(0); m=d1/np.maximum(np.linalg.norm(d1,axis=1,keepdims=True),1e-12)
            p1=(U1*m[None]).sum(2)                         # (h,nx) projections
            # choose per x the best threshold set (or mean test) on half 1
            gains=np.array([((p1>t)*w1[:,None]).sum(0)-(p1>t).mean(0) for t in T])   # (nt,nx)
            meang=((p1*w1[:,None]).sum(0)-p1.mean(0))/2
            g=np.vstack([gains,meang[None]]); j=g.argmax(0); score=g.max(0).sum()
            if best is None or score>best[0]: best=(score,r,m,j)
        if best is None: continue
        _,r,m,j=best
        lw=LW[h:,i,r]; w=np.exp(lw-lw.max())
        p2=(U2*m[None]).sum(2)
        F=np.where(j[None]<len(T),(p2>T[np.minimum(j,len(T)-1)][None]).astype(float),p2/2)   # per-x test function in [-1/2,1] scale: TV >= E'f - Ef for f∈[0,1]; mean test uses <u,m>/2 ∈[-1/2,1/2]
        Fb=F[:nb*b2].reshape(nb,b2,nx).sum(2); Wb=w[:nb*b2].reshape(nb,b2)
        def est(keep): return (Wb[keep]*Fb[keep]).sum()/Wb[keep].sum()-Fb[keep].mean()
        e=est(np.ones(nb,bool)); jk=np.array([est(np.arange(nb)!=b) for b in range(nb)])
        tot+=e; var+=(nb-1)/nb*((jk-jk.mean())**2).sum()
    return tot/nx, np.sqrt(var)/nx, NS
for s in sys.argv[1:]:
    a=run(s,False); b=run(s,True)
    print(f"seed {s} (NS={a[2]}): D_free >= {a[0]:.3f} ± {a[1]:.3f}   [null {b[0]:.3f} ± {b[1]:.3f}]   3σ-safe {a[0]-3*a[1]:.3f}",flush=True)
