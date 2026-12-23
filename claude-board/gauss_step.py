# M28 Gaussian step check: block-constrained fluctuation operator in the twisted box, time decay uniform in T and block size?
# H = -D^2 (4D adjoint covariant Laplacian; spatial twist-eater m=(1,1,1) on L^3, time periodic, no time twist) + (kappa/b^2) Q^T Q,
# Q = average over b^4 blocks (blocks aligned so none straddles the spatial twist seam; links inside blocks are 1, so Q is a plain average).
# Measures max over space/color of |G(x,t; x0,0)| vs t, and the decay rate per block in time.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def Ad(i):
    R=-np.eye(3); R[i,i]=1; return R
def build(L,T,b,kappa):
    dims=(L,L,L,T); N=L*L*L*T
    def idx(c): return (((c[0]%L)*L+(c[1]%L))*L+(c[2]%L))*T+(c[3]%T)
    rows=[];cols=[];vals=[]
    grid=np.array(np.meshgrid(*[np.arange(n) for n in dims],indexing='ij')).reshape(4,-1).T
    for c in grid:
        s=idx(c)
        for i in range(4):
            Rf=Ad(i) if (i<3 and c[i]==L-1) else np.eye(3)
            cp=c.copy(); cp[i]+=1; t=idx(cp)
            for a in range(3):
                rows.append(3*s+a); cols.append(3*s+a); vals.append(2.0)
                for bb in range(3):
                    if Rf[a,bb]!=0:
                        rows+= [3*s+a,3*t+bb]; cols+=[3*t+bb,3*s+a]; vals+=[-Rf[a,bb],-Rf[a,bb]]
    H=sp.csr_matrix((vals,(rows,cols)),shape=(3*N,3*N))
    # block average Q
    blk=np.array([idx(c) for c in grid]); bid=((grid[:,0]//b)*(L//b)+grid[:,1]//b)*(L//b)+grid[:,2]//b; bid=bid*(T//b)+grid[:,3]//b
    nb=bid.max()+1
    Q=sp.csr_matrix((np.ones(N)/b**4,(bid,np.arange(N))),shape=(nb,N))
    Q3=sp.kron(Q,sp.eye(3))
    # reorder: our field index is 3*site+a with site=idx; grid order equals idx order (C-order) so fine
    return H+ (kappa/b**2)*(b**4)*(Q3.T@Q3), N
L=int(sys.argv[1]); b=int(sys.argv[2]); kappa=float(sys.argv[3])
for T in [int(x) for x in sys.argv[4].split(',')]:
    H,N=build(L,T,b,kappa)
    src=np.zeros(3*N); src[0]=1.0
    G=sla.spsolve(H.tocsc(),src).reshape(L,L,L,T,3)
    prof=np.abs(G).max(axis=(0,1,2,4))
    ts=np.arange(1,T//2)
    rate=-np.diff(np.log(prof[b:T//2:b]))            # per block in time
    print(f"L={L} b={b} kappa={kappa} T={T}: |G|(t) at t=b,2b,..: {np.array2string(prof[b:T//2:b],precision=2)}  decay per block: {np.array2string(rate,precision=3)}",flush=True)
