"""Exact zero-flux transfer matrix of 4D SU(2) Wilson theory on a spatial box of side l=1 (three links, three plaquettes),
at complex beta. States: gauge-invariant functions of (U1,U2,U3), basis R_{j,L}(theta) x (L1 L2 L3) angular invariants, j integer."""
import numpy as np, itertools, sys
from functools import lru_cache
from math import factorial as F, sqrt, pi
from scipy.special import eval_gegenbauer, ive, iv, lpmv, gammaln
from scipy.sparse.linalg import LinearOperator, eigs
def w3j(a,b,c,m1,m2,m3):
    if m1+m2+m3 or c<abs(a-b) or c>a+b or abs(m1)>a or abs(m2)>b or abs(m3)>c: return 0.
    t1=b-m1-c; t2=a+m2-c; t3=a+b-c; t4=a-m1; t5=b+m2
    s=0
    for t in range(max(0,t1,t2),min(t3,t4,t5)+1):
        s+=(-1)**t/(F(t)*F(t-t1)*F(t-t2)*F(t3-t)*F(t4-t)*F(t5-t))
    tri=F(a+b-c)*F(a-b+c)*F(-a+b+c)/F(a+b+c+1)
    return (-1)**(a-b-m3)*s*sqrt(tri*F(a+m1)*F(a-m1)*F(b+m2)*F(b-m2)*F(c+m3)*F(c-m3))
def ylm(l,m,x):
    am=abs(m); v=sqrt((2*l+1)/(4*pi)*F(l-am)/F(l+am))*lpmv(am,l,x)
    return v if m>=0 else (-1)**am*v
class Box:
    def __init__(s,J=4,par=(0,0,0),half=False,nt=None,ng=None,nf=None):
        """par: parity of L_a. half=True lets j be half-integer too (all flux sectors)."""
        s.J=J; nt=nt or 2*J+6; ng=ng or 2*J+6; nf=nf or 4*J+8
        jj=[k for k in range(0,2*J+1) if half or k%2==0]           # k=2j
        # theta quadrature: x=cos theta, weight (2/pi) sqrt(1-x^2)
        i=np.arange(1,nt+1); x=np.cos(i*pi/(nt+1)); wt=2/(nt+1)*np.sin(i*pi/(nt+1))**2
        s.x=x; sn=np.sqrt(1-x*x)
        s.rad=[]; s.lab=[]
        for a in range(3):
            lab=[(k,L) for L in range(par[a],2*J+1,2) for k in jj if L<=k]
            R=[]
            for k,L in lab:
                r=sn**L*eval_gegenbauer(k-L,L+1,x); r/=np.sqrt((wt*r*r).sum()); R.append(r*np.sqrt(wt))
            s.rad.append(np.array(R)); s.lab.append(lab)
        gx,gw=np.polynomial.legendre.leggauss(ng); gw=gw/2
        ph=2*pi*(np.arange(nf)+.5)/nf
        X12,X13,PH=np.meshgrid(gx,gx,ph,indexing='ij'); W=(gw[:,None,None]*gw[None,:,None]*np.ones(nf)/nf)
        s.ang={}
        Ls=[sorted({L for k,L in s.lab[a]}) for a in range(3)]; s.Ls=Ls
        A=[];s.trip=[]
        Y2={(L,m):ylm(L,m,X12) for L in Ls[1] for m in range(-L,L+1)}; Y3={(L,m):ylm(L,m,X13) for L in Ls[2] for m in range(-L,L+1)}
        for t in itertools.product(*Ls):
            if t[2]<abs(t[0]-t[1]) or t[2]>t[0]+t[1]: continue
            f=0j
            for m in range(-min(t[1],t[2]),min(t[1],t[2])+1):
                f=f+w3j(*t,0,m,-m)*Y2[t[1],m]*Y3[t[2],-m]*np.exp(-1j*m*PH)
            f=f.real if sum(t)%2==0 else f.imag
            f=f/np.sqrt((W*f*f).sum()); A.append((f*np.sqrt(W)).ravel()); s.trip.append(t)
        s.A=np.array(A)
        X23=X12*X13+np.sqrt(1-X12**2)*np.sqrt(1-X13**2)*np.cos(PH)
        s.g=[(1-c*c).ravel() for c in (X12,X13,X23)]; s.sn2=sn*sn
        s.idx=[[ [i for i,(k,L) in enumerate(s.lab[a]) if L==t[a]] for a in range(3)] for t in s.trip]
        s.shape=[tuple(map(len,ix)) for ix in s.idx]; s.off=np.cumsum([0]+[int(np.prod(q)) for q in s.shape]); s.n=s.off[-1]
        # potential sum_pairs (1/2 tr commutator -1) = -2 sum sin^2 sin^2 sin^2gamma
        S=s.sn2; s.V=-2*(np.einsum('a,b,g->abg',S,S,s.g[0])[:,:,None,:]+np.einsum('a,c,g->acg',S,S,s.g[1])[:,None,:,:]+np.einsum('b,c,g->bcg',S,S,s.g[2])[None])
    def set(s,b):
        s.b=b; s.E=np.exp(b*s.V)
        c=np.array([iv(k+1,b)*2/b for k in range(2*s.J+1)]); c=c/c[0]; s.c=c
        s.rc=[]
        for t,ix in zip(s.trip,s.idx):
            q=[np.array([np.sqrt(c[s.lab[a][i][0]]+0j) for i in ix[a]]) for a in range(3)]
            s.rc.append(np.einsum('i,j,k->ijk',*q).ravel())
        s.rc=np.concatenate(s.rc)
    def mv(s,v):
        v=v.ravel()*s.rc; nt=len(s.x); G=np.empty((nt,nt,nt,len(s.trip)),complex)
        for n,(ix,sh) in enumerate(zip(s.idx,s.shape)):
            t=v[s.off[n]:s.off[n+1]].reshape(sh)
            t=np.tensordot(t,s.rad[2][ix[2]],(2,0)); t=np.tensordot(s.rad[1][ix[1]].T,t,(1,1)); t=np.tensordot(s.rad[0][ix[0]].T,t,(1,1)); G[...,n]=t
        g=(G@s.A)*s.E; G=g@s.A.T; out=np.empty(s.n,complex)
        for n,(ix,sh) in enumerate(zip(s.idx,s.shape)):
            t=G[...,n]; t=np.tensordot(s.rad[0][ix[0]],t,(1,0)); t=np.tensordot(t,s.rad[1][ix[1]],(1,1)); t=np.tensordot(t,s.rad[2][ix[2]],(1,1))
            out[s.off[n]:s.off[n+1]]=t.ravel()
        return out*s.rc
    def top(s,b,k=4,tol=1e-9):
        s.set(b); k=min(k,s.n-2)
        w=eigs(LinearOperator((s.n,s.n),matvec=s.mv,dtype=complex),k=k,which='LM',tol=tol,return_eigenvectors=False,ncv=max(24,3*k))
        return w[np.argsort(-abs(w))]
if __name__=="__main__":
    import time
    for J in (2,3,4,5):
        t=time.time(); B=Box(J); a=B.top(1.); b=B.top(3.); 
        print(J,B.n,[f"{x.real:.6f}" for x in a/a[0]],[f"{x.real:.6f}" for x in b/b[0]],"%.1fs"%(time.time()-t),flush=True)
