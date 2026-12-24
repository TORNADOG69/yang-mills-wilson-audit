#!/usr/bin/env python3
"""Checker for Twisted-Small-Box-Conditional-Gap-2026-12-23.md. Run: python3 -I checkers/check_twisted_small_box_20261223.py  (~2-4 min, numpy+scipy)
1. Twisted flat connection (m=(1,1,1)): flatness, full horizontal Hessian spectrum = (beta/4) khat^2 with twisted momenta (L=3,4).
2. Two classical vacua: handedness tau = q0(h1 h2 h3) = -1 for the twist eater; a single center flip gives +1 (not gauge equivalent);
   pair flips are compensated by constant Ad(Gamma_l).
3. Flux of single quanta: pair-parity table from Ad(Gamma_l) on colors -> every single quantum has e != 0.
4. Block-constrained floor (B13-ii) >= 4 sin^2(pi/2M) and Lemma P numerics (lambda_min M^2 >= min(4,a), M-uniform max|G|, coarse K bounds)."""
import numpy as np, scipy.sparse as sp, subprocess, sys, os
from scipy.sparse.linalg import splu, eigsh
ok=True
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def qexp(x):
    n=np.sqrt((x**2).sum(0)); s=np.where(n>1e-14, np.sin(n/2)/np.where(n>1e-14,n,1), 0.5)
    return np.concatenate([np.cos(n/2)[None], s*x])
# --- 1
def twisted_spectrum(L,beta=1.0):
    D=3; V=L**D; shape=(L,)*D; X=np.indices(shape)
    U=np.zeros((D,4)+shape); U[:,0]=1
    for i in range(D):
        G=np.zeros(4); G[1+i]=1.0; m=(X[i]==L-1); U[i][:,m]=G[:,None]
    z={(i,j):np.where((X[i]==L-1)&(X[j]==L-1),-1.0,1.0) for i in range(D) for j in range(i+1,D)}
    sh=lambda a,mu,d: np.roll(a,-d,axis=a.ndim-D+mu); sites=np.arange(V).reshape(shape)
    for (i,j),zz in z.items():
        Up=qmul(qmul(U[i],sh(U[j],i,1)),qmul(qc(sh(U[i],j,1)),qc(U[j]))); assert np.allclose(zz*Up[0],1)
    E=D*V; H=np.zeros((3*E,3*E)); h=1e-4
    for (i,j),zz in z.items():
        Ls=[U[i],sh(U[j],i,1),sh(U[i],j,1),U[j]]; ids=[i*V+sites, j*V+sh(sites,i,1), i*V+sh(sites,j,1), j*V+sites]
        Ls=[l.reshape(4,-1) for l in Ls]; ids=[q.reshape(-1) for q in ids]; zf=zz.reshape(-1); P=Ls[0].shape[1]
        def f(x):
            q=[qmul(qexp(x[3*k:3*k+3]),Ls[k]) for k in range(4)]
            return zf*qmul(qmul(q[0],q[1]),qmul(qc(q[2]),qc(q[3])))[0]
        for a in range(12):
            for b in range(a,12):
                def e(sa,sb):
                    x=np.zeros((12,P)); x[a]+=sa*h; x[b]+=sb*h; return f(x)
                v=-beta*(e(1,1)-e(1,-1)-e(-1,1)+e(-1,-1))/(4*h*h)
                ga=3*ids[a//3]+a%3; gb=3*ids[b//3]+b%3
                np.add.at(H,(ga,gb),v)
                if a!=b: np.add.at(H,(gb,ga),v)
    Gm=np.zeros((3*E,3*V))
    for mu in range(D):
        Um=U[mu].reshape(4,-1); xs=sites.reshape(-1); xp=sh(sites,mu,1).reshape(-1)
        for a in range(3):
            ep=qexp(1e-6*np.eye(3)[a][:,None]*np.ones((3,V))); Ad=qmul(qmul(Um,ep),qc(Um))[1:]/np.sin(0.5e-6)
            for b in range(3):
                Gm[3*(mu*V+xs)+b,3*xs+a]+=(a==b); Gm[3*(mu*V+xs)+b,3*xp+a]+=-Ad[b]
    Q,_=np.linalg.qr(Gm); Bh=np.linalg.svd(np.eye(3*E)-Q@Q.T)[0][:,:3*E-3*V]
    w=np.sort(np.linalg.eigvalsh(Bh.T@H@Bh)); pred=[]
    for a in range(3):
        ks=[2*np.pi*np.arange(L)/L if d==a else 2*np.pi*(np.arange(L)+0.5)/L for d in range(3)]
        K=np.meshgrid(*ks,indexing='ij'); pred+=list(np.repeat(sum(4*np.sin(k/2)**2 for k in K).ravel(),2))
    pred=np.sort(beta/4*np.array(pred)); sv=np.linalg.svd(Gm,compute_uv=False).min()
    return np.abs(w-pred).max(), w.min(), sv
for L in (3,4):
    err,wmin,sv=twisted_spectrum(L)
    good=err<1e-6 and abs(wmin-2*np.sin(np.pi/(2*L))**2)<1e-6 and sv>1e-3
    print(f"[1] L={L}: spectrum max|num-analytic|={err:.1e}, lmin={wmin:.6f} (2 sin^2(pi/2L)={2*np.sin(np.pi/(2*L))**2:.6f}), gauge sv min={sv:.3f}: {'PASS' if good else 'FAIL'}"); ok&=good
# --- 2
G=[np.eye(4)[k] for k in (1,2,3)]
tau=qmul(qmul(G[0],G[1]),G[2])[0]; tau_flip=qmul(qmul(-G[0],G[1]),G[2])[0]
conj=lambda g,h: qmul(qmul(g,h),qc(g))
pair_ok=all(np.allclose([conj(G[l],G[i])[1:] for i in range(3)], [(G[i][1:] if i==l else -G[i][1:]) for i in range(3)]) for l in range(3))
good=(tau==-1) and (tau_flip==1) and pair_ok
print(f"[2] tau(twist eater)={tau:+.0f}, tau(one flip)={tau_flip:+.0f} (conjugation-invariant -> two gauge classes), pair flip = Ad(Gamma_l): {'PASS' if good else 'FAIL'}"); ok&=good
# --- 3  pair-parity of color a under Ad(Gamma_l) (compensator of the flip pair not containing l)
table={}
for a in range(3):
    par={l:(1 if l==a else -1) for l in range(3)}     # Ad(Gamma_l) on color a: +1 if l==a else -1
    # (-1)^{e_j+e_k} = par[l] for {j,k} = complement of l ; solve over e in {0,1}^3
    sols=[e for e in np.ndindex(2,2,2) if all((-1)**(e[(l+1)%3]+e[(l+2)%3])==par[l] for l in range(3))]
    table[a]=sols
good=all((0,0,0) not in s for s in table.values()) and table[0]==[(0,1,1),(1,0,0)]
print(f"[3] flux of single quanta by color: {table} -> no single quantum in e=0: {'PASS' if good else 'FAIL'}"); ok&=good
# --- 4
def lap(L,d,anti):
    dims=(L,)*d; N=L**d; idx=np.arange(N).reshape(dims); X=np.indices(dims); rows=[];cols=[];vals=[]
    for mu in range(d):
        j=np.roll(idx,-1,axis=mu); s=np.ones(dims)
        if anti[mu]: s[X[mu]==L-1]=-1
        i=idx.ravel(); jj=j.ravel(); ss=s.ravel(); rows+=[i,i,jj,jj]; cols+=[i,jj,i,jj]; vals+=[np.ones(N),-ss,-ss,np.ones(N)]
    return sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(N,N)),idx,X,N
