#!/usr/bin/env python3
"""B25 LINEAR boundary-influence test, compact U(1): slab B = slab A + eps*sin(k x_1) on direction-3 links (pivots recomputed); measures the
k-mode of sin(theta_13) per time slice, which couples to a single photon (massless in the full Coulomb phase: decay rate ~ 2 sin(pi/L)).
Old docstring: Exact von Mises heat bath.
Usage: python3 -I influence_u1.py L beta ntherm nmeas seed vmode(typical|frust|hot|full) out.npz"""
import numpy as np, sys, time, os
L=int(sys.argv[1]); beta=float(sys.argv[2]); ntherm,nmeas,seed=map(int,sys.argv[3:6]); vmode=sys.argv[6]; out=sys.argv[7]
rng=np.random.default_rng(seed); D=4; shape=(L,)*4
X=np.indices(shape); par=X.sum(0)%2
def sh(a,mu,d): return np.roll(a,-d,axis=mu)
def staple(th,mu):
    z=np.zeros(shape,complex)
    for nu in range(D):
        if nu==mu: continue
        z+=np.exp(1j*(sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]))
        a=sh(th[nu],nu,-1); b=sh(th[mu],nu,-1); z+=np.exp(1j*(-sh(a,mu,1)-b+a))
    return z
def hb(th,mu,m,M): M=M[m]; th[mu][m]=-np.angle(M)+rng.vonmises(0.0,beta*np.abs(M))
KSTEP=int(os.environ.get('KSTEP','1')); bb=2**KSTEP
even_all=(X%bb==0).all(0)
onpath=[[(X[mu]%bb==i)&np.all([(X[n]%bb==0) for n in range(D) if n!=mu],axis=0) for i in range(bb)] for mu in range(D)]
pathlink=[np.any(onpath[mu][:bb-1],axis=0) for mu in range(D)]
pivot=[onpath[mu][bb-1] for mu in range(D)]
def psum(th,mu,i0,i1):
    s=np.zeros(shape)
    for i in range(i0,i1): s=s+np.roll(th[mu],-i,axis=mu)
    return s
frozen=(X[0]==0); fiber=vmode!='full'
def set_piv(th,Vc):
    for mu in range(D): th[mu][pivot[mu]]=np.roll(Vc[mu]-psum(th,mu,0,bb-1),bb-1,axis=mu)[pivot[mu]]
def sweep(th,Vc):
    for mu in range(D):
        for p in (0,1):
            m=(par==p)&~frozen
            if fiber: m&=~pathlink[mu]&~pivot[mu]
            hb(th,mu,m,staple(th,mu))
    if fiber:
        for mu in range(D):
            for i in range(bb-1):
                S=staple(th,mu); Sp=np.roll(staple(th,mu),-(bb-1),axis=mu)
                rest=psum(th,mu,0,bb-1)-np.roll(th[mu],-i,axis=mu)          # sum of the other free path links, at coarse site
                Mc=np.roll(np.conj(np.exp(1j*(Vc[mu]-rest))*Sp),i,axis=mu)
                hb(th,mu,onpath[mu][i]&~frozen,S+Mc); set_piv(th,Vc)
def plaq_t(th):
    b13=th[1]+sh(th[3],1,1)-sh(th[1],3,1)-th[3]
    w=np.cos(2*np.pi/L*(X[1]+0.5))
    return (np.sin(b13)*w).mean(axis=(1,2,3))
th=np.zeros((D,)+shape)
for n in range(ntherm):
    for mu in range(D):
        for p in (0,1): hb(th,mu,par==p,staple(th,mu))
Vc=[psum(th,mu,0,bb) for mu in range(D)]
if vmode=='hot': Vc=[rng.uniform(-np.pi,np.pi,shape) for mu in range(D)]
if vmode=='frust': Vc=[np.pi*sum((X[n]//2) for n in range(mu)) if mu>0 else np.zeros(shape) for mu in range(D)]
if fiber: set_piv(th,Vc)
A=th.copy(); B=th.copy()
kk=2*np.pi/L; B[3][frozen]+=0.5*np.sin(kk*X[1][frozen])
if fiber: set_piv(A,Vc); set_piv(B,Vc)
for n in range(300 if fiber else 100): sweep(A,Vc); sweep(B,Vc)
PA=[];PB=[];t0=time.time()
for n in range(nmeas):
    sweep(A,Vc); sweep(B,Vc); PA.append(plaq_t(A)); PB.append(plaq_t(B))
    if n%400==0: print(n,round(time.time()-t0),flush=True); np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode)
np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode); print('done',flush=True)
