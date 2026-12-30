import numpy as np
from scipy.special import iv
u=iv(2,1.0)/iv(1,1.0); w=4*u**6; B=np.e*60
items=[(180,10,20),(240,12,24),(3276,14,28),(6816,16,32),(20292*3,18,36)]
def Dfun(T,x): return sum(c*4*u**A*np.exp(x*L)*(1+T)**(L-1) for c,A,L in items)+1e-4*np.exp(x*20)*(1+T)**19
def Stree(x,D):
    r=B*w*np.exp(12*x)*(1+D)**12; return 12*w*np.exp(12*x)*(1+D)**12/(1-r) if r<1 else np.inf
for mu in [0,.01,.02,.03,.04]:
    best=None
    for a in np.linspace(.01,.15,1401):
        x=a+mu; D=Dfun(a,x); T=Stree(x,D)+D
        if best is None or a-T>best[0]: best=(a-T,a,D,T)
    s,a,D,T=best
    # budget for D alone: largest D with Stree(x,D)+D<=a
    x=a+mu; Ds=np.linspace(0,a,20001); ok=[d for d in Ds if Stree(x,d)+d<=a]
    print(f"mu {mu:.2f} a {a:.3f} D_est {D:.4f} T {T:.4f} slack {s:.4f} certified-D budget {max(ok) if ok else None:.4f}")
