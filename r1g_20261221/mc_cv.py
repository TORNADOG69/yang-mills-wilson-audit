# SU(2) heat bath (same conventions as vf-wt d_20261221/mc_rho1.py, copied).
# Measures for the spatial (0,1) plaquette deficit d_p: Var, E[Var(d_p | all but link U_0(x))] (exact vMF formula),
# one-step increment E(S0-S1)^2/Var, rho_1, and <d>.  Check only.
import numpy as np, sys
from scipy.special import ive
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
def qm(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def cj(a): return a*np.array([1,-1,-1,-1.])
L=int(sys.argv[1]); beta=float(sys.argv[2]); nsw=int(sys.argv[3])
U=np.zeros((4,L,L,L,L,4)); U[...,0]=1
sh=lambda A,mu,s: np.roll(A,-s,axis=mu)
par=np.indices((L,)*4).sum(0)%2
def staple(mu):
    S=np.zeros((L,)*4+(4,))
    for nu in range(4):
        if nu==mu: continue
        Un,Um=U[nu],U[mu]
        S+=qm(qm(sh(Un,mu,1),cj(sh(Um,nu,1))),cj(Un))
        b=sh(Un,nu,-1)
        S+=qm(qm(cj(sh(b,mu,1)),cj(sh(Um,nu,-1))),b)
    return S
def sample_a0(bk):
    a=np.empty_like(bk); todo=np.ones(bk.shape,bool)
    while todo.any():
        k=bk[todo]; x=rng.uniform(np.exp(-2*k),1.0)
        c=1+np.log(x)/k; acc=rng.uniform(size=k.shape)<np.sqrt(np.clip(1-c*c,0,1))
        idx=np.flatnonzero(todo); a.flat[idx[acc]]=c[acc]; todo.flat[idx[acc]]=False
    return a
def sweep():
    for mu in range(4):
        for p in (0,1):
            S=staple(mu)[par==p]; k=np.linalg.norm(S,axis=-1); V=S/k[:,None]
            a0=sample_a0(beta*k); v=rng.normal(size=(len(a0),3)); v/=np.linalg.norm(v,axis=1)[:,None]
            W=np.concatenate([a0[:,None],np.sqrt(1-a0**2)[:,None]*v],1)
            Unew=qm(W,cj(V)); X=U[mu]; X[par==p]=Unew; U[mu]=X
def Afun(k): return ive(2,k)/ive(1,k)
for _ in range(nsw//4): sweep()
s=dict(m=0,q=0,c=0,inc=0,cv=0,cvw=0)
for it in range(nsw):
    sweep()
    Wst=qm(qm(sh(U[1],0,1),cj(sh(U[0],1,1))),cj(U[1]))   # plaquette (0,1) = U0(x) * Wst
    d=1-qm(U[0],Wst)[...,0]
    St=staple(0); k=np.linalg.norm(St,axis=-1); kap=beta*k
    # Re(u W)=<u,conj W>, Re(u St)=<u,conj St>; cos phi=<W,St>/|St|
    cphi=(Wst*St).sum(-1)/k; a=Afun(kap)
    Vpar=1-a*a-3*a/kap; Vperp=a/kap
    cv=cphi**2*Vpar+(1-cphi**2)*Vperp
    d1=np.roll(d,-1,axis=3)
    s['m']+=d.mean(); s['q']+=(d*d).mean(); s['c']+=(d*d1).mean(); s['inc']+=((d-d1)**2).mean()
    s['cv']+=cv.mean(); s['cvw']+=np.minimum(Vpar,Vperp).mean()
for x in s: s[x]/=nsw
var=s['q']-s['m']**2
print(f"L={L} beta={beta} sweeps={nsw}: <d>={s['m']:.4e} (3/4b={0.75/beta:.4e}) Var={var:.4e} b^2Var={beta**2*var:.3f}")
print(f"  rho1={(s['c']-s['m']**2)/var:.4f}  Inc/Var=E(S0-S1)^2/Var={s['inc']/var:.4f} (=2(1-rho1))")
print(f"  E Var(d|rest)={s['cv']:.4e} ratio Var/EVarcond={var/s['cv']:.2f}; worst-direction E Vmin={s['cvw']:.4e}; bound Vpar(6b)={1-Afun(6*beta)**2-3*Afun(6*beta)/(6*beta):.4e}")
