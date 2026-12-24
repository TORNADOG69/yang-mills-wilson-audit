#!/usr/bin/env python3
"""B17: SU(2) Wilson heatbath on L^3 x T with 't Hooft twist m=(1,1,1) in space (z_p=-1 at x_i=x_j=L-1 in plane (i,j)).
Measures per time slice: Omega-even 0++ ops (smeared spatial plaquettes, several smearing levels) and Omega-odd winding lines in each direction.
Usage: python3 -I twisted_mc.py L T beta ntherm nmeas nskip seed out.npz"""
import numpy as np, sys, time
L,T=int(sys.argv[1]),int(sys.argv[2]); beta=float(sys.argv[3]); ntherm,nmeas,nskip,seed=map(int,sys.argv[4:8]); out=sys.argv[8]
rng=np.random.default_rng(seed); D=4  # axis 0 = time
shape=(T,L,L,L)
def qm(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def sh(a,mu,d): return np.roll(a,-d,axis=1+mu)
def shs(a,mu,d): return np.roll(a,-d,axis=mu)
X=np.indices(shape)
Z=np.ones((D,D)+shape)
for i in (1,2,3):
    for j in (1,2,3):
        if i!=j: Z[i,j][(X[i]==L-1)&(X[j]==L-1)]=-1
U=np.zeros((D,4)+shape); U[:,0]=1.0
par=(X.sum(0)%2)
def staple(U,mu):
    S=np.zeros((4,)+shape)
    for nu in range(D):
        if nu==mu: continue
        up=qm(qm(sh(U[nu],mu,1),qc(sh(U[mu],nu,1))),qc(U[nu]))
        S+=Z[mu,nu]*up
        Unm=sh(U[nu],nu,-1); Umm=sh(U[mu],nu,-1)
        dn=qm(qm(qc(sh(Unm,mu,1)),qc(Umm)),Unm)
        S+=shs(Z[mu,nu],nu,-1)*dn
    return S   # plaquettes through (x,mu) = U_mu(x) * S(x)
def sample_a0(k):
    # density sqrt(1-a^2) exp(k a) on [-1,1], Kennedy-Pendleton
    a=np.empty_like(k); todo=np.ones(k.shape,bool)
    while todo.any():
        kk=k[todo]; r1,r2,r3,r4=rng.random((4,kk.size))
        lam2=-(np.log(1-r1)+np.cos(2*np.pi*r2)**2*np.log(1-r3))/(2*kk)
        acc=r4**2<=1-lam2
        idx=np.flatnonzero(todo); a[idx[acc]]=1-2*lam2[acc]; todo[idx[acc]]=False
    return a
def sweep(U):
    for mu in range(D):
        for p in (0,1):
            m=(par==p); S=staple(U,mu)[:,m]; k=np.sqrt((S**2).sum(0)); V=S/k
            a0=sample_a0(beta*k)
            v=rng.standard_normal((3,a0.size)); v/=np.linalg.norm(v,axis=0); W=np.concatenate([a0[None],np.sqrt(1-a0**2)*v])
            U[mu][:,m]=qm(W,qc(V))     # tr(U S)=tr(W)
def plaq_avg(U):
    s=0
    for mu in range(D):
        for nu in range(mu+1,D):
            p=qm(qm(U[mu],sh(U[nu],mu,1)),qm(qc(sh(U[mu],nu,1)),qc(U[nu])))[0]*Z[mu,nu]; s+=p.mean()
    return s/6
def smear(U,alpha=0.5,n=1):
    V=U[1:4].copy()
    for _ in range(n):
        Vn=np.empty_like(V)
        for i in range(3):
            S=np.zeros((4,)+shape)
            for j in range(3):
                if j==i: continue
                a,b=i+1,j+1
                S+=Z[a,b]*qm(qm(V[j],sh(V[i],b,1)),qc(sh(V[j],a,1)))
                Vjm=sh(V[j],b,-1); S+=shs(Z[a,b],b,-1)*qm(qm(qc(Vjm),sh(V[i],b,-1)),sh(Vjm,a,1))
            M=V[i]+alpha*S; Vn[i]=M/np.sqrt((M**2).sum(0))
        V=Vn
    return V
def ops(U):
    res=[]
    Vs=[U[1:4]]; V=U[1:4]
    for n in (2,4):
        V=smear(np.concatenate([U[:1],V]),0.5,2); Vs.append(V)
    for V in Vs:
        p=0
        for i in range(3):
            for j in range(i+1,3):
                a,b=i+1,j+1
                p=p+(Z[a,b]*qm(qm(V[i],sh(V[j],a,1)),qm(qc(sh(V[i],b,1)),qc(V[j])))[0]).sum(axis=(1,2,3))
        w=[]
        for i in range(3):
            P=V[i]; cur=V[i]
            for s in range(1,L): cur=sh(cur,i+1,1); P=qm(P,cur)
            w.append(P[0].sum(axis=(1,2,3)))
        res.append(np.concatenate([p[None],np.array(w)]))
    return np.array(res)   # (nsmear, 4, T)
t0=time.time()
if '--test' in sys.argv:
    for i in (1,2,3):
        G=np.zeros(4); G[i]=1; m=(X[i]==L-1); U[i][:,m]=G[:,None]
    print('twist-eater plaq avg (expect 1):',plaq_avg(U)); sys.exit()
for n in range(ntherm): sweep(U)
tt=time.time()-t0
meas=[];pl=[]
for n in range(nmeas):
    for s in range(nskip): sweep(U)
    meas.append(ops(U)); pl.append(plaq_avg(U))
    if n%200==0: print(n,pl[-1],flush=True)
np.savez(out,ops=np.array(meas),plaq=np.array(pl),L=L,T=T,beta=beta,sweep_time=tt/max(ntherm,1))
print("done, sec/sweep",tt/max(ntherm,1),"plaq",np.mean(pl))
