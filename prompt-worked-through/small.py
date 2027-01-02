import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
# (a) rotor: theta=0 and pi, box number z(n)=2logZ(n)-logZ(2n) and sign average r(2n)
k=np.arange(-400,401)
print("t    z0(t)   z_pi(t)   r(2t)   bound e^(z0)/2")
for t in (2.,4,8,10,12,20):
    Z=lambda t,s: np.exp(-t*(k-s)**2/2).sum()
    z0=2*np.log(Z(t,0))-np.log(Z(2*t,0)); zp=2*np.log(Z(t,.5))-np.log(Z(2*t,.5)); r=Z(2*t,.5)/Z(2*t,0)
    print(t,round(z0,5),round(zp,5),round(r,5),round(np.exp(z0)/2,5))
# (b) 2D SU(2): four plaquettes into one; match spin 1/2, defect for spin 1 and 3/2 (log ratio Wilson(beta')/blocked)
u=lambda j,b: ive(int(2*j+1),b)/ive(1,b)
for b in (2.,4,8,16,32,64):
    bp=brentq(lambda x:u(.5,x)-u(.5,b)**4,1e-6,b); print("beta",b,"beta'",round(bp,4),"defect j=1:",round(np.log(u(1,bp)/u(1,b)**4),6),"j=3/2:",round(np.log(u(1.5,bp)/u(1.5,b)**4),6))
