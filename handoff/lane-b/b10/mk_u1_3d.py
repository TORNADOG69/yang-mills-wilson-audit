# MK (b=2) flow for U(1) in d=3: power rho^{b^{d-2}} = rho^2, then convolution c_n -> c_n^4. Effective Wilson beta from c_1 = I1/I0.
import numpy as np
from scipy.special import iv, ive
from scipy.optimize import brentq
phi=np.linspace(0,2*np.pi,16384,endpoint=False); M=300
def coeffs(r): z=r.mean(); return np.array([(r*np.cos(n*phi)).mean()/z for n in range(M)])
def rho_of(c): return c[0]+2*(c[1:,None]*np.cos(np.arange(1,M)[:,None]*phi)).sum(0)
def beff(c1): return brentq(lambda b: ive(1,b)/ive(0,b)-c1,1e-15,1e4) if 1e-12<c1<0.9999 else (np.inf if c1>=0.9999 else 0.0)
for beta in [2.,4.,8.,16.,32.]:
    r=np.exp(beta*(np.cos(phi)-1)); out=[]
    for s in range(8):
        c=coeffs(r); out.append(beff(c[1]))
        r2=np.maximum(r,0)**2; r2/=r2.max(); c2=coeffs(r2); c2=np.sign(c2)*np.abs(c2)**4; c2[0]=1
        r=np.maximum(rho_of(c2),1e-300); r/=r.max()
    print(f"U(1) d=3 Wilson beta={beta}: beta_eff along MK flow:", ' '.join(f"{x:.3f}" for x in out))
