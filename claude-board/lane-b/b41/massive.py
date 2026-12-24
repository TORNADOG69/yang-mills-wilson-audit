from maxwell import *
from decomp import heat_bins
import numpy as np
from scipy.optimize import brentq
def zm(n,mL):
    m=mL/n; mu2=(2*np.sinh(m/2))**2
    c,_=z_modes(n,mu2,pols=1,excl0=False)
    return c.sum(), mu2, m
for n in [16,32]:
    print("n=",n)
    for mL in [1,2,4,6,8,10]:
        z,mu2,m=zm(n,mL)
        e,v=heat_bins(n,mu2,excl0=False,pols=1)
        # split at s=1/m^2 (block ~1/m) and s = n/(2m) (saddle)
        sm=1/m**2
        uv=sum(z_heat(n,mu2,1,False,bins=[1e-4,min(sm,e[-1])]))
        ir=z-uv
        print(f" mL={mL:4.1f} z={z:.4e} 2e^-mL={2*np.exp(-mL):.3e}  z(blocks<1/m)={uv:.3e} z(blocks>1/m)={ir:.3e}")
        print("    heat bins n_j:z_j ", " ".join(f"{n/2**j:.2g}:{x:.2e}" for j,x in enumerate(v)))
    f=lambda x: zm(n,x)[0]-0.022
    print(" mL at z=0.022:", brentq(f,1,15))
