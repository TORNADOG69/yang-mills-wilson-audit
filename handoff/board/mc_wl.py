#!/usr/bin/env python3
"""Periodic L^4 Wilson lattice gauge theory, SU(2) (Creutz/Kennedy heatbath) or U(1) (Metropolis),
measures planar square Wilson loops W(R) = <(1/2)tr U_{RxR}> (SU2) or <cos> (U1), R = 1,2,4, averaged over all
6 planes and sites. Usage: python3 -I mc_wl.py GROUP BETA L SWEEPS SEED"""
import sys, numpy as np, time
grp, beta, L, sweeps, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed); shape=(L,)*4
par = np.indices(shape).sum(0) % 2
def sh(a, mu, d, off): return np.roll(a, -d, axis=off + mu)
if grp=='su2':
    def mul(a,b):
        a0,a1,a2,a3=a; b0,b1,b2,b3=b
        return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
    def cj(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
    U=np.zeros((4,4)+shape); U[:,0]=1.0; OFF=1
    def tr(a): return a[0]
    def S(a,mu,d): return np.roll(a,-d,axis=1+mu)
    def get(mu): return U[mu]
    def ident(): z=np.zeros((4,)+shape); z[0]=1; return z
else:
    def mul(a,b): return a+b
    def cj(a): return -a
    U=np.zeros((4,)+shape); OFF=0
    def tr(a): return np.cos(a)
    def S(a,mu,d): return np.roll(a,-d,axis=mu)
    def get(mu): return U[mu]
    def ident(): return np.zeros(shape)
def staple_su2(mu):
    A=np.zeros((4,)+shape)
    for nu in range(4):
        if nu==mu: continue
        A+=mul(mul(S(U[nu],mu,1),cj(S(U[mu],nu,1))),cj(U[nu]))
        Ub=S(U[nu],nu,-1); A+=mul(mul(cj(S(Ub,mu,1)),cj(S(U[mu],nu,-1))),Ub)
    return A
def hb_su2(mu,p):
    A=staple_su2(mu); Ab=cj(A); k=np.sqrt((Ab**2).sum(0)); mask=(par==p)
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
def met_u1(mu,p):
    # staple sum as complex number: sum over nu of exp(i*(staple angles))
    Z=np.zeros(shape,complex)
    for nu in range(4):
        if nu==mu: continue
        Z+=np.exp(1j*(S(U[nu],mu,1)-S(U[mu],nu,1)-U[nu]))
        Ub=S(U[nu],nu,-1); Z+=np.exp(1j*(-S(Ub,mu,1)-S(U[mu],nu,-1)+Ub))
    mask=(par==p)
    for hit in range(3):
        old=U[mu][mask]; new=old+rng.uniform(-1.2,1.2,old.size); z=Z[mask]
        dS=beta*(np.real(np.exp(1j*new)*z)-np.real(np.exp(1j*old)*z))
        acc=np.log(rng.random(old.size))<dS
        o=U[mu]; o[mask]=np.where(acc,new,old)
def sweep():
    for mu in range(4):
        for p in (0,1):
            (hb_su2 if grp=='su2' else met_u1)(mu,p)
def line(mu,R):
    P=get(mu); acc=P
    for k in range(1,R): acc=mul(acc,S(P,mu,k))
    return acc
def wloops(Rs):
    out={}
    for R in Rs:
        s=0.0;c=0
        for mu in range(4):
            Lm=line(mu,R)
            for nu in range(mu+1,4):
                Ln=line(nu,R)
                W=mul(mul(Lm,S(Ln,mu,R)),mul(cj(S(Lm,nu,R)),cj(Ln)))
                s+=tr(W).mean(); c+=1
        out[R]=s/c
    return out
Rs=[1,2,4] if L>=8 else [1,2]
t0=time.time()
for _ in range(max(100,sweeps//5)): sweep()
nb=10; per=max(1,sweeps//nb); B={R:[] for R in Rs}
for b in range(nb):
    acc={R:0.0 for R in Rs}
    for _ in range(per):
        sweep(); w=wloops(Rs)
        for R in Rs: acc[R]+=w[R]
    for R in Rs: B[R].append(acc[R]/per)
msg=' '.join(f"W{R}={np.mean(B[R]):.5f}+-{np.std(B[R],ddof=1)/np.sqrt(nb):.5f}" for R in Rs)
print(f"{grp} beta={beta} L={L} sweeps={sweeps} {msg} time={time.time()-t0:.0f}s",flush=True)
