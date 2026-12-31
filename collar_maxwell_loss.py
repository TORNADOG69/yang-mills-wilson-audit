"""E28, free Maxwell: largest squared correlation between ANY gauge-invariant code on cut links strictly inside |x|<r and the collar of the box w=s (all closed loops of the collar).
For a Gaussian field the sup over all centred functions is the first canonical correlation^2 (attained by a linear code). Also the loss of the local quadratic shear."""
import sys, itertools; a0=sys.argv; sys.argv=["x","0"]; sys.path.insert(0,".")
from maxwell_forecast_ratio_20261230 import *
def cut(s):
    out=[]
    for mu,nu in itertools.combinations((1,2,3),2):
        r=[(0,)]+[range(-s+1,s-(1 if a in (mu,nu) else 0)) for a in (1,2,3)]
        out+=[(x,mu,nu) for x in itertools.product(*r)]
    return out
def half(G):
    ev,V=np.linalg.eigh(G); ok=ev>1e-9*ev[-1]; return V[:,ok]/np.sqrt(ev[ok])
for q in a0[1:]:
    r,s=map(int,q.split(',')); Z=cut(r); S=surface(s,s); B=loops(S,s,s)
    K=half(cov(Z,Z,D0)).T@cov(Z,S,D0)@B@half(B.T@cov(S,S,D0)@B)
    c=np.linalg.svd(K,compute_uv=False); print("code r=%d box s=w=%d: max loss=%.4f  next=%.4f  shear f at the cut: loss=%.2e"%(r,s,c[0]**2,c[4]**2,PE(0,s,s)[0]/F(0)),flush=True)
