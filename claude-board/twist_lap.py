# Lowest eigenvalue of the 3D adjoint covariant Laplacian in the SU(2) twist-eater background m = (1,1,1):
# links = 1 except boundary-crossing links U_i(x_i = L-1) = Omega_i = i sigma_i. Continuum prediction: 2 pi^2 / L^2.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def Ad(i):  # adjoint action of i sigma_i on su(2) basis (rotation by pi about axis i)
    R=-np.eye(3); R[i,i]=1; return R
for L in [4,6,8,12,16]:
    N=L**3; idx=lambda x,y,z: ((x%L)*L+(y%L))*L+(z%L)
    rows=[];cols=[];vals=[]
    for x in range(L):
        for y in range(L):
            for z in range(L):
                s=idx(x,y,z); c=(x,y,z)
                for i in range(3):
                    # forward link U_i(c): Ad = Ad(i) if c_i == L-1 else 1
                    Rf=Ad(i) if c[i]==L-1 else np.eye(3)
                    cp=list(c); cp[i]+=1; t=idx(*cp)
                    cm=list(c); cm[i]-=1; u=idx(*cm)
                    Rb=Ad(i) if (c[i]-1)%L==L-1 else np.eye(3)   # link from c-i to c
                    for a in range(3):
                        rows.append(3*s+a); cols.append(3*s+a); vals.append(2.0)
                        for b in range(3):
                            if Rf[a,b]!=0: rows.append(3*s+a); cols.append(3*t+b); vals.append(-Rf[a,b])
                            if Rb[b,a]!=0: rows.append(3*s+a); cols.append(3*u+b); vals.append(-Rb[b,a])  # transpose = inverse
    M=sp.csr_matrix((vals,(rows,cols)),shape=(3*N,3*N))
    assert abs(M-M.T).max()<1e-12
    w=sla.eigsh(M,k=4,sigma=-1e-3,which='LM',return_eigenvectors=False)
    w=np.sort(w)
    print(f"L={L}: lowest eigenvalues {np.round(w,5)}  lambda_min*L^2={w[0]*L*L:.4f}  (continuum 2pi^2={2*np.pi**2:.4f}, lattice 4 sin^2(pi/2L)*2*L^2={8*np.sin(np.pi/(2*L))**2*L*L:.4f})")
