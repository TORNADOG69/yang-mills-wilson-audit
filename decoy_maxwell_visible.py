"""E27: share a(S) of the cut forecast of f seen by the cut links strictly inside |x|<s, free Maxwell (upper bound over ALL codes in the box)."""
import sys, itertools; a0=sys.argv; sys.argv=["x",a0[1]]; sys.path.insert(0,".")
from maxwell_forecast_ratio_20261230 import *
def cut(s):
    out=[]
    for mu,nu in itertools.combinations((1,2,3),2):
        r=[(0,)]+[range(-s+1,s-(1 if a in (mu,nu) else 0)) for a in (1,2,3)]
        out+=[(x,mu,nu) for x in itertools.product(*r)]
    return out
for q in a0[2:]:
    i,s=map(int,q.split(',')); P,h=src(i); S=cut(s); G=cov(S,S,D0); X=cov(S,P,D1)
    ev,V=np.linalg.eigh(G); ok=ev>1e-9*ev[-1]; Y=V[:,ok].T@X/np.sqrt(ev[ok])[:,None]; K=Y.T@Y
    print("i=%d s=%d share seen a=%.5f (%d plaquettes)"%(i,s,2*np.einsum('a,ab,b,ab->',h,K,h,K)/F(i),len(S)),flush=True)
