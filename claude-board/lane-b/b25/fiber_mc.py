#!/usr/bin/env python3
"""B17: SU(2) Wilson heatbath on L^3 x T with 't Hooft twist m=(1,1,1) in space (z_p=-1 at x_i=x_j=L-1 in plane (i,j)).
Measures per time slice: Omega-even 0++ ops (smeared spatial plaquettes, several smearing levels) and Omega-odd winding lines in each direction.
Usage: python3 -I twisted_mc.py L T beta ntherm nmeas nskip seed out.npz"""
import numpy as np, sys, time
L=int(sys.argv[1]); T=L; beta=float(sys.argv[2]); ntherm,nmeas,nskip,seed=map(int,sys.argv[3:7]); mode=sys.argv[7]; out=sys.argv[8]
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

# pivot structure: path1 (free) links (x,mu): x_mu even and all coords even; pivot links: x_mu odd, other coords even.
even_all=(X%2==0).all(0)
path1=[even_all for mu in range(D)]
pivot=[(X[mu]%2==1)&np.all([(X[n]%2==0) for n in range(D) if n!=mu],axis=0) for mu in range(D)]
def hb_update(U,mu,m,S):
    S=S[:,m]; k=np.sqrt((S**2).sum(0)); V_=S/k; a0=sample_a0(beta*k)
    v=rng.standard_normal((3,a0.size)); v/=np.linalg.norm(v,axis=0); W=np.concatenate([a0[None],np.sqrt(1-a0**2)*v])
    U[mu][:,m]=qm(W,qc(V_))
def set_pivots(U,Vc):
    for mu in range(D):
        U1=U[mu]; piv=qm(qc(U1),Vc[mu])          # U2(2X+e_mu) = U1(2X)^-1 V(X), stored at site 2X+e_mu
        U[mu][:,pivot[mu]]=np.roll(piv,1,axis=1+mu)[:,pivot[mu]]
def sweep_fiber(U,Vc):
    for mu in range(D):            # pass A: ordinary links
        for p in (0,1):
            m=(par==p)&~path1[mu]&~pivot[mu]; hb_update(U,mu,m,staple(U,mu))
    for mu in range(D):            # pass B: path1 links with Lemma PF field M = S_own + conj(V S_piv)
        S=staple(U,mu); Sp=np.roll(staple(U,mu),-1,axis=1+mu)   # pivot staple moved to the path1 site 2X
        M=S+qc(qm(Vc[mu],Sp))
        hb_update(U,mu,path1[mu],M); set_pivots(U,Vc)
def slice_ops(U):
    out=[]
    for mu in range(D):
        for nu in range(mu+1,D):
            p=qm(qm(U[mu],sh(U[nu],mu,1)),qm(qc(sh(U[mu],nu,1)),qc(U[nu])))[0]
            out.append(p.sum(axis=(1,2,3)))       # sum over spatial coords at each time t (axis 0 = time)
    return np.array(out)
for n in range(ntherm): sweep(U)
Vc=[qm(U[mu],np.roll(U[mu],-1,axis=1+mu)) for mu in range(D)]  # V at 2X stored at site 2X (valid on path1 sites)
if mode=='fiber_cold': Vc=[np.stack([np.ones(shape),np.zeros(shape),np.zeros(shape),np.zeros(shape)]) for mu in range(D)]
if mode=='fiber_hot':
    Vc=[]
    for mu in range(D):
        g=rng.standard_normal((4,)+shape); Vc.append(g/np.linalg.norm(g,axis=0))
if mode=='fiber_frust':   # every coarse plaquette = -1 (needs L/2 even): V_0=1, V_i(X)=(-1)^{X_0} i sigma_i, X_0 = coarse time = x_0/2
    sgn=np.where((X[0]//2)%2==0,1.0,-1.0); Vc=[np.stack([np.ones(shape),np.zeros(shape),np.zeros(shape),np.zeros(shape)])]
    for i in (1,2,3):
        v=np.zeros((4,)+shape); v[i]=sgn; Vc.append(v)
if mode.startswith('fiber'):
    set_pivots(U,Vc)
    for n in range(500 if mode!='fiber' else 200): sweep_fiber(U,Vc)
meas=[]
import time; t0=time.time()
for n in range(nmeas):
    for s in range(nskip): (sweep_fiber(U,Vc) if mode.startswith('fiber') else sweep(U))
    meas.append(slice_ops(U))
    if n==0 and mode=='fiber_frust':
        cp=[]
        for a in range(D):
            for b in range(a+1,D):
                Va=Vc[a]; Vb=Vc[b]
                p=qm(qm(Va,np.roll(Vb,-2,axis=1+a)),qm(qc(np.roll(Va,-2,axis=1+b)),qc(Vb)))[0][even_all]
                cp.append(p.mean())
        print('coarse plaquettes (scalar part, expect -1):',np.round(cp,6),flush=True)
    if n%100==0: print(n,round(time.time()-t0),flush=True); np.savez(out,ops=np.array(meas),L=L,beta=beta,mode=mode)
    if mode.startswith('fiber') and n==0:
        chk=max(np.abs(qm(U[mu],np.roll(U[mu],-1,axis=1+mu))-Vc[mu])[:,path1[mu]].max() for mu in range(D)); print('constraint check',chk,flush=True)
np.savez(out,ops=np.array(meas),L=L,beta=beta,mode=mode)
print('done',flush=True)
