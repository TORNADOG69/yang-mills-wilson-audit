# X49 illustration (C, tests nothing in d=4): quadratic smeared insertion in a 1D free field; zeta(lambda) = det(1 - 2 lambda B)^(-1/2) has BRANCH POINTS (no zeros) at 1/(2 eig);
# analyticity radius r = 1/(2||B||_op); prints r^2 * unfiltered <X1 X2>_c (normalization-free) as the lattice is refined.
# 1D toy of the slab kernel: G_ij = smeared covariance of a massive lattice field on a fixed physical interval, insertion = sum_i h_i :phi_i^2:.
import numpy as np
def kern(N, L=4.0, m=1.0, sep=1.0, w=0.5):
    a=L/N; x=np.arange(N)*a
    # lattice propagator of -d^2+m^2 on a periodic chain (physical units)
    k=2*np.pi*np.fft.fftfreq(N,d=a); Gk=1/(m*m+(2/a*np.sin(k*a/2))**2)
    C=np.real(np.fft.ifft(Gk))/a; Cxy=np.array([[C[(i-j)%N] for j in range(N)] for i in range(N)])
    h1=np.exp(-((x-1.0)/w)**2*4)*(np.abs(x-1.0)<w); h2=np.exp(-((x-1.0-sep)/w)**2*4)*(np.abs(x-1.0-sep)<w)
    h1*=a/ (h1.sum()*a); h2*=a/(h2.sum()*a)
    # insertion X_k = sum_i h_k(i) :phi_i^2: ; Gaussian: kernel B_k = sqrt(C) diag(h_k) sqrt(C)
    w_,U=np.linalg.eigh(Cxy); S=U@np.diag(np.sqrt(np.clip(w_,0,None)))@U.T
    B1=S@np.diag(h1)@S; B2=S@np.diag(h2)@S
    r=1/(2*np.linalg.norm(B1,2))                 # zeta = det(1-2 lambda B1)^(-1/2): branch points at lambda = 1/(2 eig)
    var=2*np.trace(B1@B1)                         # Var X_1 (diverges with N in higher d; in 1D :phi^2: is finite)
    V12=2*np.trace(B1@B2)                         # connected <X1 X2>
    return r, var, V12
for N in [32,64,128,256,512]:
    r,var,V=kern(N); print(f"N={N:4d}: r={r:.4f}  Var X1={var:.4f}  <X1X2>_c={V:.5f}  r^2*<X1X2>_c={r*r*V:.5f}")
