"""Checks for Wilson-No-Growth-Requirement-2026-12-30.md. (a) half-strip bound with growth allowed on the sides; (b) the chain model: fine at real beta, growth at complex beta."""
import numpy as np
# (a) finite differences on 0<x<X, |y|<pi/2: side data gam(x)e^{-x}, end data 0; compare on the axis with (2/pi) e^{-x} int gam
from scipy.sparse import lil_matrix; from scipy.sparse.linalg import spsolve
def solve(side,end,X=10.,n=60):
    h=np.pi/n; m=int(X/h); ys=-np.pi/2+h*np.arange(1,n); xs=h*np.arange(1,m); N=(n-1)*(m-1)
    A=lil_matrix((N,N)); b=np.zeros(N); f=lambda i,j:(i)*(n-1)+j
    for i in range(m-1):
        for j in range(n-1):
            k=f(i,j); A[k,k]=4
            for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
                a,c=i+di,j+dj
                if c<0 or c>=n-1: b[k]+=side(xs[i])
                elif a<0: b[k]+=end(ys[c])
                elif a>=m-1: pass
                else: A[k,f(a,c)]=-1
    v=spsolve(A.tocsr(),b).reshape(m-1,n-1); return xs,v[:,n//2-1]
for name,g,I in (("gam=1/(1+x)^2",lambda x:1/(1+x)**2,1.),("gam=exp(-2x)",lambda x:np.exp(-2*x),.5),("gam=1 (not integrable)",lambda x:1.,np.inf)):
    xs,v=solve(lambda x:g(x)*np.exp(-x),lambda y:0.); r=v*np.exp(xs); print("(a)",name,"e^x h(x,0) at x=1,2,4,6:",["%.3f"%np.interp(q,xs,r) for q in(1,2,4,6)],"bound (2/pi)int gam = %.3f"%(2/np.pi*I))
xs,v=solve(lambda x:0.,lambda y:np.cos(y)); print("    end data cos y: e^x v(x,0) =",["%.3f"%np.interp(q,xs,v*np.exp(xs)) for q in(1,2,4)],"(exact 1)")
# (b) chain with states 0 and 1..q: T = D [e^{-bJ} 1 1^t + (1-e^{-bJ}) I] D, D^2=diag(1,w,..,w), w=e^{-bE}
def ev(b,E=8.,lq=16.,J=.5):
    q=np.exp(lq); w=np.exp(-b*E); e=np.exp(-b*J); M=np.array([[1,e*np.sqrt(q*w+0j)],[e*np.sqrt(q*w+0j),w*(1+(q-1)*e)]]); l=np.linalg.eigvals(M); l=l[np.argsort(-abs(l))]; return l[0],l[1],(1-e)*w
Gr=[(b,np.log(abs(ev(b)[0])/max(abs(ev(b)[1]),abs(ev(b)[2])))) for b in (.5,1,1.5,1.8,2,2.2,2.5,3,5,8)]
print("(b) real beta: gap",["%.2g:%.3f"%x for x in Gr],"min over [.2,10]: %.3f"%min(np.log(abs(ev(b)[0])/max(abs(ev(b)[1]),abs(ev(b)[2]))) for b in np.linspace(.2,10,2000)))
# the exceptional arc: |lambda0|=|lambda1| iff tr^2/det is in [0,4]; its ends are tr=0 and the branch point tr^2=4det
from scipy.optimize import brentq
def td(b,E=8.,lq=16.,J=.5):
    e=np.exp(-b*J); qw=np.exp(lq-b*E); w=np.exp(-b*E); m=qw*e+w*(1-e); return 1+m, m-qw*e*e
def newton(f,z):
    for _ in range(60): h=1e-6; z=z-f(z)*2*h/(f(z+h)-f(z-h))
    return z
disc=lambda z:td(z)[0]**2-4*td(z)[1]
a=newton(lambda z:td(z)[0],1.9+.39j); b1=newton(disc,1.89+.16j); b2=newton(disc,1.855+.58j)
print("    exceptional arc from branch point %.4f+%.4fi through tr=0 at %.4f+%.4fi to %.4f+%.4fi (horn half-width .584, half of it .292)"%(b1.real,b1.imag,a.real,a.imag,b2.real,b2.imag))
def follow(path):
    l=max(ev(path[0])[:2],key=abs)
    for z in path[1:]:
        c=ev(z)[:2]; k=int(abs(c[1]-l)<abs(c[0]-l)); l=c[k]; o=c[1-k]
    return np.log(abs(l/o))
up=1.86+1j*np.linspace(0,.37,3701); across=np.linspace(1.86,1.92,2401)+.37j
print("    path: up at Re 1.86 to Im .37, then right. log|vacuum/other| (negative = growth in t):",["%.3f: %.3f"%(across[n].real,follow(np.concatenate([up,across[1:n+1]]))) for n in (1,400,800,1000,1600,2400)])
