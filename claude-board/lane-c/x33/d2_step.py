# X33: d = 2 SU(2) blocking step is exact: with axial gauge, plaquettes are independent; a 2x2 coarse plaquette holonomy is a product of 4
# (conjugated) independent fine plaquette holonomies, so coarse character coefficients are a_j^4 (Migdal; V). Check by Monte Carlo.
import numpy as np
from scipy.special import iv
rng=np.random.default_rng(3)
def sample_plaq(beta,n):
    # SU(2) heat-bath: x0 density ~ sqrt(1-x0^2) exp(beta x0) on [-1,1] (Wilson weight exp(beta*1/2 tr U)), Creutz/Kennedy-Pendleton-free rejection
    out=[]
    while len(out)<n:
        x=rng.uniform(-1,1,4*n); u=rng.uniform(0,1,4*n)
        acc=u<np.sqrt(1-x**2)*np.exp(beta*(x-1))
        out.extend(x[acc].tolist())
    x0=np.array(out[:n]); v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; r=np.sqrt(1-x0**2)
    return np.column_stack([x0,r[:,None]*v])
def qmul(a,b):
    a0,a1,a2,a3=a.T; b0,b1,b2,b3=b.T
    return np.column_stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def rand_su2(n):
    q=rng.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1)[:,None]
def conj(a): return a*np.array([1,-1,-1,-1])
def chi_over_d(x0,j):  # chi_j(theta)/d_j with cos(theta/2)... here x0 = 1/2 tr U = cos(phi), chi_j = sin((2j+1)phi)/sin(phi)
    phi=np.arccos(np.clip(x0,-1,1)); return np.mean(np.sin((2*j+1)*phi)/np.sin(phi))/(2*j+1)
n=400000
for beta in [1.0,2.0,3.0]:
    P=[sample_plaq(beta,n) for _ in range(4)]
    g=[rand_su2(n) for _ in range(4)]   # arbitrary path conjugations (class functions are conjugation invariant)
    C=qmul(qmul(g[0],qmul(P[0],conj(g[0]))), qmul(g[1],qmul(P[1],conj(g[1]))))
    C=qmul(C, qmul(qmul(g[2],qmul(P[2],conj(g[2]))), qmul(g[3],qmul(P[3],conj(g[3])))))
    for j in [0.5,1.0]:
        aj=iv(2*j+1,beta)/iv(1,beta)
        print("beta %.1f j %.1f: a_j^4 = %.5f, MC coarse = %.5f"%(beta,j,aj**4,chi_over_d(C[:,0],j)))
