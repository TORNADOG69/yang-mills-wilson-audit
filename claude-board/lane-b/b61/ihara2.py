import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
n=4; ks=np.arange(n); c=2*np.cos(2*np.pi*ks/n)
a=(c[:,None,None]+c[None,:,None]+c[None,None,:]).ravel(); V=n**3; E=3*V
r1=lambda b: iv(2,b)/iv(1,b)
def zeta_m1(x):
    if 1+5*x*x-6*x<=0: return np.inf
    return np.exp(-((E-V)*np.log(1-x*x)+np.sum(np.log(1+5*x*x-x*a))))-1
thr=np.sqrt(0.011)
for lab,f in (("Haar reference",lambda b:2*r1(b)),("with marginal-density factor e^{8b}",lambda b:2*r1(b)*np.exp(8*b))):
    bs=brentq(lambda b: (zeta_m1(f(b)) if np.isfinite(zeta_m1(f(b))) else 1e9)-thr,0.01,0.25)
    print(lab,"beta* =",round(bs,4))
    for b in (0.083,0.1,0.15,0.2,0.3,0.5,0.7,0.9):
        t=zeta_m1(f(b)); print("   beta %.3f  TrC<=%.4g  bound on X2 %.4g  margin %s"%(b,t,t*t, "%.2f"%(0.011/(t*t)) if np.isfinite(t) else "diverges"))
