import numpy as np, sys
# Horizontal projection of the score covariance for center-valued pinned boundaries (flat, pi-flux):
# Ad(x)=1, so the residual-gauge tangent at x is range(d) (lattice gradient of su(2)-valued 0-forms on the slice).
for fn in sys.argv[1:]:
    L=int(fn.split('_L')[1].split('_')[0]); beta=float(fn.split('_b')[1].split('_')[0])
    X=np.array([l.split()[1:] for l in open(fn) if l.startswith('S') and len(l.split())==1+9*L**3],float)
    N,D=X.shape; N3=L**3
    def site(x1,x2,x3): return ((x1%L)*L+(x2%L))*L+(x3%L)
    G=np.zeros((D,3*N3))   # columns: (site, color)
    for x1 in range(L):
      for x2 in range(L):
        for x3 in range(L):
          s=site(x1,x2,x3); xs=[x1,x2,x3]
          for i in range(3):
            y=list(xs); y[i]+=1; sp=site(*y)
            for a in range(3):
              k=(s*3+i)*3+a
              G[k,s*3+a]+=1; G[k,sp*3+a]-=1
    Q,_=np.linalg.qr(G); r=np.linalg.matrix_rank(G); U,S,Vt=np.linalg.svd(G,full_matrices=False); Bv=U[:,S>1e-9]
    Ph=np.eye(D)-Bv@Bv.T
    Xc=X-X.mean(0); C=Xc.T@Xc/(N-1); Ch=Ph@C@Ph
    h=N//2
    def heldout(Cm,proj):
        C1=proj@(Xc[:h].T@Xc[:h]/(h-1))@proj; w,V=np.linalg.eigh(C1); v=V[:,-1]; return (Xc[h:]@v).var()
    w=np.linalg.eigvalsh(C); wh=np.linalg.eigvalsh(Ch)
    print(f"{fn}: N={N} D={D} vert dim={Bv.shape[1]}  top/beta full={w[-1]/beta:.3f} horiz={wh[-1]/beta:.3f}  held-out full={heldout(C,np.eye(D))/beta:.3f} horiz={heldout(Ch,Ph)/beta:.3f}  MP edge={(1+np.sqrt(D/N))**2:.2f}")
