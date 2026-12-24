import numpy as np, sys
# Delta(t) = <P>_A(t) - <P>_B(t) vs distance from the frozen slab at t=0; binned errors (30 bins); folded t <-> L-t
for fn in sys.argv[1:]:
    d=np.load(fn); A=d['PA']; B=d['PB']; n=len(A); A=A[n//10:]; B=B[n//10:]; L=A.shape[1]
    Dl=A-B; nb=20; m=len(Dl)//nb*nb; Db=Dl[:m].reshape(nb,-1,L).mean(1)
    f=lambda x: np.array([0.5*(x[...,t]+x[...,(L-t)%L]) if t else x[...,0] for t in range(L//2+1)]).T
    Fb=f(Db); mu=Fb.mean(0); er=Fb.std(0,ddof=1)/np.sqrt(nb)
    print(f"{fn:26s} n={n}  Delta(dist 0..{L//2}): "+' '.join(f"{a:+.5f}({b:.5f})" for a,b in zip(mu,er)))
