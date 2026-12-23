#!/usr/bin/env python3
"""4D SU(2) lattice gauge theory with general plaquette action S = sum_p [bf c + ba (4c^2-1)/3 + b3 (8c^3-4c)/4],
c = (1/2) tr U_p, periodic L^4, checkerboard Metropolis (per link, 6 separate staples).
Measures rectangular Wilson loops W(R,T), 1<=R,T<=4, and Creutz ratios. Usage: mc_gen.py bf ba b3 L SWEEPS SEED TAG"""
import sys, numpy as np, time
bf,ba,b3,b4=map(float,sys.argv[1:5]); L,sweeps,seed=int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]); tag=sys.argv[8]
rng=np.random.default_rng(seed); shape=(L,)*4; par=np.indices(shape).sum(0)%2
def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3_=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3_, a0*b1+a1*b0+a2*b3_-a3*b2, a0*b2-a1*b3_+a2*b0+a3*b1, a0*b3_+a1*b2-a2*b1+a3*b0])
def cj(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def S(a,mu,d): return np.roll(a,-d,axis=1+mu)
U=np.zeros((4,4)+shape); U[:,0]=1.0
def act(c): return bf*c+ba*(4*c*c-1)/3+b3*(8*c**3-4*c)/4+b4*(16*c**4-12*c*c+1)/5
def staples(mu):
    out=[]
    for nu in range(4):
        if nu==mu: continue
        out.append(mul(mul(S(U[nu],mu,1),cj(S(U[mu],nu,1))),cj(U[nu])))
        Ub=S(U[nu],nu,-1); out.append(mul(mul(cj(S(Ub,mu,1)),cj(S(U[mu],nu,-1))),Ub))
    return out
eps=0.5
def rand_su2_near(n):
    v=rng.normal(size=(3,n)); v/=np.linalg.norm(v,axis=0); a=rng.uniform(-eps,eps,n)
    return np.vstack([np.cos(a),np.sin(a)*v])
acc_tot=[0,0]
def metro(mu,p):
    st=staples(mu); mask=(par==p); n=mask.sum()
    Uo=U[mu][:,mask]; sts=[s[:,mask] for s in st]
    for hit in range(4):
        R=rand_su2_near(n); Un=mul(R,Uo)
        dS=sum(act(mul(Un,s)[0])-act(mul(Uo,s)[0]) for s in sts)
        a=np.log(rng.random(n))<dS; Uo=np.where(a[None],Un,Uo); acc_tot[0]+=a.sum(); acc_tot[1]+=n
    for c in range(4): Uc=U[mu,c]; Uc[mask]=Uo[c]
def sweep():
    for mu in range(4):
        for p in (0,1): metro(mu,p)
def line(mu,R):
    acc=U[mu]
    for k in range(1,R): acc=mul(acc,S(U[mu],mu,k))
    return acc
Rmax=4
def wloops():
    W=np.zeros((Rmax+1,Rmax+1)); cnt=0
    lines=[[None]+[line(mu,R) for R in range(1,Rmax+1)] for mu in range(4)]
    for mu in range(4):
        for nu in range(4):
            if nu==mu: continue
            for R in range(1,Rmax+1):
                for T in range(1,Rmax+1):
                    A=lines[mu][R]; B=lines[nu][T]
                    w=mul(mul(A,S(B,mu,R)),mul(cj(S(A,nu,T)),cj(B)))[0].mean()
                    W[R,T]+=w
    return W/12
t0=time.time()
for _ in range(150): sweep()
nb=8; per=max(1,sweeps//nb); blocks=[]
for b in range(nb):
    acc=np.zeros((Rmax+1,Rmax+1))
    for _ in range(per):
        sweep(); acc+=wloops()
    blocks.append(acc/per)
B=np.array(blocks); W=B.mean(0); We=B.std(0,ddof=1)/np.sqrt(nb)
def creutz(Bk,R): return -np.log(Bk[R,R]*Bk[R-1,R-1]/(Bk[R,R-1]*Bk[R-1,R]))
out=[]
for R in (2,3,4):
    cs=np.array([creutz(Bk,R) for Bk in B]); out.append(f"chi{R}={cs.mean():.4f}+-{cs.std(ddof=1)/np.sqrt(nb):.4f}")
print(f"{tag} bf={bf} ba={ba} b3={b3} b4={b4} L={L} W11={W[1,1]:.4f} W22={W[2,2]:.4f} W33={W[3,3]:.5f} "+' '.join(out)+f" acc={acc_tot[0]/acc_tot[1]:.2f} time={time.time()-t0:.0f}s",flush=True)
