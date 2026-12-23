# Quantitative stabilizer: ||g.U_vac - U_vac||^2 = sum_links |g(x) - Om_l g(x+mu) Om_l^{-1}|^2 for quaternion-valued g (R^4-linear).
# Spectrum of this quadratic form on R^4-valued fields on K^3 with twist-eater seam links; kernel should be the real constants.
import numpy as np, itertools, sys
K=int(sys.argv[1]); D=3
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
basis=[np.eye(2,dtype=complex)]+[1j*s for s in sig]   # quaternion basis 1, i s1, i s2, i s3
def conjmat(Om):
    M=np.zeros((4,4))
    for b in range(4):
        X=Om@basis[b]@Om.conj().T
        for a in range(4): M[a,b]=0.5*np.real(np.trace(basis[a].conj().T@X))
    return M
OM=[conjmat(1j*s) for s in sig]
sites=list(itertools.product(range(K),repeat=D)); idx={s:i for i,s in enumerate(sites)}; n=4*len(sites)
Q=np.zeros((n,n))
for x in sites:
    for mu in range(D):
        y=list(x); y[mu]=(y[mu]+1)%K; y=tuple(y)
        R=OM[mu] if x[mu]==K-1 else np.eye(4)
        row=np.zeros((4,n)); i,j=4*idx[x],4*idx[y]
        row[:,i:i+4]+=np.eye(4); row[:,j:j+4]-=R
        Q+=row.T@row
ev=np.linalg.eigvalsh(Q)
print(f"K={K}: lowest eigenvalues {np.round(ev[:6],4)}; predicted lambda1 = min(4sin^2(pi/K), 8sin^2(pi/2K)) = {min(4*np.sin(np.pi/K)**2, 8*np.sin(np.pi/(2*K))**2):.4f}")
