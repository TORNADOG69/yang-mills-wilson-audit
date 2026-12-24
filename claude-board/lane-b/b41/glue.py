import numpy as np
# continuum free-particle gas estimate of z on time L, spatial (2L)^3: modes k = pi*m/L
def zfree(mL,g=1,M=40):
    r=np.arange(-M,M+1); X,Y,Z=np.meshgrid(r,r,r,indexing='ij')
    w=np.sqrt(mL**2+(np.pi**2)*(X**2+Y**2+Z**2))
    q=np.exp(-w); return g*np.sum(np.log1p(q)-np.log1p(-q))
Ls=2.0
for lab,ms in [("0++ m/sqrt(sigma)=3.4",3.4),("0++ 3.55",3.55),("0++ 3.7",3.7)]:
    print(lab, "z=",zfree(ms*Ls))
for lab,ms in [("2++ (g=5) 4.8",4.8),("2++ 5.0",5.0)]:
    print(lab, "z=",zfree(ms*Ls,5))
# threshold mL for single dof
from scipy.optimize import brentq
print("single dof threshold mL:",brentq(lambda x: zfree(x)-0.022,3,15))
