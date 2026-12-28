"""constant in E2 step 4: walk on spheres in |Im|<1 minus real slits r<=|x|<=pi, from real point x0; value |x| on slits.
For start x0 also allow the direct bound |x0|. Print min over x0 of max(X(x0),|x0|)."""
import numpy as np
rng=np.random.default_rng(5)
def X(x0,r,n=60000):
    x=np.full(n,x0);y=np.zeros(n);act=np.arange(n);v=np.zeros(n)
    for _ in range(500):
        if len(act)==0:break
        a=np.abs(x[act]);Y=np.abs(y[act]); dx=np.where(a<r,r-a,np.where(a>np.pi,a-np.pi,0)); ds=np.hypot(dx,Y); de=1-Y; d=np.minimum(ds,de)
        s=d<1e-5; j=act[s]; v[j]=np.where(ds[s]<=de[s],np.abs(x[j]),0)
        k=act[~s];t=rng.uniform(0,2*np.pi,len(k));x[k]+=d[~s]*np.cos(t);y[k]+=d[~s]*np.sin(t);act=k
    return v.mean(),v.std()/n**.5
for r in (.4,.56,.7):
    L=[(x0,)+X(x0,r) for x0 in np.linspace(0,r*.98,8)]
    print(r,[(round(a,2),round(b,3)) for a,b,_ in L],'min max',round(min(max(a,b) for a,b,_ in L),3),'+-',round(max(e for *_,e in L),4))
