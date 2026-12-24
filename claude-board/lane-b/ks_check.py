# Check: KS ground-state identity on one SU(2) link (class functions):
# sum E_{psi^2}|grad f|^2 = (2/g^2) <psi f,(H-E0) psi f>,  H = (g^2/2)(-Delta) - (1/g^2)... V(phi)
import numpy as np
from numpy.polynomial.legendre import leggauss
g2=0.9; N=60
xg,wg=leggauss(800); ph=(xg+1)*np.pi/2; w=wg*np.pi/2*(2/np.pi)*np.sin(ph)**2   # Haar class measure
chi=np.array([np.sin((n+1)*ph)/np.sin(ph) for n in range(N)])
dchi=np.array([((n+1)*np.cos((n+1)*ph)*np.sin(ph)-np.sin((n+1)*ph)*np.cos(ph))/np.sin(ph)**2 for n in range(N)])
V=-(2/g2)*np.cos(ph)*3.0   # potential: -(c) Re tr U, nonabelian magnetic term
Hm=np.diag((g2/2)*np.arange(N)*(np.arange(N)+2)) + (chi*w)@ (V[:,None]*chi.T)
E,Uv=np.linalg.eigh(Hm); psi=Uv[:,0]@chi; E0=E[0]
rng=np.random.default_rng(0)
for t in range(5):
    c=rng.normal(size=8)*np.exp(-np.arange(8)/2); f=c@chi[:8]; df=c@dchi[:8]
    lhs=(w*psi**2*df**2).sum()
    W=psi*f; Wc=chi@(w*W)    # coefficients of psi f
    rhs=(2/g2)*(Wc@(Hm-E0*np.eye(N))@Wc)
    print(f"{lhs:.10f} {rhs:.10f}")
