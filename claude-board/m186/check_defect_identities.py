# M186: exact identities for Separation-KL's ratios on the quartet (period P = 4L; X = X_0, Y = X_L, Z = X_3L).
# M_Y = K_L(Ux,Y)/K_L(x,Y), M_Z = K_L(Ux,Z)/K_L(x,Z), U a measure-preserving map of the cut (here a permutation of a finite set).
# Claims: E_W[M_Y] = E_W[M_Z] = Tr(R_U T^P)/Tr T^P (rotation-defect partition function), E_W[M_Y M_Z] = 1, E_W[Delta] = 0.
import numpy as np
rng=np.random.default_rng(3); worst=0
for trial in range(300):
    n=rng.integers(3,8); X=rng.random((n,n)); T=X@X.T; T/=np.linalg.eigvalsh(T).max(); L=int(rng.integers(1,4)); P=4*L
    perm=rng.permutation(n); R=np.eye(n)[perm]          # (R f)(x) = f(Ux), U = perm
    KL=np.linalg.matrix_power(T,L); K2L=np.linalg.matrix_power(T,2*L); ZP=np.trace(np.linalg.matrix_power(T,P))
    Wt=KL[:,:,None]*K2L[None,:,:]*KL.T[None,:,:].transpose(0,1,2)  # placeholder, rebuilt below
    W=np.einsum('xy,yz,zx->xyz',KL,K2L,KL)/ZP
    MY=KL[perm,:][:,:,None]/KL[:,:,None]*np.ones((1,1,n)); MZ=(KL[perm,:]/KL)[:,None,:]*np.ones((1,n,1))
    EY=(W*MY).sum(); EZ=(W*MZ).sum(); EYZ=(W*MY*MZ).sum(); ED=(W*np.log(MY/MZ)).sum()
    tau=np.trace(R@np.linalg.matrix_power(T,P))/ZP
    worst=max(worst,abs(EY-tau),abs(EZ-tau),abs(EYZ-1),abs(ED))
print("max deviation over 300 random cases (E M_Y - tau, E M_Z - tau, E M_Y M_Z - 1, E Delta):",worst)
