import sys, numpy as np
sq={2.3:0.369,2.4:0.268,2.5:0.188}   # a*sqrt(sigma), literature (Lucini-Teper / Fingberg-Heller-Karsch)
def load(fn,tag):
    rows=[list(map(float,l.split()[1:])) for l in open(fn) if l.startswith(tag)]
    return np.array(rows)
def corr(O):
    O=O-O.mean()
    T=O.shape[1]; return np.array([np.mean(O*np.roll(O,-t,axis=1)) for t in range(T//2+1)])
def jk(O,f,nb=40):
    n=len(O)//nb*nb; O=O[:n]; bs=n//nb
    full=f(O); reps=[]
    for i in range(nb):
        m=np.ones(n,bool); m[i*bs:(i+1)*bs]=False; reps.append(f(O[m]))
    reps=np.array(reps); err=np.sqrt((nb-1)*np.nanvar(reps,axis=0)); return full,err
for fn in sys.argv[1:]:
    beta=float(fn.split('_b')[1].split('_')[0]); a=sq[beta]
    for tag in 'SM':
        O=load(fn,tag)
        if len(O)<200: continue
        T=O.shape[1]
        print(f"{fn} {tag} n={len(O)} T={T} a*sqrt(sig)={a}")
        c,ce=jk(O,corr); print("  C(t)/C(0):"," ".join(f"{c[t]/c[0]:.4f}({ce[t]/c[0]:.4f})" for t in range(len(c))))
        for b in sorted(set([1,max(1,round(a and 0.369/a))])):
            def qf(O,b=b):
                c=corr(O); Tm=len(c)-1
                F=[c[abs(u-b)]+c[min(u+b,T-u-b) if u+b>Tm else u+b]-2*c[u] for u in range(Tm+1)]
                F=np.array(F); return np.array([F[u+b]/F[u] if u+b<=Tm else np.nan for u in range(Tm+1)])
            q,qe=jk(O,qf)
            print(f"  b={b}: "+" ".join(f"u={u}(u*sqrt(sig)={u*a:.2f}) q={q[u]:.3f}({qe[u]:.3f})" for u in range(len(q)) if not np.isnan(q[u])))
