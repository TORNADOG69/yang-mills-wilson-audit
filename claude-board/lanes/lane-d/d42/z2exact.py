# exact enumeration of Z2 box with fixed boundary (same geometry as bx.c): E[sigma_p] for all-internal faces
import numpy as np, itertools, sys
def build(d,n):
    Lt=n+2
    def sid(x):
        s=0
        for m in range(d):
            if x[m]<0 or x[m]>=Lt: return -1
            s=s*Lt+x[m]
        return s
    inter=lambda x: all(1<=c<=n for c in x)
    sites=list(itertools.product(range(Lt),repeat=d))
    internal={}
    for x in sites:
        for mu in range(d):
            y=list(x); y[mu]+=1
            if sid(y)>=0 and inter(x) and inter(y): internal[(sid(x),mu)]=len(internal)
    pls=[]
    for x in sites:
        for mu in range(d):
            for nu in range(mu+1,d):
                y=list(x);y[mu]+=1; z=list(x);z[nu]+=1
                if sid(y)<0 or sid(z)<0: continue
                ls=[(sid(x),mu),(sid(y),nu),(sid(z),mu),(sid(x),nu)]
                if any(l in internal for l in ls):
                    pc=[2*x[m]+(m==mu)+(m==nu) for m in range(d)]
                    pls.append((ls,all(l in internal for l in ls),pc))
    return internal,pls
def exact(d,n,beta,bnd):  # bnd(l)-> +-1 for non-internal link l=(site,mu)
    internal,pls=build(d,n); NI=len(internal)
    res=None; Z=0
    faces=[p for p in pls if p[1]]
    for c in range(0,1<<NI,1<<min(NI,20)):
        k=min(1<<NI,1<<20)
        idx=np.arange(c,c+k)
        bits=1-2*((idx[:,None]>>np.arange(NI))&1)
        S=np.zeros(k); FF=np.zeros((k,len(faces)))
        def val(ls):
            v=np.ones(k)
            for l in ls: v=v*(bits[:,internal[l]] if l in internal else bnd(l))
            return v
        fi=0
        for (ls,isf,pc) in pls:
            v=val(ls); S+=v
            if isf: FF[:,fi]=v; fi+=1
        w=np.exp(beta*(S-len(pls)))
        Z+=w.sum(); r=(w[:,None]*FF).sum(0); res=r if res is None else res+r
    return res/Z,[p[2] for p in faces]
