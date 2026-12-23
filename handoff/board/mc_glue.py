#!/usr/bin/env python3
"""4D SU(2) lattice gauge theory with general plaquette action S = sum_p [bf c + ba (4c^2-1)/3 + b3 (8c^3-4c)/4],
c = (1/2) tr U_p, periodic L^4, checkerboard Metropolis (per link, 6 separate staples).
Measures 0++ time-slice correlators of spatial 1x1, 2x2 loops (+1 APE-smeared 2x2), GEVP effective masses. Usage: mc_gen.py bf ba b3 L SWEEPS SEED TAG"""
import sys, numpy as np, time
bf,ba,b3=map(float,sys.argv[1:4]); L,sweeps,seed=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); tag=sys.argv[7]
rng=np.random.default_rng(seed); shape=(L,)*4; par=np.indices(shape).sum(0)%2
def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3_=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3_, a0*b1+a1*b0+a2*b3_-a3*b2, a0*b2-a1*b3_+a2*b0+a3*b1, a0*b3_+a1*b2-a2*b1+a3*b0])
def cj(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def S(a,mu,d): return np.roll(a,-d,axis=1+mu)
U=np.zeros((4,4)+shape); U[:,0]=1.0
def act(c): return bf*c+ba*(4*c*c-1)/3+b3*(8*c**3-4*c)/4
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

def smear(n=2,alpha=0.5):
    V=[U[m].copy() for m in range(4)]
    for it in range(n):
        new=[V[0]]
        for i in (1,2,3):
            A=alpha*V[i]
            for j in (1,2,3):
                if j==i: continue
                A=A+mul(mul(S(V[j],i,1),cj(S(V[i],j,1))),cj(V[j]))*(1-alpha)/4
                Vb=S(V[j],j,-1); A=A+mul(mul(cj(S(Vb,i,1)),cj(S(V[i],j,-1))),Vb)*(1-alpha)/4
            new.append(A/np.sqrt((A**2).sum(0)))
        V=new
    return V
def loopsl(V,R):
    out=np.zeros(L)
    for i in (1,2,3):
        for j in (i+1,4):
            if j>3: continue
            A=V[i]; B=V[j]
            for k in range(1,R): A=mul(A,S(V[i],i,k))
            for k in range(1,R): B=mul(B,S(V[j],j,k))
            w=mul(mul(A,S(B,i,R)),mul(cj(S(A,j,R)),cj(B)))[0]
            out+=w.sum(axis=(1,2,3))
    return out
def ops():
    V=smear(); return np.array([loopsl(U,1),loopsl(V,1),loopsl(V,2)])
t0=time.time()
for _ in range(150): sweep()
nb=8; per=max(1,sweeps//nb); blocks=[]
for b in range(nb):
    C=np.zeros((3,3,L)); m=np.zeros(3); cnt=0
    for _ in range(per):
        sweep(); O=ops(); m+=O.mean(1); cnt+=1
        for t in range(L): C[:,:,t]+=(O[:,None,:]*np.roll(O,-t,axis=1)[None,:,:]).mean(2)
    blocks.append((C/cnt,m/cnt))
def meff(blks):
    C=np.mean([c-np.outer(m,m)[:,:,None] for c,m in blks],axis=0)
    from numpy.linalg import eigh, cholesky, inv
    C0=(C[:,:,0]+C[:,:,0].T)/2; Lc=cholesky(C0); Li=inv(Lc)
    res=[]
    for t in (1,2):
        Ct=(C[:,:,t]+C[:,:,t].T)/2; ev=np.linalg.eigvalsh(Li@Ct@Li.T); res.append(ev.max())
    return -np.log(res[0]), -np.log(res[1]/res[0]) if res[1]>0 else np.nan
full=meff(blocks); jk=np.array([meff(blocks[:k]+blocks[k+1:]) for k in range(nb)])
err=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0))
print(f"{tag} bf={bf} ba={ba} b3={b3} L={L} GEVP m_eff(0->1)={full[0]:.3f}+-{err[0]:.3f} m_eff(1->2)={full[1]:.3f}+-{err[1]:.3f} time={time.time()-t0:.0f}s",flush=True)
