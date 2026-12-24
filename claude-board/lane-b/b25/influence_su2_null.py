#!/usr/bin/env python3
"""B25 boundary-influence test of one-step fiber mixing (SCM-s), SU(2), pivot block map b=2 (Lemma PF heat bath, 4D: 12-staple field).
Links based at x_0 = 0 are frozen (boundary slab). Two runs share V and everything else; only the frozen slab differs:
  A = the thermal configuration's own slab, B = a Haar-random slab (constraint-respecting). Output: <1/2 tr U_p> per time slice for each run.
Usage: python3 -I influence_su2.py L beta ntherm nmeas seed vmode(typical|frust|cold|hot|full) out.npz   ('full' = no fiber constraint)"""
import numpy as np, sys, time
L=int(sys.argv[1]); beta=float(sys.argv[2]); ntherm,nmeas,seed=map(int,sys.argv[3:6]); vmode=sys.argv[6]; out=sys.argv[7]
rng=np.random.default_rng(seed); D=4; shape=(L,)*4
def qm(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def sh(a,mu,d): return np.roll(a,-d,axis=1+mu)
X=np.indices(shape); par=X.sum(0)%2
def staple(U,mu):
    S=np.zeros((4,)+shape)
    for nu in range(D):
        if nu==mu: continue
        S+=qm(qm(sh(U[nu],mu,1),qc(sh(U[mu],nu,1))),qc(U[nu]))
        Unm=sh(U[nu],nu,-1); Umm=sh(U[mu],nu,-1)
        S+=qm(qm(qc(sh(Unm,mu,1)),qc(Umm)),Unm)
    return S
def sample_a0(k):
    a=np.empty_like(k); todo=np.ones(k.shape,bool)
    while todo.any():
        kk=k[todo]; r1,r2,r3,r4=rng.random((4,kk.size))
        lam2=-(np.log(1-r1)+np.cos(2*np.pi*r2)**2*np.log(1-r3))/(2*kk)
        acc=r4**2<=1-lam2; idx=np.flatnonzero(todo); a[idx[acc]]=1-2*lam2[acc]; todo[idx[acc]]=False
    return a
def hb(U,mu,m,S):
    S=S[:,m]; k=np.sqrt((S**2).sum(0)); V_=S/k; a0=sample_a0(beta*k)
    v=rng.standard_normal((3,a0.size)); v/=np.linalg.norm(v,axis=0)
    U[mu][:,m]=qm(np.concatenate([a0[None],np.sqrt(1-a0**2)*v]),qc(V_))
def haar(n): g=rng.standard_normal((4,)+n); return g/np.linalg.norm(g,axis=0)
even_all=(X%2==0).all(0)
pivot=[(X[mu]%2==1)&np.all([(X[n]%2==0) for n in range(D) if n!=mu],axis=0) for mu in range(D)]
frozen=(X[0]==0)
fiber = vmode!='full'
def set_piv(U,Vc):
    for mu in range(D):
        piv=qm(qc(U[mu]),Vc[mu]); U[mu][:,pivot[mu]]=np.roll(piv,1,axis=1+mu)[:,pivot[mu]]
def sweep(U,Vc):
    for mu in range(D):
        for p in (0,1):
            m=(par==p)&~frozen
            if fiber: m&=~even_all&~pivot[mu]
            hb(U,mu,m,staple(U,mu))
    if fiber:
        for mu in range(D):
            S=staple(U,mu); Sp=np.roll(staple(U,mu),-1,axis=1+mu)
            m=even_all&~frozen
            if mu==0: m&=~np.roll(frozen,1,axis=0)   # pivot of a time path at x0=L-1 -> x0... keep both links of a path free or both frozen
            hb(U,mu,m,S+qc(qm(Vc[mu],Sp))); set_piv(U,Vc)
def plaq_t(U):
    s=np.zeros(L)
    for mu in range(D):
        for nu in range(mu+1,D):
            p=qm(qm(U[mu],sh(U[nu],mu,1)),qm(qc(sh(U[mu],nu,1)),qc(U[nu])))[0]; s+=p.mean(axis=(1,2,3))
    return s/6
U=np.zeros((D,4)+shape); U[:,0]=1.0
fr0=frozen.copy(); frozen=np.zeros(shape,bool)
for n in range(ntherm):   # thermalize the full theory
    for mu in range(D):
        for p in (0,1): hb(U,mu,(par==p),staple(U,mu))
frozen=fr0
Vc=[qm(U[mu],np.roll(U[mu],-1,axis=1+mu)) for mu in range(D)]
if vmode=='cold': Vc=[np.stack([np.ones(shape)]+[np.zeros(shape)]*3) for mu in range(D)]
if vmode=='hot': Vc=[haar(shape) for mu in range(D)]
if vmode=='frust':
    sgn=np.where((X[0]//2)%2==0,1.0,-1.0); Vc=[np.stack([np.ones(shape)]+[np.zeros(shape)]*3)]
    for i in (1,2,3):
        v=np.zeros((4,)+shape); v[i]=sgn; Vc.append(v)
if fiber: set_piv(U,Vc)
UA=U.copy(); UB=U.copy()
# B: Haar-random slab; for fiber, path1 links in the slab random and their pivots recomputed (time paths at x0=0 have pivot at x0=1: recomputed by set_piv)
import os
if os.environ.get('SAMESLAB')!='1':
    for mu in range(D): UB[mu][:,frozen]=haar((int(frozen.sum()),))
else:   # null test: identical slab, chain B's bulk restarted Haar-random
    for mu in range(D): UB[mu][:,~frozen]=haar((int((~frozen).sum()),))
if fiber: set_piv(UB,Vc); set_piv(UA,Vc)
for n in range(300 if fiber else 100): sweep(UA,Vc); sweep(UB,Vc)
PA=[];PB=[]; t0=time.time()
for n in range(nmeas):
    sweep(UA,Vc); sweep(UB,Vc); PA.append(plaq_t(UA)); PB.append(plaq_t(UB))
    if n%200==0:
        if fiber: print('constraint',max(np.abs(qm(UB[mu],np.roll(UB[mu],-1,axis=1+mu))-Vc[mu])[:,even_all].max() for mu in range(D)),end=' ')
        print(n,round(time.time()-t0),flush=True); np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode)
np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode); print('done',flush=True)
