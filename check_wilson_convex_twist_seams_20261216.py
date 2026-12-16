"""Finite ring check of the action identities, not a Wilson Gibbs simulation."""
import numpy as np
rng = np.random.default_rng(20261216)

def evaluate(x,s,t,split=True):
    M=len(x); j=np.arange(M)
    cut=M//2 if split else 0
    s_count=np.zeros(M); t_count=s_count.copy()
    a=0.; mixed=0.; lengths=[]
    for r in range(1,4*M+1):
        edge=(j+r-1)%M
        s_count+=(edge==0); t_count+=(edge==cut)
        y=np.exp(1j*(s*s_count+t*t_count))*x[(j+r)%M]
        w=.1 * .5**r
        p=(x.conj()*y).real
        a+=w*p.sum()
        mixed-=w*np.dot(s_count*t_count,p)
        if np.any(s_count*t_count):
            lengths.append(r)
        if r==1:
            a+=.015*np.log1p(abs(x-y)**2).sum()
    return float(a),float(mixed),min(lengths)

err=np.zeros(2)
for M in (8,12,18,26):
    for i in range(12):
        x=rng.normal(size=M)+1j*rng.normal(size=M)
        s,t=rng.uniform(-np.pi,np.pi,2)
        split_phases=np.zeros(M); split_phases[0]=s; split_phases[M//2]=t
        one_phases=np.zeros(M); one_phases[0]=s+t
        g=np.r_[0.,np.cumsum(split_phases-one_phases)[:-1]]
        a,exact,first=evaluate(x,s,t)
        assert first>=M//2
        a1,_,_=evaluate(x*np.exp(1j*g),s,t,False)
        h=0.00015
        fd=sum(evaluate(x,s+i*h,t+j*h)[0]*i*j for i in (-1,1) for j in (-1,1))/(4*h*h)
        err=np.maximum(err,np.abs([a-a1,fd-exact]))
print('48 ring comparisons: gauge-split and mixed-derivative max errors',err)
assert np.all(err< [2e-13,1e-7])
