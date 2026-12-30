"""E22 checks: Haar variance; two-state chains (rare long-lived events); exponent bookkeeping."""
import numpy as np
from math import *
PI=pi
rng=np.random.default_rng(3)
q=rng.normal(size=(10**6,4)); q/=np.linalg.norm(q,axis=1)[:,None]; x=q[:,0]
print("Haar: var(tr/2)=%.4f, (1+<chi_1>)/4=%.4f"%(x.var(),(1+(4*x*x-1).mean())/4))
# alpha for product of independent two-state stationary chains: brute-force optimum over sign functions vs 4*sum p_j e^{-m_j t}
def chain(p,m,t):
    r=exp(-m*t); pi=np.array([1-p,p]); return np.diag(pi)@(r*np.eye(2)+(1-r)*np.outer(np.ones(2),pi))
for t in (1.,4.):
    P=np.ones((1,1)); b=0
    for p,m in ((.2,.5),(.05,.2),(.01,.05)): P=np.kron(P,chain(p,m,t)); b+=4*p*exp(-m*t)
    pi=P.sum(1); C=P-np.outer(pi,pi); n=len(pi); best=max(np.abs((np.array([1 if k>>i&1 else -1 for i in range(n)])@C)).sum() for k in range(2**n))
    print("t=%g sup cov of |f|,|g|<=1: %.5f, bound %.5f"%(t,best,b))
mj=[1/log(j+2)**2*1. for j in range(1,200000)]  # p_j=e^{-1/m_j}=exp(-ln^2 j), summable; m_j->0
for t in (1e1,1e2,1e3):
    s=sum(exp(-1/m-m*t) for m in mj); print("t=%g sum p_j e^{-m_j t}=%.3g, slope exponent %.2f, 2 sqrt t=%.1f"%(t,s,-log(s)/log(t) if s>0 else inf,2*sqrt(t)))
# exponents: need g>0
def g(d,s,e,A):
    w=1-2/PI*asin(tanh(2*PI/A)); return min(w*(d-s-2*e)/2-(1-w)*(4+e),(d-s-2*e)/2)
for d,s,e in ((1,0,.4),(1,.8,.05),(.2,.1,.02)):
    A=8
    while g(d,s,e,A)<=0: A*=2
    print("d=%g s=%g eps=%g: A=%d g=%.4f"%(d,s,e,A,g(d,s,e,A)))
