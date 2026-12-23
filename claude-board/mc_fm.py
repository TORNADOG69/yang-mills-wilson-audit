#!/usr/bin/env python3
"""FM test: 4D SU(2) Wilson on L^4 conditioned on decimation block spins V_{X,mu} = U_{2X,mu} U_{2X+mu,mu}
(coarse lines: links (x,mu) with x_nu even for all nu != mu). Background: 'triv' (V=1), 'typ' (V from a thermalized
unconstrained config), 'toron' (V_{X,1} = V_{X,2} = exp(i pi/8 sigma3), others 1), or 'free' (no constraint).
Measures connected correlations of slice sums of spatial plaquettes on odd (fluctuation-only) time slices.
Usage: mc_fm.py BETA L SWEEPS SEED BG"""
import sys, numpy as np, time
beta=float(sys.argv[1]); L=int(sys.argv[2]); sweeps=int(sys.argv[3]); seed=int(sys.argv[4]); bg=sys.argv[5]
rng=np.random.default_rng(seed); shape=(L,)*4; par=np.indices(shape).sum(0)%2
idx=np.indices(shape)
def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def cj(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def S(a,mu,d): return np.roll(a,-d,axis=1+mu)
U=np.zeros((4,4)+shape); U[:,0]=1.0
def staple(mu):
    A=np.zeros((4,)+shape)
    for nu in range(4):
        if nu==mu: continue
        A+=mul(mul(S(U[nu],mu,1),cj(S(U[mu],nu,1))),cj(U[nu]))
        Ub=S(U[nu],nu,-1); A+=mul(mul(cj(S(Ub,mu,1)),cj(S(U[mu],nu,-1))),Ub)
    return A
# masks
line=[np.all([(idx[nu]%2==0) for nu in range(4) if nu!=mu],axis=0) for mu in range(4)]
first=[line[mu]&(idx[mu]%2==0) for mu in range(4)]          # a links at 2X
second=[line[mu]&(idx[mu]%2==1) for mu in range(4)]         # b links at 2X+mu
constrained = bg!='free'
def heatbath(mu,p):
    A=staple(mu); Ab=cj(A); k=np.sqrt((Ab**2).sum(0)); mask=(par==p)
    if constrained: mask&=~line[mu]
    kk=beta*k[mask]; n=Ab[:,mask]/k[mask]
    x=np.empty(kk.size); todo=np.arange(kk.size)
    while todo.size:
        u=rng.random(todo.size); kt=kk[todo]
        xt=1+np.log1p(-u*(-np.expm1(-2*kt)))/kt
        acc=rng.random(todo.size)<np.sqrt(np.clip(1-xt**2,0,1))
        x[todo[acc]]=xt[acc]; todo=todo[~acc]
    v=rng.normal(size=(3,kk.size)); v/=np.linalg.norm(v,axis=0)
    new=mul(np.vstack([x,np.sqrt(1-x**2)*v]),n)
    for c in range(4): Uc=U[mu,c]; Uc[mask]=new[c]
def pair_update(mu,V,eps=0.6,hits=4):
    A=staple(mu); fa=first[mu]; fb=np.roll(fa,1,axis=mu)  # b sites = a sites shifted +mu
    Aa=A[:,fa]; Ab_=A[:,fb]; a=U[mu][:,fa]; Vm=V[mu][:,fa]
    for h in range(hits):
        n=a.shape[1]; w=rng.normal(size=(3,n)); w/=np.linalg.norm(w,axis=0); th=rng.uniform(-eps,eps,n)
        R=np.vstack([np.cos(th),np.sin(th)*w]); a2=mul(R,a)
        b=mul(cj(a),Vm); b2=mul(cj(a2),Vm)
        dS=beta*(mul(a2,Aa)[0]-mul(a,Aa)[0]+mul(b2,Ab_)[0]-mul(b,Ab_)[0])
        acc=np.log(rng.random(n))<dS; a=np.where(acc[None],a2,a)
    b=mul(cj(a),Vm)
    for c in range(4):
        Uc=U[mu,c]; Uc[fa]=a[c]; Uc[fb]=b[c]
def sweep(V):
    for mu in range(4):
        for p in (0,1): heatbath(mu,p)
        if constrained: pair_update(mu,V)
# background
V=np.zeros((4,4)+shape); V[:,0]=1.0
if bg=='typ':
    constrained=False
    for _ in range(300): sweep(None)
    for mu in range(4):
        prod=mul(U[mu],S(U[mu],mu,1)); V[mu]=prod
    constrained=True
elif bg=='toron':
    th=np.pi/8
    for mu in (1,2): V[mu,0]=np.cos(th); V[mu,3]=np.sin(th)
    for mu in (1,2):
        fa=first[mu]; fb=np.roll(fa,1,axis=mu)
        for c in range(4): Uc=U[mu,c]; Uc[fb]=V[mu,c][fa]
# check constraint consistency
if constrained:
    for mu in range(4):
        fa=first[mu]; prod=mul(U[mu],S(U[mu],mu,1))[:,fa]; assert np.abs(prod-V[mu][:,fa]).max()<1e-9
planes=[(i,j) for i in (1,2,3) for j in (1,2,3) if i<j]
def slice_obs():
    o=np.zeros(L)
    for i,j in planes:
        P=mul(mul(U[i],S(U[j],i,1)),mul(cj(S(U[i],j,1)),cj(U[j])))[0]
        o+=P.sum(axis=(1,2,3))
    return o/(3*L**3)
t0=time.time()
for _ in range(200): sweep(V)
nb=10; per=sweeps//nb; B=[]
for b in range(nb):
    s1=np.zeros(L); s2=np.zeros((L,L))
    for _ in range(per):
        sweep(V); o=slice_obs(); s1+=o; s2+=np.outer(o,o)
    B.append((s1/per,s2/per))
def corr(Bs):
    m=np.mean([x[0] for x in Bs],0); M=np.mean([x[1] for x in Bs],0); C=M-np.outer(m,m)
    odd=[t for t in range(L) if t%2==1]
    out={}
    for d in (0,2,4):
        vals=[C[t,(t+d)%L] for t in odd]; out[d]=np.mean(vals)
    return np.array([out[0],out[2],out[4]])
full=corr(B); jk=np.array([corr(B[:k]+B[k+1:]) for k in range(nb)]); err=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0))
plaq=np.mean([x[0] for x in B])
print(f"FM {bg} beta={beta} L={L} sweeps={sweeps} plaq_s={plaq:.4f} C(0)={full[0]:.3e}+-{err[0]:.1e} C(2)={full[1]:.3e}+-{err[1]:.1e} C(4)={full[2]:.3e}+-{err[2]:.1e} C2/C0={full[1]/full[0]:.4f} time={time.time()-t0:.0f}s",flush=True)