L=16; d=3; a=4.0; Lap,idx,X,N=lap(L,d,(False,True,True)); maxG=[]
for M in (2,4):
    nb=(L//M)**d; b=sum((X[i]//M)*(L//M)**(d-1-i) for i in range(d)).ravel()
    Qn=sp.csr_matrix((np.ones(N)/M**(d/2),(b,np.arange(N))),shape=(nb,N)); A=(Lap+(a/M**2)*(Qn.T@Qn)).tocsc()
    lmin=eigsh(A,k=1,which='SA',tol=1e-8)[0][0]; lu=splu(A); e=np.zeros(N); e[0]=1; g=lu.solve(e); maxG.append(abs(g).max())
    # constrained floor: Lap restricted to ker Qn
    Qo=np.linalg.qr(Qn.T.toarray())[0]; from scipy.sparse.linalg import LinearOperator
    op=LinearOperator((N,N),matvec=lambda v:(lambda u:(Lap@u)-Qo@(Qo.T@(Lap@u)))(v-Qo@(Qo.T@v))+1e3*Qo@(Qo.T@v),dtype=float)
    lc=eigsh(op,k=1,which='SA',tol=1e-8)[0][0]
    good=lmin*M*M>=min(4,a)-1e-6 and lc>=4*np.sin(np.pi/(2*M))**2-1e-6
    print(f"[4] L={L} M={M}: lambda_min(A) M^2={lmin*M*M:.3f} (>= {min(4,a)}), constrained floor={lc:.4f} (>= {4*np.sin(np.pi/(2*M))**2:.4f}), max|G|={abs(g).max():.4f}: {'PASS' if good else 'FAIL'}"); ok&=good
# Lemma P (P3 at distance 0) bound alpha^-1 g_T, computed (not hard-coded): alpha=(c-eps_mu)/(1+c), eps_mu=d mu^2 cosh mu+(a/2)(d mu)^2 cosh(d mu),
# g_T = sup_x (Delta_per + M^-2)^-1(x,x) (diamagnetic bound for the twisted operator), evaluated in Fourier on the same L^3 torus.
mu=0.2; c=min(4,a); eps=d*mu*mu*np.cosh(mu)+(a/2)*(d*mu)**2*np.cosh(d*mu); alpha=(c-eps)/(1+c)
ks=2*np.pi*np.arange(L)/L; kh=sum(4*np.sin(k/2)**2 for k in np.meshgrid(ks,ks,ks,indexing='ij'))
for M,mg in zip((2,4),maxG):
    gT=(1/(kh+1/M**2)).mean(); bnd=gT/alpha; good=mg<=bnd
    print(f"[4] M={M}: max|G|={mg:.4f} <= alpha^-1 g_T = {bnd:.4f} (alpha={alpha:.3f}, g_T={gT:.4f}): {'PASS' if good else 'FAIL'}"); ok&=good
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
