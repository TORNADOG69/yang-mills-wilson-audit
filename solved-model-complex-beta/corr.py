# sup of |G_t(x=0;w)| in the closed region Re w>=0 (both sides of the cut are limits; here arg m up to +-89.9 deg), |t m|>1, |Im beta|<1/4 or beyond
import numpy as np
n=400000; 
# k = pi*s^3 style grid resolves small k
s=(np.arange(n)+.5)/n; k=np.pi*s**3; dk=np.pi*3*s**2/n
def G(t,m2):
    c=1+m2/2+2*np.sin(k/2)**2; r=np.sqrt(c-1)*np.sqrt(c+1); lam=c-r; lam=np.where(abs(lam)>1,1/lam,lam)
    L=np.log(lam); return (dk*np.exp(t*L)/(2*np.where(True,r,r))).sum()/np.pi
# check: G_0=beta=I, real point against K
from scipy.special import ellipk
m2=.3; w=4+m2; print('check G_0',G(0,m2+0j).real, 2/(np.pi*w)*ellipk((4/w)**2))
best={}
for X0 in (1.,2.,5.):
    b=0;arg=None
    for am in np.logspace(-3.5,np.log10(1.9),14):
        for ph in (0,45,75,85,89,89.9):
            m=am*np.exp(1j*np.pi*ph/180); m2=m*m
            for f in (1,1.5,3,10,40):
                t=int(np.ceil(X0*f/am)); g=abs(G(t,m2)); v=g
                if v>b: b=v;arg=(am,ph,t)
    print('X0',X0,'sup|G_t|=%.4f'%b,arg)
