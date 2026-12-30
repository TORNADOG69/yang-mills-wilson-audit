from fractions import Fraction as Fr
import numpy as np, math, sympy as sp
# (a) uniform measure on [0,1]: det(M_N-L_N)/det M_N
for N in range(0,8):
    M=sp.Matrix(N+1,N+1,lambda i,j: sp.Rational(1,i+j+1))
    ML=sp.Matrix(N+1,N+1,lambda i,j: sp.Rational(1,i+j+1)-sp.Rational(1,i+j+2))
    r=ML.det()/M.det(); print('N',N,'ratio',r,' 1/binom(2N+2,N+1)=',sp.Rational(1,math.comb(2*N+2,N+1)),r==sp.Rational(1,math.comb(2*N+2,N+1)))
# (b) Vandermonde: M_N, L_N use moments m_0..m_{2N+1}. Matching only degrees <=N does NOT keep them.
rng=np.random.default_rng(3); q=0.5; N=2
def mats(x,wt):
    m=[(wt*x**p).sum() for p in range(2*N+3)]
    M=np.array([[m[i+j] for j in range(N+1)] for i in range(N+1)]); L=np.array([[m[i+j+1] for j in range(N+1)] for i in range(N+1)]); return M,L
for natoms,deg in [(N+1,N),(2*N+2,2*N+1)]:
    x=np.sort(rng.uniform(0,q,natoms)); wt=rng.uniform(.5,1,natoms); xs=0.8
    V=np.vander(x,deg+1,increasing=True).T; c=np.linalg.solve(V,xs**np.arange(deg+1))
    alpha=0.5*min(wt/np.abs(c)); x2=np.append(x,xs); w2=np.append(wt-alpha*c,alpha)
    M0,L0=mats(x,wt); M1,L1=mats(x2,w2)
    print(f'atoms={natoms} match deg<={deg}: weights>=0 {np.all(w2>0)}; max|dM|={np.abs(M1-M0).max():.2e} max|dL|={np.abs(L1-L0).max():.2e}; mineig(qM-L) after={np.linalg.eigvalsh(q*M1-L1).min():.3e}; atom at {xs}>q')
