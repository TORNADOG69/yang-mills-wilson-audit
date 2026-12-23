# Attack M34: block-constrained operator A_c = -D_c^2 + (a/M^2) P_B^c for a CHARGED scalar in a constant abelian background:
# link phase e^{i c/L} on every direction-1 link (holonomy e^{ic} around x1), periodic d=3 torus L^3 (one charged color component).
# P_B^c = projection onto covariantly constant functions in each block (in-block gauge where the phase is removed).
# Report lambda_min*M^2 and decay of |G(x,0)| per block along x2 (transverse) and x1 (along the holonomy), vs c.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
L=int(sys.argv[1]); M=int(sys.argv[2]); a=4.0
def build(c):
    N=L**3; idx=lambda x,y,z: ((x%L)*L+(y%L))*L+(z%L)
    rows=[];cols=[];vals=[]
    ph=np.exp(1j*c/L)
    for x in range(L):
        for y in range(L):
            for z in range(L):
                s=idx(x,y,z)
                for d,(dx,dy,dz) in enumerate([(1,0,0),(0,1,0),(0,0,1)]):
                    t=idx(x+dx,y+dy,z+dz); u=ph if d==0 else 1.0
                    rows+=[s,t,s,t]; cols+=[s,t,t,s]; vals+=[1,1,-u,-np.conj(u)]
    H=sp.csr_matrix((vals,(rows,cols)),shape=(N,N),dtype=complex)
    # covariant block projector: in block B, covariantly constant function f_x = e^{i c x1/L} * const (x1 measured from block origin)
    nb=(L//M)**3; Q=sp.lil_matrix((nb,N),dtype=complex)
    for x in range(L):
        for y in range(L):
            for z in range(L):
                b=((x//M)*(L//M)+(y//M))*(L//M)+(z//M)
                Q[b,idx(x,y,z)]=np.exp(1j*c*(x%M)/L)/M**1.5
    Q=Q.tocsr()
    return H+(a/M**2)*(Q.conj().T@Q), N, idx
for c in [0.0,0.5,1.0,2.0,np.pi,4.0,2*np.pi-0.3]:
    A,N,idx=build(c)
    lam=np.real(sla.eigsh(A,k=1,sigma=-0.01,which='LM',return_eigenvectors=False))[0]
    src=np.zeros(N,complex); src[0]=1
    G=sla.spsolve(A.tocsc(),src)
    g1=np.array([abs(G[idx(n,0,0)]) for n in range(0,L//2+1,M)]); g2=np.array([abs(G[idx(0,n,0)]) for n in range(0,L//2+1,M)])
    r1=-np.diff(np.log(g1)); r2=-np.diff(np.log(g2))
    print(f"L={L} M={M} c={c:.2f}: lambda_min*M^2={lam*M*M:.3f}  decay/block along x1 {np.round(r1,2)}  along x2 {np.round(r2,2)}",flush=True)
