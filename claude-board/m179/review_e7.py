"""Referee checks for E7 (independent of check_e7.py).
 (Finite-ring N=oo O(N) test: ring_branch.py.)
 SU(2) on the l=1 spatial torus in d=2+1 (two links), exact transfer matrix in the S^3 harmonic basis:
    zero-flux dominance at beta=x+iy, and size of the electric-flux splitting (e^{-S sqrt(beta)} or e^{-pi^2 beta}?)."""
import numpy as np, sys, time
from scipy.special import ive, gegenbauer, gammaln, eval_gegenbauer, eval_legendre
def basis(nmax,sec):
    q=nmax+26
    x,w=np.polynomial.legendre.leggauss(q); th=(x+1)*np.pi/2; wth=w*np.pi/2*np.sin(th)**2
    z,wz=np.polynomial.legendre.leggauss(q); keep=z>0; z=z[keep]; wz=wz[keep]*2
    F={}
    for n in range(nmax+1):
        for L in range(n+1):
            v=np.sin(th)**L*eval_gegenbauer(n-L,L+1,np.cos(th)); F[n,L]=v/np.sqrt((v*v*wth).sum())
    P={L:eval_legendre(L,z)*np.sqrt((2*L+1)/2.) for L in range(nmax+1)}
    blocks=[]
    for par in (0,1):
        lab=[(a,b,L) for a in range(sec[0],nmax+1,2) for b in range(sec[1],nmax+1,2) for L in range(par,min(a,b)+1,2)]
        if lab: blocks.append(lab)
    return th,wth,z,wz,F,P,blocks
def spec(S,b,nmax):
    th,wth,z,wz,F,P,blocks=S; s2=np.sin(th)**2; ev=[]
    e=2*s2[:,None,None]*s2[None,:,None]*(1-z*z)[None,None,:]
    c=ive(np.arange(1,nmax+2),b)/ive(1,b)
    W=np.exp(-b*e)*wth[:,None,None]*wth[None,:,None]*wz
    for lab in blocks:
        Ls=sorted({t[2] for t in lab}); M=np.zeros((len(lab),)*2,complex)
        idx={L:[i for i,t in enumerate(lab) if t[2]==L] for L in Ls}
        for L1 in Ls:
            for L2 in Ls:
                if L2<L1: continue
                w2=W@(P[L1]*P[L2])
                n1a=sorted({lab[i][0] for i in idx[L1]}); n1b=sorted({lab[i][1] for i in idx[L1]})
                n2a=sorted({lab[i][0] for i in idx[L2]}); n2b=sorted({lab[i][1] for i in idx[L2]})
                A1=np.array([[F[a,L1]*F[c_,L2] for c_ in n2a] for a in n1a]); B1=np.array([[F[a,L1]*F[c_,L2] for c_ in n2b] for a in n1b])
                X=np.einsum('acx,xy,bdy->abcd',A1,w2,B1,optimize=True).reshape(len(n1a)*len(n1b),-1)
                M[np.ix_(idx[L1],idx[L2])]=X; M[np.ix_(idx[L2],idx[L1])]=X.T
        d=np.array([c[a]*c[b_] for a,b_,_ in lab]); r=np.sqrt(d+0j)
        ev+=list(np.linalg.eigvals(r[:,None]*M*r[None,:]))
    ev=np.array(ev); return ev[np.argsort(-abs(ev))]
def B(nmax):
    S0=basis(nmax,(0,0)); S1=basis(nmax,(1,0))
    print("B  SU(2), l=1 torus, d=2+1, nmax",nmax)
    for x in (1,2,4,8,16,24,32):
        a=spec(S0,x+0j,nmax); e=spec(S1,x+0j,nmax); g=np.log(abs(a[0]/a[1])); sp=np.log(abs(a[0]/e[0]))
        row=[]
        for y in (.3,.584,1.,2.,3.):
            t=spec(S0,x+1j*y,nmax); row.append(round(np.log(abs(t[0]/t[1]))/g,3))
        f=spec(S1,x+.584j,nmax); t=spec(S0,x+.584j,nmax)
        print(f"  beta={x}: zero-flux gap {g:.4f} (gap*beta^(1/3)={g*x**(1/3):.3f}), flux splitting {sp:.3e} [Lambda={x**(51/121)*np.exp(-2.6917*x):.1e}, e^(-pi^2 b)={np.exp(-np.pi**2*x):.1e}], -ln(split)/sqrt b={-np.log(sp)/x**.5:.2f}; u(x+iy)/u(x), y=.3,.584,1,2,3: {row}; flux/vac split at y=.584: {np.log(abs(t[0]/f[0])):.2e}",flush=True)
t=time.time(); B(int(sys.argv[1]) if len(sys.argv)>1 else 16); print("time",round(time.time()-t))
