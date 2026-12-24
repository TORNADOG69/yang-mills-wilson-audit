# B13 check: lambda_min of the Feynman-gauge Hodge Laplacian on 1-forms (d*d + dd*) for ONE color component of the twisted background
# (periodic in direction a, antiperiodic in the other two), restricted to fluctuations with vanishing block averages
# (Q_k A = 0: average of A_mu over the fine mu-links based in each M^3 block), spatial L^3 or 4D L^3 x T (time periodic large T as a proxy for R).
# Reports lambda_min * M^2 (block Poincare constant) and the unconstrained lambda_min vs 8 sin^2(pi/2L).
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh, LinearOperator
def build(dims, anti):
    D=len(dims); N=int(np.prod(dims)); idx=np.arange(N).reshape(dims)
    def shift(mu,s):   # matrix S with (S f)(x) = sign * f(x + s e_mu)
        j=np.roll(idx,-s,axis=mu).ravel(); sign=np.ones(dims)
        if anti[mu]:
            X=np.indices(dims)[mu]
            if s==1: sign[X==dims[mu]-1]=-1
            else: sign[X==0]=-1
        return sp.csr_matrix((sign.ravel(),(idx.ravel(),j)),shape=(N,N))
    I=sp.identity(N,format='csr')
    dF=[shift(mu,1)-I for mu in range(D)]             # forward difference (with twist)
    # Hodge Laplacian on 1-forms = sum_nu dB_nu^T dF_nu ... for an abelian field the Feynman-gauge Laplacian is componentwise scalar Laplacian
    lap=sum(dF[nu].T@dF[nu] for nu in range(D))
    return sp.block_diag([lap]*D,format='csr'), idx, N, D
def Qmat(dims,M,N,D,idx):
    blocks=tuple(d//M for d in dims); nb=int(np.prod(blocks))
    bid=np.zeros(dims,int)
    X=np.indices(dims); b=sum((X[i]//M)*int(np.prod(blocks[i+1:])) for i in range(D))
    rows=[]; cols=[]; vals=[]
    for mu in range(D):
        rows+=list(mu*nb+b.ravel()); cols+=list(mu*N+idx.ravel()); vals+=[1.0/M**D]*N
    return sp.csr_matrix((vals,(rows,cols)),shape=(D*nb,D*N))
def lam_min(dims,anti,M):
    A,idx,N,D=build(dims,anti)
    if M is None:
        return eigsh(A,k=1,sigma=-1e-3,which='LM')[0][0] if False else eigsh(A,k=1,which='SA',tol=1e-10)[0][0]
    Q=Qmat(dims,M,N,D,idx).toarray()
    Qo,_=np.linalg.qr(Q.T)   # orthonormal basis of range(Q^T)
    pen=1e3
    def mv(v):
        v=v-Qo@(Qo.T@v); w=A@v; w=w-Qo@(Qo.T@w); return w+pen*(Qo@(Qo.T@np.zeros_like(v)))
    op=LinearOperator(A.shape,matvec=lambda v: mv(v)+pen*(Qo@(Qo.T@v)),dtype=float)
    return eigsh(op,k=1,which='SA',tol=1e-9)[0][0]
for D,T in [(3,None),(4,16)]:
    for L in [8,16]:
        dims=(L,)*3 if D==3 else (L,L,L,T)
        anti=(False,True,True) if D==3 else (False,True,True,False)
        lu=lam_min(dims,anti,None)
        out=[f"D={D} L={L}{'' if D==3 else f' T={T}'}: unconstrained lmin={lu:.5f} (8sin^2(pi/2L)={8*np.sin(np.pi/(2*L))**2:.5f})"]
        for M in [2,4]:
            if D==4 and L==16 and M==2: out.append("M=2 skipped (size)"); continue
            l=lam_min(dims,anti,M); out.append(f"M={M}: lmin={l:.4f} lmin*M^2={l*M*M:.3f}")
        print(" | ".join(out),flush=True)
