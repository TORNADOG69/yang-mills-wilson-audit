"""Checks for E1. (1) Ward identity int d^3z <phi T00(z) phi> = -S'(t) for a free massive scalar.
(2) strip bound and far bound of F in that model. (3) harmonic-measure constant 0.2310 by direct walk-on-spheres."""
import numpy as np
from scipy.special import kv
from scipy.integrate import quad
M=1.0
def G(r2):  r=np.sqrt(r2+0j); return M*kv(1,M*r)/(4*np.pi**2*r)
def dG(r2): r=np.sqrt(r2+0j); return -M**2*kv(2,M*r)/(4*np.pi**2*r2)   # dG/dx_mu = x_mu * dG
def F(z2,t): # z2=z.z (may be complex); points at -t/2,+t/2, T00 at 0
    r2=z2+t*t/4; g=G(r2); d=dG(r2)
    return (t*t/4)*d*d + z2*d*d + M*M*g*g   # -(t/2)(-t/2)d^2 + z^2 d^2 + M^2 g^2
for t in (2.,4.,8.):
    I=quad(lambda z:4*np.pi*z*z*F(z*z,t).real,0,np.inf)[0]
    S1=t*dG(t*t).real
    print('ward t=%g'%t,I,-S1, 'ratio',I/-S1)
t=20.; m=2*M
v=[abs(F(complex(x,y)**2,t)) for x in np.linspace(0,30,61) for y in np.linspace(0,t/2-1,19)]
print('strip sup',max(v),' real decay F(x)e^{m x} at x=5,10,20:',[abs(F(x*x,t))*np.exp(m*x) for x in (5,10,20)])
rng=np.random.default_rng(1)
def mc(r,h,n=200000):
    # walk on spheres in strip |y|<h minus rays y=0,|x|>=r, from 0
    x=np.zeros(n);y=np.zeros(n);act=np.ones(n,bool);val=np.zeros(n);hit=np.zeros(n,bool)
    for _ in range(400):
        i=np.where(act)[0]
        if len(i)==0:break
        X=x[i];Y=y[i]
        dr=np.where(np.abs(X)>=r,np.abs(Y),np.hypot(np.abs(X)-r,Y)); de=h-np.abs(Y)
        d=np.minimum(dr,de); s=d<1e-5
        j=i[s]; act[j]=False; hit[j]=dr[s]<=de[s]; val[j]=np.abs(X[s])*hit[j]
        k=i[~s];a=rng.uniform(0,2*np.pi,len(k)); x[k]+=d[~s]*np.cos(a);y[k]+=d[~s]*np.sin(a)
    return val.mean(),hit.mean(),val.std()/n**.5,act.sum()
h,r=.345,.33
E,w,e,left=mc(r,h); print('WoS E|x|,w',E,w,'+-',e,left,' c*=',E/(1-2*np.sqrt(.25-h*h)*(1-w)))
E,w,e,left=mc(.28,.5); print('WoS h=1/2 r=.28:',E,'+-',e)
