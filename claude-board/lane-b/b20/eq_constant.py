#!/usr/bin/env python3
"""B20: fast zero-point energy E_q(C) = 1/2 sum omega over non-constant physical (gauge-orthogonal) modes of the Kogut-Susskind
magnetic energy V = sum_p (2 - tr U_p) on the K^3 lattice (untwisted), around CONSTANT links U_mu = exp(C_mu/K) (box P = 1).
Normalization: omega^2 = kappa * eig, kappa fixed so that omega_min(C=0) = 2K sin(pi/K) (free lattice). Tests E_q(C) - E_q(0) >= 0."""
import numpy as np, sys
K=int(sys.argv[1]); D=3; V=K**D; rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
def qm(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def qexp(x):
    n=np.sqrt((x**2).sum(0)); s=np.where(n>1e-14,np.sin(n/2)/np.where(n>1e-14,n,1),0.5); return np.concatenate([np.cos(n/2)[None],s*x])
shape=(K,)*D; sites=np.arange(V).reshape(shape); sh=lambda a,mu,d: np.roll(a,-d,axis=a.ndim-D+mu); E=D*V
def spectrum(C):
    U=np.stack([np.broadcast_to(qexp(np.array(C[mu])[:,None]/K)[:,0][:,None,None,None],(4,)+shape).copy() for mu in range(D)])
    H=np.zeros((3*E,3*E)); h=1e-4
    for i in range(D):
        for j in range(i+1,D):
            Ls=[U[i],sh(U[j],i,1),sh(U[i],j,1),U[j]]; ids=[i*V+sites,j*V+sh(sites,i,1),i*V+sh(sites,j,1),j*V+sites]
            Ls=[l.reshape(4,-1) for l in Ls]; ids=[q.reshape(-1) for q in ids]; P=V
            def f(x):
                q=[qm(qexp(x[3*k:3*k+3]),Ls[k]) for k in range(4)]
                return -2*qm(qm(q[0],q[1]),qm(qc(q[2]),qc(q[3])))[0]
            for a in range(12):
                for b in range(a,12):
                    def e(sa,sb):
                        x=np.zeros((12,P)); x[a]+=sa*h; x[b]+=sb*h; return f(x)
                    v=(e(1,1)-e(1,-1)-e(-1,1)+e(-1,-1))/(4*h*h)
                    ga=3*ids[a//3]+a%3; gb=3*ids[b//3]+b%3
                    np.add.at(H,(ga,gb),v)
                    if a!=b: np.add.at(H,(gb,ga),v)
    Gm=np.zeros((3*E,3*V))
    for mu in range(D):
        Um=U[mu].reshape(4,-1); xs=sites.reshape(-1); xp=sh(sites,mu,1).reshape(-1)
        for a in range(3):
            ep=qexp(1e-6*np.eye(3)[a][:,None]*np.ones((3,V))); Ad=qm(qm(Um,ep),qc(Um))[1:]/np.sin(0.5e-6)
            for b in range(3): Gm[3*(mu*V+xs)+b,3*xs+a]+=(a==b); Gm[3*(mu*V+xs)+b,3*xp+a]+=-Ad[b]
    Cm=np.zeros((3*E,9))
    for mu in range(D):
        for a in range(3): Cm[3*(mu*V+np.arange(V))+a,3*mu+a]=1
    S=np.concatenate([Gm,Cm],axis=1); u,s,_=np.linalg.svd(S,full_matrices=True); r=(s>1e-8*s.max()).sum()
    B=u[:,r:]; w=np.linalg.eigvalsh(B.T@H@B)
    return w
w0=spectrum([[0,0,0]]*3); kappa=(2*K*np.sin(np.pi/K))**2/w0[w0>1e-9].min()
Eq=lambda w: 0.5*np.sqrt(np.clip(kappa*w,0,None)).sum()
E0=Eq(w0); print(f"K={K}: dims {len(w0)}, E_q(0) = {E0:.4f}, omega_min(0) = {np.sqrt(kappa*w0.min()):.4f}")
print("abelian valley C = (c e3, 0, 0):")
for c in (0.5,1.0,2.0,np.pi,4.0,5.0,6.0):
    w=spectrum([[0,0,c],[0,0,0],[0,0,0]]); print(f"  c={c:.3f}: E_q - E_q(0) = {Eq(w)-E0:+.4f}, omega_min = {np.sqrt(max(kappa*w.min(),0)):.4f}, #neg eig {(w<-1e-9).sum()}")
print("random non-commuting C (|C_mu| ~ r):")
for r in (0.05,0.2,0.5,1.0,2.0):
    for t in range(3):
        C=rng.standard_normal((3,3)); C*=r/np.linalg.norm(C,axis=1,keepdims=True)
        w=spectrum(C); comm=sum(np.linalg.norm(np.cross(C[i],C[j]))**2 for i in range(3) for j in range(i+1,3))
        print(f"  r={r}: E_q - E_q(0) = {Eq(w)-E0:+.5f}  (sum|C_i x C_j|^2 = {comm:.3e}, min eig*kappa = {kappa*w.min():+.4f})",flush=True)
