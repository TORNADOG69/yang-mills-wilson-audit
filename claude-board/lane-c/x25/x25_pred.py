# X25: two-component prediction for Lane D's D23 (beta 2.3, L = 6, smeared shear, T = 6, 12, 18).
# C(t) = A[e^{-m2 t} + e^{-m2(T-t)}] + B e^{-E_T T}[e^{-D t} + e^{-D(T-t)}], lattice units; calibrate B/A so that the cosh effective mass
# between t = 2 and 3 at T = 6 equals the measured smeared value 3.4 sqrt(sigma) (central) and its 1-sigma range 3.0-3.8.
import numpy as np
from scipy.optimize import brentq
asig=0.367; m2=5.3*asig; D=3.62*asig; ET=0.60
def C(t,T,r): return np.exp(-m2*t)+np.exp(-m2*(T-t)) + r*np.exp(-ET*T)*(np.exp(-D*t)+np.exp(-D*(T-t)))
def meff(t,T,r):   # cosh effective mass from C(t)/C(t+1)
    R=C(t,T,r)/C(t+1,T,r)
    return brentq(lambda m: np.cosh(m*(T/2-t))/np.cosh(m*(T/2-t-1))-R,1e-4,10)
for target in [3.0,3.4,3.8]:
    try:
        r=brentq(lambda r: meff(2,6,r)-target*asig,1e-6,1e6)
    except ValueError:
        print("target %.1f: no solution"%target); continue
    out=[]
    for T in [6,12,18]:
        out.append(" ".join("t%d:%.2f"%(t,meff(t,T,r)/asig) for t in [1,2,3,4,5] if t+1<=T/2))
    print("target %.1f sqrt(sigma) at T=6 -> B/A = %.3g"%(target,r))
    for T,o in zip([6,12,18],out): print("   T=%2d meff/sqrt(sigma): %s"%(T,o))
print("pure 2++ (no thermal piece): %.2f sqrt(sigma)"%(m2/asig))
