#!/usr/bin/env python3
"""B25: compact U(1) Wilson, fiber of the pivot block map b=2 (V = theta1+theta2 frozen) vs full theory. Exact von Mises heat bath.
Usage: python3 -I u1_fiber_mc.py L beta ntherm nmeas nskip seed mode(full|fiber) out.npz"""
import numpy as np, sys, time
L=int(sys.argv[1]); beta=float(sys.argv[2]); ntherm,nmeas,nskip,seed=map(int,sys.argv[3:7]); mode=sys.argv[7]; out=sys.argv[8]
rng=np.random.default_rng(seed); D=4; shape=(L,)*4
X=np.indices(shape); par=X.sum(0)%2
th=np.zeros((D,)+shape)
def sh(a,mu,d): return np.roll(a,-d,axis=mu)
def staple(th,mu):
    z=np.zeros(shape,complex)
    for nu in range(D):
        if nu==mu: continue
        z+=np.exp(1j*(sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]))
        a=sh(th[nu],nu,-1); b=sh(th[mu],nu,-1)
        z+=np.exp(1j*(-sh(a,mu,1)-b+a))
    return z   # plaquettes through link: Re(e^{i th_mu} z)
def hb(th,mu,m,M):
    M=M[m]; th[mu][m]=-np.angle(M)+rng.vonmises(0.0,beta*np.abs(M))
even_all=(X%2==0).all(0)
pivot=[(X[mu]%2==1)&np.all([(X[n]%2==0) for n in range(D) if n!=mu],axis=0) for mu in range(D)]
def sweep(th):
    for mu in range(D):
        for p in (0,1): hb(th,mu,par==p,staple(th,mu))
def set_piv(th,Vc):
    for mu in range(D):
        th[mu][pivot[mu]]=np.roll(Vc[mu]-th[mu],1,axis=mu)[pivot[mu]]
def sweep_fiber(th,Vc):
    for mu in range(D):
        for p in (0,1): hb(th,mu,(par==p)&~even_all&~pivot[mu],staple(th,mu))
    for mu in range(D):
        S=staple(th,mu); Sp=np.roll(staple(th,mu),-1,axis=mu)
        M=S+np.conj(np.exp(1j*Vc[mu])*Sp); hb(th,mu,even_all,M); set_piv(th,Vc)
def slice_ops(th):
    o=[]
    for mu in range(D):
        for nu in range(mu+1,D):
            o.append(np.cos(th[mu]+sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]).sum(axis=(1,2,3)))
    return np.array(o)
for n in range(ntherm): sweep(th)
Vc=[th[mu]+np.roll(th[mu],-1,axis=mu) for mu in range(D)]
if mode=='fiber_cold': Vc=[np.zeros(shape) for mu in range(D)]
if mode=='fiber_hot': Vc=[rng.uniform(-np.pi,np.pi,shape) for mu in range(D)]
if mode=='fiber_frust':   # every coarse plaquette = -1 (flux pi): V_mu(X) = pi * sum_{nu<mu} X_nu (coarse coords), L/2 even
    Vc=[np.pi*sum((X[n]//2) for n in range(mu)) if mu>0 else np.zeros(shape) for mu in range(D)]
if mode.startswith('fiber'):
    set_piv(th,Vc)
    for n in range(500 if mode!='fiber' else 200): sweep_fiber(th,Vc)
meas=[]; t0=time.time()
for n in range(nmeas):
    for s in range(nskip): (sweep_fiber(th,Vc) if mode.startswith('fiber') else sweep(th))
    meas.append(slice_ops(th))
    if n==0 and mode.startswith('fiber'):
        print('constraint',max(np.abs(np.exp(1j*(th[mu]+np.roll(th[mu],-1,axis=mu)))-np.exp(1j*Vc[mu]))[even_all].max() for mu in range(D)),flush=True)
    if n%200==0: print(n,round(time.time()-t0),flush=True); np.savez(out,ops=np.array(meas),L=L,beta=beta,mode=mode)
np.savez(out,ops=np.array(meas),L=L,beta=beta,mode=mode); print('done',flush=True)
