import numpy as np, sys
for fn in sys.argv[1:]:
    X=np.loadtxt(fn, usecols=None, converters=None, dtype=float, comments=None, delimiter=None, skiprows=0, ndmin=2, encoding=None) if False else np.array([l.split()[1:] for l in open(fn) if l.startswith('S')],float)
    N,D=X.shape; beta=float(fn.split('_b')[1].split('_')[0])
    Xc=X-X.mean(0); C=Xc.T@Xc/(N-1)
    w=np.linalg.eigvalsh(C); diag=np.diag(C).mean()
    # split-half check of top eigenvalue (noise inflates sample top eigenvalue)
    h=N//2; C1=Xc[:h].T@Xc[:h]/(h-1); w1,V1=np.linalg.eigh(C1); v=V1[:,-1]; Xh=Xc[h:]; cross=(Xh@v).var()
    # k=0 modes per direction and color
    k0=max(((X[:, (np.arange(D)//3)%3==i][:, None] if False else None) or 0) for i in [0])
    print(f"{fn}: N={N} D={D} top_eig/beta={w[-1]/beta:.3f}  held-out top-dir var/beta={cross/beta:.3f}  mean diag/beta={diag/beta:.3f}  MP edge factor={(1+np.sqrt(D/N))**2:.2f}")
