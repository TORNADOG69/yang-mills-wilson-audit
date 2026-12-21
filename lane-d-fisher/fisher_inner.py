import numpy as np, sys
for fn in sys.argv[1:]:
    A=np.array([l.split()[1:] for l in open(fn) if l.startswith('A')],float); B=np.array([l.split()[1:] for l in open(fn) if l.startswith('B')],float)
    beta=float(fn.split('_b')[1].split('_')[0]); N=len(A); h=N//2
    Ac=A-A.mean(0); Bc=B-B.mean(0)
    # direction from first half (symmetrized cross-covariance), unbiased cross-variance on second half
    C1=(Ac[:h].T@Bc[:h]+Bc[:h].T@Ac[:h])/(2*(h-1)); w,V=np.linalg.eigh(C1); v=V[:,-1]
    a=Ac[h:]@v; b=Bc[h:]@v; cross=np.mean(a*b)
    print(f"{fn}: N={N} gauge-averaged score: held-out cross-variance along top dir / beta = {cross/beta:.3f}   (half-1 top eig/beta {w[-1]/beta:.3f})")
