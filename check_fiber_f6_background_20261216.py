#!/usr/bin/env python3
"""F6 (#97 pivot-weight bound) at an arbitrary coarse background. Three lines, about 60 s, numpy + scipy."""
import numpy as np, time
rng=np.random.default_rng(7)
def haar(n): q=rng.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def qm(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def w(a,V):
    va=(a*V).sum(-1); D=va**2-(a*a).sum(-1)+4
    out=np.zeros(a.shape[:-1]); ok=D>0
    sD=np.sqrt(np.where(ok,D,0))
    for s in (1,-1):
        x=va+s*sD; good=ok&(x>0)
        out+=np.where(good,np.maximum(x,0)**3/(4*np.where(ok,sD,1)),0)
    return out
# 1. w is the direction density of a+2P (P Haar) at V, for random V reachable from a
capang=0.12; capmeas=(capang-np.sin(capang)*np.cos(capang))/np.pi
worst=0
for trial in range(6):
    a=sum(haar(1)[0] for _ in range(14))*rng.uniform(0.1,0.3)
    s0=a+2*haar(1)[0]; V=s0/np.linalg.norm(s0)
    hit=0; N=0
    for _ in range(4):
        P=haar(2_500_000); S=a+2*P; d=S/np.linalg.norm(S,axis=1,keepdims=True)
        hit+=(d@V>np.cos(capang)).sum(); N+=len(P)
    frac=hit/N/capmeas; wf=w(a[None],V[None])[0]
    worst=max(worst,abs(frac/wf-1)); print(f"  V0={V[0]:+.2f} |a|={np.linalg.norm(a):4.2f} MC density {frac:7.3f} formula {wf:7.3f}")
print("line 1 density identity, worst rel diff", round(worst,3), "PASS" if worst<0.06 else "FAIL")
# 2. with pivot, crossing links and one side random, the direction of Sigma is uniform on S^3 (so E[w] = 1 at every V)
from scipy.stats import kstest
for m,nk in ((0,7),(1,6),(2,4)):
    n=400_000; I=haar(1)[0]; V=haar(1)[0]
    S=2*haar(n)
    for k in range(7):
        C=haar(n)
        S+= qm(np.broadcast_to(I,(n,4)),C)+qm(C,haar(n)) if k<nk else 2*C
    t=(S/np.linalg.norm(S,axis=1,keepdims=True))@V
    F=lambda t:(t*np.sqrt(1-t*t)+np.arcsin(t))/np.pi+0.5
    p=kstest(t,F).pvalue; print(f"line 2 m={m}: direction vs uniform S^3 at random V, KS p = {p:.3f}", "PASS" if p>1e-3 else "FAIL")
# 3. pointwise envelope w <= 2048/sqrt(D) uniform in V
n=2_000_000; V=haar(n); a=sum(haar(n) for _ in range(14))*rng.uniform(0,1,(n,1))
va=(a*V).sum(-1); D=va**2-(a*a).sum(-1)+4; ok=D>1e-12
r=(w(a,V)[ok]*np.sqrt(D[ok])/2048).max(); print("line 3 max w sqrt(D)/2048 over random V, a:", round(r,4), "PASS" if r<=1 else "FAIL")
