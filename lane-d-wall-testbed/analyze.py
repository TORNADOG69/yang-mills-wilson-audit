import numpy as np, sys
def load(fn,T):
    rows=[l.split()[1:] for l in open(fn) if l.startswith('M')]
    a=np.array(rows,float); return a[:,0],a[:,1],a[:,2:2+T],a[:,2+T:2+2*T]
def corr(O,T):
    O=O-O.mean()  # vacuum subtraction (mean is 0 by symmetry anyway)
    C=np.array([np.mean([O[:,t]*O[:,(t+d)%T] for t in range(T)],axis=0) for d in range(T//2+1)]).T  # per config
    return C
def jack(C,f,nb=20):
    n=len(C); bs=n//nb; est=[]
    for i in range(nb):
        m=np.concatenate([C[:i*bs],C[(i+1)*bs:]]).mean(0); est.append(f(m))
    est=np.array(est); return f(C.mean(0)), np.sqrt((nb-1)*np.var(est,axis=0))
T=int(sys.argv[1]); b=1
for fn in sys.argv[2:]:
    P,neg,O,Os=load(fn,T)
    print(f"== {fn}: N={len(P)} plaq={P.mean():.5f} negfrac={neg.mean():.4f}")
    for name,X in [('raw',O),('ape',Os)]:
        C=corr(X,T)
        meff=lambda m: np.log(np.abs(m[:-1]/m[1:]))
        def ratio(m):
            F=np.array([m[u-b]+m[u+b]-2*m[u] for u in range(b,len(m)-b)]); return F[1:]/F[:-1]
        c,ce=jack(C,lambda m:m/m[0])
        r,re=jack(C,ratio)
        print(f"  [{name}] C(t)/C(0): "+" ".join(f"{x:.3e}±{e:.1e}" for x,e in zip(c[:6],ce[:6])))
        print(f"  [{name}] filtered F(u+1)/F(u), u=1..: "+" ".join(f"{x:.3f}±{e:.3f}" for x,e in zip(r[:5],re[:5])))
