#!/usr/bin/env python3
"""B29: K-STEP pivot fiber (block b = 2^K, straight path of b links from each coarse site; the LAST link is the pivot determined by
the others and V). Heat bath for path link i uses its own staple plus the pivot staple transported: B C^{-1} V^{-1} A in group terms
(A = U_1..U_{i-1}, B = U_{i+1}..U_{b-1}). Env KSTEP (default 1). Old docstring:
B25 boundary-influence test of one-step fiber mixing (SCM-s), SU(2), pivot block map b=2 (Lemma PF heat bath, 4D: 12-staple field).
Links based at x_0 = 0 are frozen (boundary slab). Two runs share V and everything else; only the frozen slab differs:
  A = the thermal configuration's own slab, B = a Haar-random slab (constraint-respecting). Output: <1/2 tr U_p> per time slice for each run.
Usage: python3 -I influence_su2.py L beta ntherm nmeas seed vmode(typical|frust|cold|hot|full) out.npz   ('full' = no fiber constraint)"""
import numpy as np, sys, time, os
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
KSTEP=int(os.environ.get('KSTEP','1')); bb=2**KSTEP
even_all=(X%bb==0).all(0)                         # coarse sites
onpath=[[(X[mu]%bb==i)&np.all([(X[n]%bb==0) for n in range(D) if n!=mu],axis=0) for i in range(bb)] for mu in range(D)]
pathlink=[np.any(onpath[mu][:bb-1],axis=0) for mu in range(D)]   # free path links (positions 0..bb-2)
pivot=[onpath[mu][bb-1] for mu in range(D)]
frozen=(X[0]==0)
fiber = vmode!='full'
def pathprod(U,mu,i0,i1):   # product U(x+i0 mu) ... U(x+(i1-1) mu), stored at coarse site x (array over all x; only coarse sites used)
    P=np.zeros((4,)+shape); P[0]=1.0
    for i in range(i0,i1): P=qm(P,np.roll(U[mu],-i,axis=1+mu))
    return P
def set_piv(U,Vc):
    for mu in range(D):
        A=pathprod(U,mu,0,bb-1); piv=qm(qc(A),Vc[mu])       # U_last = (U_1..U_{b-1})^{-1} V
        U[mu][:,pivot[mu]]=np.roll(piv,bb-1,axis=1+mu)[:,pivot[mu]]
def sweep(U,Vc):
    for mu in range(D):
        for p in (0,1):
            m=(par==p)&~frozen
            if fiber: m&=~pathlink[mu]&~pivot[mu]
            hb(U,mu,m,staple(U,mu))
    if fiber:
        for mu in range(D):
            for i in range(bb-1):
                S=staple(U,mu)
                Sp=np.roll(staple(U,mu),-(bb-1),axis=1+mu)                  # pivot staple moved to the coarse site
                A=pathprod(U,mu,0,i); Bm=pathprod(U,mu,i+1,bb-1)            # at coarse site
                # Re tr(U_piv S_p) = U_i . (B S_p ... ) : staple for U_i (at coarse site frame) = conj(V S_p) combined: field = A^{-1}... use group form
                Mc=qc(qm(qm(qm(qc(A),Vc[mu]),Sp),qc(Bm)))                  # conj(A^-1 V S_p B^-1)
                Mc=np.roll(Mc,i,axis=1+mu)                                  # move to the site of U_i
                m=onpath[mu][i]&~frozen
                hb(U,mu,m,S+Mc); set_piv(U,Vc)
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
Vc=[pathprod(U,mu,0,bb) for mu in range(D)]
if vmode=='cold': Vc=[np.stack([np.ones(shape)]+[np.zeros(shape)]*3) for mu in range(D)]
if vmode=='hot': Vc=[haar(shape) for mu in range(D)]
if vmode=='frust':
    sgn=np.where((X[0]//2)%2==0,1.0,-1.0); Vc=[np.stack([np.ones(shape)]+[np.zeros(shape)]*3)]
    for i in (1,2,3):
        v=np.zeros((4,)+shape); v[i]=sgn; Vc.append(v)
if fiber: set_piv(U,Vc)
UA=U.copy(); UB=U.copy()
# B: Haar-random slab; for fiber, path1 links in the slab random and their pivots recomputed (time paths at x0=0 have pivot at x0=1: recomputed by set_piv)
for mu in range(D): UB[mu][:,frozen]=haar((int(frozen.sum()),))
if fiber: set_piv(UB,Vc); set_piv(UA,Vc)
for n in range(300 if fiber else 100): sweep(UA,Vc); sweep(UB,Vc)
PA=[];PB=[]; t0=time.time()
for n in range(nmeas):
    sweep(UA,Vc); sweep(UB,Vc); PA.append(plaq_t(UA)); PB.append(plaq_t(UB))
    if n%200==0:
        if fiber: print('constraint',max(np.abs(pathprod(UB,mu,0,bb)-Vc[mu])[:,even_all].max() for mu in range(D)),end=' ')
        print(n,round(time.time()-t0),flush=True); np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode)
np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode); print('done',flush=True)
