import sys, numpy as np
from scipy.optimize import brentq
def parse(fn):
    d={k:[] for k in 'AaQq'}
    for l in open(fn):
        if l[0] in d: d[l[0]].append(list(map(float,l.split()[1:])))
    n=min(len(v) for v in d.values()); return {k:np.array(v[:n]) for k,v in d.items()}
def corr(A,Q,T,W):
    D=W-1; Tm=T//2; inter=[t for t in range(T) if t%W]; mu=A[:,inter].mean()
    cs=np.zeros(Tm+1); ns=np.zeros(Tm+1); cc=np.zeros(Tm+1); nc=np.zeros(Tm+1)
    for t in inter:
        for d in range(D):
            if t+d<T and (t+d)%W and t//W==(t+d)//W: cs[d]+=Q[:,t*D+d].mean()+((A[:,t]-mu)*(A[:,t+d]-mu)).mean(); ns[d]+=1
    for i,t1 in enumerate(inter):
        for t2 in inter[i+1:]:
            if t1//W==t2//W: continue
            sep=min(t2-t1,T-(t2-t1)); cc[sep]+=((A[:,t1]-mu)*(A[:,t2]-mu)).mean(); nc[sep]+=1
    return np.array([cc[s]/nc[s] if nc[s] else cs[s]/ns[s] for s in range(Tm+1)])
def jk(X,f,nb=40):
    n=len(X['A'])//nb*nb; bs=n//nb; full=f({k:v[:n] for k,v in X.items()}); reps=[]
    for i in range(nb):
        m=np.ones(n,bool); m[i*bs:(i+1)*bs]=False; reps.append(f({k:v[:n][m] for k,v in X.items()}))
    reps=np.array(reps); return full, np.sqrt((nb-1)*np.nanvar(reps,axis=0))
for fn in sys.argv[1:]:
    X=parse(fn); T=X['A'].shape[1]; W=4
    for kA,kQ,name in (('A','Q','smeared'),('a','q','raw')):
        f=lambda Y: corr(Y[kA],Y[kQ],T,W)
        c,ce=jk(X,f)
        def mc(Y):
            c=f(Y); out=[]
            for t in range(len(c)-1):
                r=c[t+1]/c[t]
                try: out.append(brentq(lambda m: np.cosh(m*(t+1-T/2))/np.cosh(m*(t-T/2))-r,1e-6,20))
                except Exception: out.append(np.nan)
            return np.array(out)
        m,me=jk(X,mc)
        print(f"{fn} {name} nouter={len(X['A'])}: C/C0 "+" ".join(f"{c[t]/c[0]:.4f}({ce[t]/c[0]:.4f})" for t in range(len(c)))+" | m_cosh "+" ".join(f"{a:.3f}({b:.3f})" for a,b in zip(m,me)))
