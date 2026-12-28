"""E2 checks. (1) harmonic measure w(x) of the slit [pi/2,3pi/2] in the strip 0<Re p<2pi, by walk on spheres; lower bound w(x)/x.
(2) disc lower bound in closed form. (3) free lattice scalar, continuous time: E(p) >= c0 w(p1)."""
import numpy as np
rng=np.random.default_rng(3); P=np.pi
def w(x0,n=100000):
    x=np.full(n,x0);y=np.zeros(n);act=np.arange(n);hit=np.zeros(n,bool)
    for _ in range(600):
        if len(act)==0:break
        X=x[act];Y=y[act]
        ds=np.hypot(np.maximum(np.abs(X-P)-P/2,0),Y); de=np.minimum(X,2*P-X); d=np.minimum(ds,de)
        s=d<1e-6; hit[act[s]]=ds[s]<=de[s]
        k=~s; a=rng.uniform(0,2*P,k.sum()); x[act[k]]+=d[k]*np.cos(a); y[act[k]]+=d[k]*np.sin(a); act=act[k]
    return hit.mean(),(hit.mean()*(1-hit.mean())/n)**.5
for x in (.02,.05,.1,.3,.6,1.,1.3,1.5):
    a,e=w(x); print('x=%.2f w=%.4f(%.4f) w/x=%.3f'%(x,a,e,a/x), ' free massless E/ (E(pi/2) w)=%.3f'%(2*np.sin(x/2)/(2**.5*a)))
