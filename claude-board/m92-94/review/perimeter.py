# Lattice Maxwell (noncompact, beta=1) in 4D, N^4 torus: variance of the flux through an LxL square loop,
# i.e. the variance of the angle of a straight-pivot coarse plaquette at block size L.
# <Phi^2> = (1/N^4) sum_k |J(k)|^2 / khat^2 (Feynman gauge; loop is gauge invariant). Zero mode dropped.
import numpy as np
N=64
k=2*np.pi*np.arange(N)/N
kh2=4*np.sin(k/2)**2
# G2(k1,k2) = (1/N^2) sum_{k3,k4} 1/(kh1+kh2+kh3+kh4)
s34=(kh2[:,None]+kh2[None,:]).ravel()
K12=kh2[:,None]+kh2[None,:]
G2=np.zeros((N,N))
for i in range(N):
    for j in range(N):
        den=K12[i,j]+s34
        if i==0 and j==0: den=den[1:]
        G2[i,j]=np.sum(1.0/den)/N**2
def var(L):
    e1=np.exp(1j*k)
    S=lambda kk: np.abs(np.sum(np.exp(1j*np.outer(kk,np.arange(L))),axis=1))**2
    s=S(k); f=np.abs(1-np.exp(1j*k*L))**2
    # J_mu: edges along mu at nu=0 and nu=L: |S(k_mu)|^2 |1-e^{i k_nu L}|^2 ; J_nu similarly
    J2=s[:,None]*f[None,:]+f[:,None]*s[None,:]
    J2[0,0]=0
    return np.sum(J2*G2)/N**2
prev=None
for L in [1,2,4,8,16]:
    v=var(L)
    print("L=%2d  <Phi^2>*beta = %.4f   ratio to L: %.4f"%(L,v,v/L))
print("so with beta fine coupling, coarse plaquette angle fluctuation ~ sqrt(c L/beta); exceeds pi when L > pi^2 beta/c")
