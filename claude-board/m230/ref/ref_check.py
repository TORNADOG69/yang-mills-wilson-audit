# Referee rerun of avg_check.py: estimate MC error of D = E[X^2 S]-E[(XS)^2] with self-normalised IS,
# via batch means over independent seeds; report ESS. Same model as ../avg_check.py.
import numpy as np, sys
s0=np.eye(2,dtype=complex); s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def haar(rng,n):
    q=rng.normal(size=(n,4)); q/=np.linalg.norm(q,axis=1,keepdims=True)
    return np.einsum('ni,ijk->njk',q,np.stack([s0,1j*s[0],1j*s[1],1j*s[2]]))
def expm(c):
    th=np.linalg.norm(c); n=c/th
    return np.cos(th/2)*s0+1j*np.sin(th/2)*sum(n[i]*s[i] for i in range(3))
def action(L,beta):
    h,v=L[:6].reshape(2,3,*L.shape[1:]),L[6:].reshape(3,2,*L.shape[1:]); S=0
    dag=lambda A: np.conj(np.swapaxes(A,-1,-2))
    for x in range(2):
        for y in range(2):
            P=h[x,y]@v[x+1,y]@dag(h[x,y+1])@dag(v[x,y]); S=S+beta*(1-np.real(np.trace(P,axis1=-2,axis2=-1))/2)
    return S
dirs=np.random.default_rng(7).normal(size=(12,3))
def run(beta,seed,N,eps=1e-3):
    rng=np.random.default_rng(seed); L=np.stack([haar(rng,N) for _ in range(12)])
    S0=action(L,beta); w=np.exp(-(S0-S0.min())); 
    sh=lambda t: np.stack([np.einsum('jk,nkl->njl',expm(t*dirs[e]),L[e]) for e in range(12)])
    Sp,Sm=action(sh(eps),beta),action(sh(-eps),beta)
    d1=(Sp-Sm)/(2*eps); d2=(Sp-2*S0+Sm)/eps**2
    ess=w.sum()**2/(w**2).sum(); w=w/w.sum()
    a=(w*d2).sum(); b=(w*d1**2).sum()
    return a,b,ess
N=int(sys.argv[1]) if len(sys.argv)>1 else 50000
for beta in (1.0,2.4,4.0):
    R=np.array([run(beta,100+k,N) for k in range(8)])
    D=R[:,0]-R[:,1]; rel=D/R[:,1]
    print(f"beta {beta}: E[X2S]={R[:,0].mean():.3f}+-{R[:,0].std(ddof=1)/np.sqrt(8):.3f}  E[(XS)^2]={R[:,1].mean():.3f}+-{R[:,1].std(ddof=1)/np.sqrt(8):.3f}  "
          f"rel diff mean {rel.mean():+.4f} se {rel.std(ddof=1)/np.sqrt(8):.4f} (per-batch sd {rel.std(ddof=1):.4f})  ESS/batch {R[:,2].mean():.0f} of {N}")
