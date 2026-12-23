#!/usr/bin/env python3
"""U(1) control for the FM test: compact U(1) Wilson, conditioned on decimation block spins phi_{2X}+phi_{2X+mu} = V (V = 0 'triv',
'typ' from a thermalized config, or 'free'). Same observable as mc_fm.py. Usage: mc_fm_u1.py BETA L SWEEPS SEED BG"""
import sys, numpy as np, time
beta=float(sys.argv[1]); L=int(sys.argv[2]); sweeps=int(sys.argv[3]); seed=int(sys.argv[4]); bg=sys.argv[5]
rng=np.random.default_rng(seed); shape=(L,)*4; par=np.indices(shape).sum(0)%2; idx=np.indices(shape)
U=np.zeros((4,)+shape)
def S(a,mu,d): return np.roll(a,-d,axis=mu)
def stapz(mu):
    Z=np.zeros(shape,complex)
    for nu in range(4):
        if nu==mu: continue
        Z+=np.exp(1j*(S(U[nu],mu,1)-S(U[mu],nu,1)-U[nu]))
        Ub=S(U[nu],nu,-1); Z+=np.exp(1j*(-S(Ub,mu,1)-S(U[mu],nu,-1)+Ub))
    return Z
line=[np.all([(idx[nu]%2==0) for nu in range(4) if nu!=mu],axis=0) for mu in range(4)]
first=[line[mu]&(idx[mu]%2==0) for mu in range(4)]
constrained=bg!='free'
def met(mu,p):
    Z=stapz(mu); mask=(par==p)
    if constrained: mask&=~line[mu]
    for h in range(3):
        old=U[mu][mask]; new=old+rng.uniform(-1.2,1.2,old.size); z=Z[mask]
        dS=beta*(np.real(np.exp(1j*new)*z)-np.real(np.exp(1j*old)*z)); acc=np.log(rng.random(old.size))<dS
        o=U[mu]; o[mask]=np.where(acc,new,old)
def pair(mu,V):
    Z=stapz(mu); fa=first[mu]; fb=np.roll(fa,1,axis=mu); za=Z[fa]; zb=Z[fb]; a=U[mu][fa]; v=V[mu][fa]
    for h in range(4):
        a2=a+rng.uniform(-1.0,1.0,a.size)
        dS=beta*(np.real(np.exp(1j*a2)*za)-np.real(np.exp(1j*a)*za)+np.real(np.exp(1j*(v-a2))*zb)-np.real(np.exp(1j*(v-a))*zb))
        acc=np.log(rng.random(a.size))<dS; a=np.where(acc,a2,a)
    o=U[mu]; o[fa]=a; o[fb]=v-a
def sweep(V):
    for mu in range(4):
        for p in (0,1): met(mu,p)
        if constrained: pair(mu,V)
V=np.zeros((4,)+shape)
if bg=='typ':
    constrained=False
    for _ in range(300): sweep(None)
    for mu in range(4): V[mu]=U[mu]+S(U[mu],mu,1)
    constrained=True
planes=[(i,j) for i in (1,2,3) for j in (1,2,3) if i<j]
def slice_obs():
    o=np.zeros(L)
    for i,j in planes: o+=np.cos(U[i]+S(U[j],i,1)-S(U[i],j,1)-U[j]).sum(axis=(1,2,3))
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
    return np.array([np.mean([C[t,(t+d)%L] for t in odd]) for d in (0,2,4)])
full=corr(B); jk=np.array([corr(B[:k]+B[k+1:]) for k in range(nb)]); err=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0))
print(f"FMU1 {bg} beta={beta} L={L} sweeps={sweeps} C(0)={full[0]:.3e}+-{err[0]:.1e} C(2)={full[1]:.3e}+-{err[1]:.1e} C(4)={full[2]:.3e}+-{err[2]:.1e} C2/C0={full[1]/full[0]:.4f} time={time.time()-t0:.0f}s",flush=True)
