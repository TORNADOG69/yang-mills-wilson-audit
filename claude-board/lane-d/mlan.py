import sys, numpy as np
sq={2.3:0.369,2.4:0.268,2.5:0.188}
def parse(fn):
    d={k:[] for k in 'AaQq'}
    for l in open(fn):
        k=l[0]
        if k in d: d[k].append(list(map(float,l.split()[1:])))
    n=min(len(v) for v in d.values()); return {k:np.array(v[:n]) for k,v in d.items()}
def corr(A,Q,T,W):
    D=W-1; Tm=T//2; c=np.zeros(Tm+1); cnt=np.zeros(Tm+1)
    inter=[t for t in range(T) if t%W]
    # same-slab from Q (d=0..W-2), cross-slab from products of sub-averages
    for t in inter:
        for d in range(D):
            if t+d<T and (t+d)%W and t//W==(t+d)//W:
                sep=min(d,T-d)
                if sep<=Tm and not (sep>=2 and any(True for _ in [0]) and False): c[sep]+=Q[:,t*D+d].mean(); cnt[sep]+=1
    cs=c.copy(); cnts=cnt.copy(); c=np.zeros(Tm+1); cnt=np.zeros(Tm+1)
    for i,t1 in enumerate(inter):
        for t2 in inter[i+1:]:
            if t1//W==t2//W: continue
            sep=min(t2-t1,T-(t2-t1)); c[sep]+=(A[:,t1]*A[:,t2]).mean(); cnt[sep]+=1
    out=np.full(Tm+1,np.nan)
    for s in range(Tm+1):
        if cnt[s]>0: out[s]=c[s]/cnt[s]          # prefer cross-slab (two-level)
        elif cnts[s]>0: out[s]=cs[s]/cnts[s]
    return out
def jk(X,f,nb=40):
    n=len(X['A'])//nb*nb; bs=n//nb; full=f({k:v[:n] for k,v in X.items()}); reps=[]
    for i in range(nb):
        m=np.ones(n,bool); m[i*bs:(i+1)*bs]=False; reps.append(f({k:v[:n][m] for k,v in X.items()}))
    reps=np.array(reps); return full, np.sqrt((nb-1)*np.var(reps,axis=0))
for fn in sys.argv[1:]:
    beta=float(fn.split('_b')[1].split('_')[0]); a=sq[beta]; X=parse(fn); T=X['A'].shape[1]; W=int(fn.split('W')[1].split('.')[0]) if 'W' in fn else (3 if T%4 else 4)
    for kA,kQ,name in (('A','Q','raw'),('a','q','smeared')):
        f=lambda Y: corr(Y[kA],Y[kQ],T,W); c,ce=jk(X,f)
        print(f"{fn} {name} nouter={len(X['A'])} T={T} w={W} a*sqrt(sig)={a}")
        print("  C(t)/C(0):"," ".join(f"{c[t]/c[0]:.5f}({ce[t]/c[0]:.5f})" for t in range(len(c))))
        Tm=len(c)-1
        for b in sorted({1,max(1,round(0.369/a)),max(1,round(0.74/a))}):
            def qf(Y,b=b):
                c=f(Y); F=np.array([c[abs(u-b)]+c[(u+b) if u+b<=Tm else T-(u+b)]-2*c[u] for u in range(Tm+1)])
                return np.array([F[u+b]/F[u] if u+b<=Tm else np.nan for u in range(Tm+1)])
            q,qe=jk(X,qf)
            print(f"  b={b}: "+"  ".join(f"u={u} (u*sqrt(sig)={u*a:.2f}) q={q[u]:.3f}({qe[u]:.3f})" for u in range(1,Tm+1) if not np.isnan(q[u])))
            mf=lambda Y: -np.log(np.abs(f(Y)[1:]/f(Y)[:-1]))
        m,me=jk(X,mf); print("  m_eff(t->t+1)/sqrt(sig):"," ".join(f"{m[t]/a:.2f}({me[t]/a:.2f})" for t in range(len(m))))
        from scipy.optimize import brentq
        def mc(Y):
            c=f(Y); out=[]
            for t in range(len(c)-1):
                r=c[t+1]/c[t]; g=lambda m: np.cosh(m*(t+1-T/2))/np.cosh(m*(t-T/2))-r
                try: out.append(brentq(g,1e-6,20))
                except Exception: out.append(np.nan)
            return np.array(out)
        m,me=jk(X,mc); print("  m_cosh(t->t+1)/sqrt(sig):"," ".join(f"{m[t]/a:.2f}({me[t]/a:.2f})" for t in range(len(m))))
