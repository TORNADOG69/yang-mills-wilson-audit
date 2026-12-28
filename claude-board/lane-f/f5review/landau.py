# lowest Dirichlet eigenvalue E0(phi) of charge-field phi (=2 b s^2) on unit square; charged gluon: E0-2phi+2pi^2 <0 => unstable (Dirichlet trial => upper bound for threshold b s^2)
import numpy as np
try:
    import scipy.sparse as sp, scipy.sparse.linalg as sl
except ImportError: sp=None
M=60;h=1/M;N=M-1
def E0(phi):
    I=lambda i,j:i*N+j
    if sp is None: raise SystemExit("no scipy")
    r=[];c=[];d=[]
    for i in range(N):
        for j in range(N):
            r.append(I(i,j));c.append(I(i,j));d.append(4/h**2+0j)
            if i+1<N: r+= [I(i,j),I(i+1,j)];c+=[I(i+1,j),I(i,j)];d+=[-1/h**2]*2
            if j+1<N:
                p=np.exp(1j*phi*((i+1)*h-.5)*h)/h**2
                r+=[I(i,j),I(i,j+1)];c+=[I(i,j+1),I(i,j)];d+=[-p,-np.conj(p)]
    A=sp.csc_matrix((d,(r,c)),shape=(N*N,N*N))
    return sl.eigsh(A,k=1,sigma=0,which='LM',return_eigenvectors=False)[0].real
for bs2 in (7.2,9.87,11,12,12.8,14,16,20):
    e=E0(2*bs2);print(bs2,round(e,2),round(e-4*bs2+2*np.pi**2,2))
