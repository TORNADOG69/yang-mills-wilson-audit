# M169 checks for Astra's PhaseSheets (5dcf45b).
import numpy as np, math
from scipy.special import iv
# (1) von Mises Fourier coefficient bound: |I_j(x)/I_0(x)| <= exp(-min(j^2/H0,|j|)/4) for x <= 6 beta < H0 = 1+6 beta
worst=-1
for beta in [0.5,1,2,5,10,30]:
    H0=1+6*beta
    for x in np.linspace(0,6*beta,61):
        for j in range(1,400):
            lhs=iv(j,x)/iv(0,x) if x>0 else 0.0
            rhs=math.exp(-min(j*j/H0,j)/4)
            if np.isfinite(lhs): worst=max(worst,lhs/rhs)
print("max ratio coefficient / claimed bound:",worst,"(<= 1 means the bound holds)")
# (2) the scalar rounding inequality |k - round(x)| <= 2 |k - x|^2 for integer k (claimed), and the corrected <= 4|k-x|^2
fails=[d for d in np.linspace(0,3,30001) if abs(0-round(d+1e-12)) > 2*d*d+1e-12]
print("2|k-x|^2 fails for d in about",(round(min(fails),4),round(max(fails),4)) if fails else None)
fails4=[d for d in np.linspace(0,3,30001) if abs(0-round(d+1e-12)) > 4*d*d+1e-12]
print("4|k-x|^2 failures:",len(fails4))
# (3) Sylvester Hadamard: A A^T = m I, and ||y||_1 >= m for y = A^T k, k != 0 integer (random tests)
for n in range(1,6):
    A=np.array([[1]]);
    for _ in range(n): A=np.kron(A,np.array([[1,1],[1,-1]]))
    m=A.shape[0]; assert (A@A.T==m*np.eye(m)).all()
    rng=np.random.default_rng(n); mn=min(np.abs(A.T@k).sum() for k in (rng.integers(-2,3,size=m) for _ in range(2000)) if np.any(k))
    print("m =",m," min ||A^T k||_1 over random nonzero k:",mn," >= m:",mn>=m)
