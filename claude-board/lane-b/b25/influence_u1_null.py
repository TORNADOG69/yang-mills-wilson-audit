#!/usr/bin/env python3
"""B25 boundary-influence test, compact U(1), same protocol as influence_su2.py. Exact von Mises heat bath.
Usage: python3 -I influence_u1.py L beta ntherm nmeas seed vmode(typical|frust|hot|full) out.npz"""
import numpy as np, sys, time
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
even_all=(X%2==0).all(0)
pivot=[(X[mu]%2==1)&np.all([(X[n]%2==0) for n in range(D) if n!=mu],axis=0) for mu in range(D)]
frozen=(X[0]==0); fiber=vmode!='full'
def set_piv(th,Vc):
    for mu in range(D): th[mu][pivot[mu]]=np.roll(Vc[mu]-th[mu],1,axis=mu)[pivot[mu]]
def sweep(th,Vc):
    for mu in range(D):
        for p in (0,1):
            m=(par==p)&~frozen
            if fiber: m&=~even_all&~pivot[mu]
            hb(th,mu,m,staple(th,mu))
    if fiber:
        for mu in range(D):
            S=staple(th,mu); Sp=np.roll(staple(th,mu),-1,axis=mu)
            hb(th,mu,even_all&~frozen,S+np.conj(np.exp(1j*Vc[mu])*Sp)); set_piv(th,Vc)
def plaq_t(th):
    s=np.zeros(L)
    for mu in range(D):
        for nu in range(mu+1,D): s+=np.cos(th[mu]+sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]).mean(axis=(1,2,3))
    return s/6
th=np.zeros((D,)+shape)
for n in range(ntherm):
    for mu in range(D):
        for p in (0,1): hb(th,mu,par==p,staple(th,mu))
Vc=[th[mu]+np.roll(th[mu],-1,axis=mu) for mu in range(D)]
if vmode=='hot': Vc=[rng.uniform(-np.pi,np.pi,shape) for mu in range(D)]
if vmode=='frust': Vc=[np.pi*sum((X[n]//2) for n in range(mu)) if mu>0 else np.zeros(shape) for mu in range(D)]
if fiber: set_piv(th,Vc)
A=th.copy(); B=th.copy()
import os
if os.environ.get('SAMESLAB')!='1':
    for mu in range(D): B[mu][frozen]=rng.uniform(-np.pi,np.pi,int(frozen.sum()))
else:   # null test: identical slab, chain B started from an independent bulk (random) so any Delta = non-equilibration or non-uniqueness
    for mu in range(D): B[mu][~frozen]=rng.uniform(-np.pi,np.pi,int((~frozen).sum()))
if fiber: set_piv(A,Vc); set_piv(B,Vc)
for n in range(300 if fiber else 100): sweep(A,Vc); sweep(B,Vc)
PA=[];PB=[];t0=time.time()
for n in range(nmeas):
    sweep(A,Vc); sweep(B,Vc); PA.append(plaq_t(A)); PB.append(plaq_t(B))
    if n%400==0: print(n,round(time.time()-t0),flush=True); np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode)
np.savez(out,PA=np.array(PA),PB=np.array(PB),L=L,beta=beta,vmode=vmode); print('done',flush=True)
