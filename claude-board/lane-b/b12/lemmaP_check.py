# B14 numerics: A = Delta_tw + (a/M^2) P_B (one twisted color, d=3, antiperiodic in directions 1,2), P_B = projection on block-constants.
# Checks: (1) lambda_min(A)*M^2 >= min(4,a); (2) pointwise G(x,y) decay rate per block and max|G| (M-uniform?);
# (3) Ktilde = Q G Q*/M^2 (normalized block indicators): lambda_min, decay; (4) constrained C = G - G Q*(QGQ*)^{-1} Q G decay.
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import splu, eigsh
L=int(sys.argv[1]); a=4.0; d=3
dims=(L,)*d; N=L**d; idx=np.arange(N).reshape(dims); X=np.indices(dims)
anti=(False,True,True)
def lap():
    rows=[];cols=[];vals=[]
    for mu in range(d):
        j=np.roll(idx,-1,axis=mu); s=np.ones(dims)
        if anti[mu]: s[X[mu]==L-1]=-1
        i=idx.ravel(); jj=j.ravel(); ss=s.ravel()
        rows+= [i,i,jj,jj]; cols+=[i,jj,i,jj]; vals+=[np.ones(N),-ss,-ss,np.ones(N)]
    return sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(N,N))
Lap=lap()
for M in [2,4,8]:
    if L%M: continue
    nb=(L//M)**d; b=sum((X[i]//M)*(L//M)**(d-1-i) for i in range(d)).ravel()
    Qn=sp.csr_matrix((np.ones(N)/M**(d/2),(b,np.arange(N))),shape=(nb,N))   # normalized block indicators (rows orthonormal)
    PB=Qn.T@Qn
    A=(Lap+(a/M**2)*PB).tocsc(); lu=splu(A)
    lmin=eigsh(A,k=1,which='SA',tol=1e-8)[0][0]
    y=0; e=np.zeros(N); e[y]=1; g=lu.solve(e)
    # decay along direction 0 (periodic for this color) from site 0, in block units
    line=np.array([abs(g[idx[r,0,0]]) for r in range(L//2+1)])
    K=np.column_stack([Qn@lu.solve(Qn.T[:,B].toarray().ravel()) for B in range(nb)])/M**2
    kev=np.linalg.eigvalsh((K+K.T)/2)
    # constrained covariance column at y: C e_y = G e - G Q*(Q G Q*)^{-1} Q G e
    QG=Qn@g; corr=lu.solve(Qn.T@np.linalg.solve(K*M**2,QG)); c=g-corr
    cline=np.array([abs(c[idx[r,0,0]]) for r in range(L//2+1)])
    def rate(v,r0,r1): return -np.log(v[r1]/v[r0])/((r1-r0)/M)
    r1=L//2; r0=max(1,r1-M)
    print(f"L={L} M={M}: lmin*M^2={lmin*M*M:.3f} (bound min(4,a)={min(4,a)}) | max|G|={abs(g).max():.4f} | G rate/block={rate(line,r0,r1):.3f}"
          f" | Ktilde eig min={kev.min():.4f} max={kev.max():.4f} | C(0,0)={c[0]:.4f} C rate/block={rate(cline,r0,r1):.3f}",flush=True)
