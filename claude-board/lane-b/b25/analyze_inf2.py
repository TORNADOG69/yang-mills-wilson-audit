import numpy as np, sys
# UNFOLDED forward side: plaquettes based at t = 1..5 (t >= 1 touches no frozen link; distance = t). Fixes the fold mis-indexing found in C-B25.
for fn in sys.argv[1:]:
    d=np.load(fn); A=d['PA']; B=d['PB']; n=len(A); A=A[n//10:]; B=B[n//10:]; L=A.shape[1]
    Dl=A-B; nb=20; m=len(Dl)//nb*nb; Db=Dl[:m].reshape(nb,-1,L).mean(1)
    mu=Db.mean(0); er=Db.std(0,ddof=1)/np.sqrt(nb)
    rat=[mu[t]/mu[t+1] if abs(mu[t+1])>2*er[t+1] else np.nan for t in range(1,5)]
    print(f"{fn:26s} n={n} Delta(t=1..5): "+' '.join(f"{a:+.5f}({b:.5f})" for a,b in zip(mu[1:6],er[1:6]))+"  ratios t/t+1: "+' '.join(f"{r:.1f}" for r in rat))
