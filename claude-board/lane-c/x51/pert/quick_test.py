import numpy as np, time, sys
sys.path.insert(0,'.')
from x51_pendulum_toy import Chain, gaussian_ref
for N,g2 in [(16,0.5),(32,0.4)]:
    for Ng in [None, 2*int(2**np.ceil(np.log2(max(2048,8*2.5/(g2/N)))))]:
        t=time.time(); c=Chain(N,g2,Ng=Ng); rr=1/(2*c.h.max())
        z=[c.zeta(rr*r*np.exp(1j*p)) for r,p in [(0.5,1.0),(0.95,0.3),(1.1,2.0)]]
        print(N,g2,c.Ng,[ (abs(zz[0])*np.exp(zz[1]), np.angle(zz[0])) for zz in z], time.time()-t)
