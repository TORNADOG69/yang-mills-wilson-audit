"""E27 Theorem 1: random contractions/projections. h unit, z unit code, Q projection; least |Qy|^2 over |y|<=1 with <y,z>=<h,z>."""
import numpy as np
r=np.random.default_rng(1); worst=1; sharp=0
def least(Q,z,al):   # y=al z+v, v _|_ z, |v|^2<=1-al^2 ; dual over tau
    n=len(z); best=-1
    for t in np.concatenate([[0],np.logspace(-9,4,400)]):
        U=Q+t*np.eye(n); w=np.linalg.pinv(U)@z if t==0 else np.linalg.solve(U,z); d=z@w
        if t==0 and np.linalg.norm(U@w-z)>1e-8: continue
        best=max(best,al*al/d-t)
    return max(best,0)
for k in range(400):
    n=r.integers(2,9); m=r.integers(1,n+1); B=np.linalg.qr(r.normal(size=(n,n)))[0][:,:m]; Q=B@B.T
    z=r.normal(size=n)+3*r.random()*B@r.normal(size=m); z/=np.linalg.norm(z); h=z*r.random()*6+r.normal(size=n); h/=np.linalg.norm(h)
    if h@z<0: h=-h
    a=min((h@z)**2,1.); ka=min(z@Q@z,1.); b=max(np.sqrt(a*ka)-np.sqrt((1-a)*(1-ka)),0)**2 if a+ka>1 else 0
    M=least(Q,z,np.sqrt(a)); assert M>=b-2e-3,(M,b); assert h@Q@h>=b-1e-9
    if m==1 and b>0: sharp=max(sharp,abs(M-b))
print("400 cases pass; rank-one Q attains the bound to",sharp)
