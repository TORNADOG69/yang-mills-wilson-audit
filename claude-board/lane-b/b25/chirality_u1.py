#!/usr/bin/env python3
"""B25: chirality order in the compact U(1) fiber at frustrated coarse data (every coarse plaquette = flux pi). Periodic 12^4, no frozen slab.
chi(X, mu nu) = sum of sin(theta_p) over the 4 fine plaquettes of the 2x2 square of coarse plaquette (X, mu nu). Gauge invariant.
Two independent fiber chains (random starts, same V). Reports per measurement: m = <chi>, |chi|, overlap q = <chi_A chi_B>/<chi^2>, and the
coarse-distance correlation of chi (same plane, displaced along a perpendicular coarse axis).
Usage: python3 -I chirality_u1.py L beta nsweep seed vmode(frust|typical|hot) out.npz"""
import numpy as np, sys, time
L=int(sys.argv[1]); beta=float(sys.argv[2]); nsw=int(sys.argv[3]); seed=int(sys.argv[4]); vmode=sys.argv[5]; out=sys.argv[6]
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
def set_piv(th,Vc):
    for mu in range(D): th[mu][pivot[mu]]=np.roll(Vc[mu]-th[mu],1,axis=mu)[pivot[mu]]
def sweep(th,Vc):
    for mu in range(D):
        for p in (0,1): hb(th,mu,(par==p)&~even_all&~pivot[mu],staple(th,mu))
    for mu in range(D):
        S=staple(th,mu); Sp=np.roll(staple(th,mu),-1,axis=mu)
        hb(th,mu,even_all,S+np.conj(np.exp(1j*Vc[mu])*Sp)); set_piv(th,Vc)
def chi(th):
    c=[]
    for mu in range(D):
        for nu in range(mu+1,D):
            s=np.sin(th[mu]+sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu])
            sq=s+sh(s,mu,1)+sh(s,nu,1)+sh(sh(s,mu,1),nu,1)
            c.append(sq[even_all].reshape((L//2,)*4))
    return np.array(c)   # (6, L/2,...)
# V: from a thermal full config (typical), frustrated, or hot
th0=np.zeros((D,)+shape)
for n in range(200):
    for mu in range(D):
        for p in (0,1): hb(th0,mu,par==p,staple(th0,mu))
Vc=[th0[mu]+np.roll(th0[mu],-1,axis=mu) for mu in range(D)]
if vmode=='hot': Vc=[rng.uniform(-np.pi,np.pi,shape) for mu in range(D)]
if vmode=='frust': Vc=[np.pi*sum((X[n]//2) for n in range(mu)) if mu>0 else np.zeros(shape) for mu in range(D)]
A=rng.uniform(-np.pi,np.pi,(D,)+shape); B=rng.uniform(-np.pi,np.pi,(D,)+shape); set_piv(A,Vc); set_piv(B,Vc)
rec=[]; t0=time.time()
for n in range(nsw):
    sweep(A,Vc); sweep(B,Vc)
    if n%5==0:
        ca=chi(A); cb=chi(B)
        q=(ca*cb).mean()/np.sqrt((ca**2).mean()*(cb**2).mean())
        cor=[]
        for r in range(1,L//4+1):
            v=0; k=0
            for i,(mu,nu) in enumerate([(m,n_) for m in range(D) for n_ in range(m+1,D)]):
                for rho in range(D):
                    if rho in (mu,nu): continue
                    v+=(ca[i]*np.roll(ca[i],r,axis=rho)).mean(); k+=1
            cor.append(v/k/(ca**2).mean())
        rec.append([n,ca.mean(),np.abs(ca).mean(),q]+cor)
    if n%500==0: print(n,round(time.time()-t0),np.round(rec[-1],4),flush=True); np.save(out,np.array(rec))
np.save(out,np.array(rec)); print('done',flush=True)
