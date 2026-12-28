import numpy as np
from scipy.special import iv
rng=np.random.default_rng(7)
def qm(x,y):
    a0,a1,a2,a3=x[...,0],x[...,1],x[...,2],x[...,3]; b0,b1,b2,b3=y[...,0],y[...,1],y[...,2],y[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
qc=lambda x: x*np.array([1,-1,-1,-1])
def haar(n): g=rng.normal(size=(n,4)); return g/np.linalg.norm(g,axis=1,keepdims=True)
def vmf(k,n):
    out=[];
    while sum(len(o) for o in out)<n:
        h=haar(4*n); acc=rng.random(4*n)<np.exp(k*(h[:,0]-1)); out.append(h[acc])
    return np.concatenate(out)[:n]
a=lambda k: iv(3,k)/iv(1,k)
worst=0
for trial in range(4):
    R1,R2=haar(1)[0],haar(1)[0]
    S=[rng.normal(size=4) for _ in range(3)]; S=[s/np.linalg.norm(s)*4.0 for s in S]
    ks=[np.linalg.norm(s) for s in S]; Sh=[s/np.linalg.norm(s) for s in S]
    n=1000000
    U=[qm(vmf(k,n),qc(sh)[None,:]) for k,sh in zip(ks,Sh)]   # U = X Sh^{-1}, density exp(k (U Sh)_0)
    W=qm(qm(qm(qm(np.broadcast_to(R1,(n,4)),U[0]),U[1]),np.broadcast_to(R2,(n,4))),U[2])
    mc=np.mean((2*W[:,0])**2-1); se=np.std((2*W[:,0])**2-1)/np.sqrt(n)
    O=qm(qm(qm(qm(R1,qc(Sh[0])),qc(Sh[1])),R2),qc(Sh[2]))
    pred=np.prod([a(k) for k in ks])*((2*O[0])**2-1)
    print(f"trial {trial}: MC {mc:+.5f} +- {se:.5f}  formula {pred:+.5f}  (Pi a = {np.prod([a(k) for k in ks]):.5f})")
