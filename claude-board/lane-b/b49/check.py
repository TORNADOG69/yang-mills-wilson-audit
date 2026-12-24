import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
from scipy.integrate import quad
r1=lambda b: iv(2,b)/iv(1,b)
print("r1(1)",r1(1),"rho=r1(4)",r1(4))
f=lambda b,mu: mu*r1(b)*np.sqrt(r1(4*b))
print("factor at 1",f(1,4.684))
print("b*(4.684)",brentq(lambda b:f(b,4.684)-1,0.5,3),"b*(3.6)",brentq(lambda b:f(b,3.6)-1,0.5,4))
g=lambda b,mu: mu*r1(b)**2
print("diag b*(4.684)",brentq(lambda b:g(b,4.684)-1,0.5,5),"b*(3.6)",brentq(lambda b:g(b,3.6)-1,0.5,6), "r1(2.18)",r1(2.18))
# Haar on S^3: density of a0=cos t is (2/pi) sin^2 t dt
def dens(k,beta):
    Z=quad(lambda t:(2/np.pi)*np.sin(t)**2*np.exp(beta*k*np.cos(t)),0,np.pi)[0]
    return lambda t:(2/np.pi)*np.sin(t)**2*np.exp(beta*k*np.cos(t))/Z
def tvk(k1,k2,beta):
    p=dens(k1,beta);q=dens(k2,beta)
    return 0.5*quad(lambda t:abs(p(t)-q(t)),0,np.pi,limit=200)[0]
for beta in [1,0.25]:
    print(beta,[(k,round(tvk(k,k+2,beta),4)) for k in [0,1,2]])
# general sup TV over staple configs: w=r+s, w'=r-s ; |r|<=3 ; TV between vMF-like on S3 with params beta*w, beta*w'
rng=np.random.default_rng(1)
X=rng.normal(size=(600000,4));X/=np.linalg.norm(X,axis=1)[:,None]
def tv(v1,v2):
    a=X@v1;b=X@v2;m=max(a.max(),b.max());p=np.exp(a-m);q=np.exp(b-m);p/=p.mean();q/=q.mean();return 0.5*np.abs(p-q).mean()
best=0;arg=None
e=np.array([1,0,0,0.])
for rr in np.linspace(0,3,13):
  for ang in np.linspace(0,np.pi,13):
    s=np.array([np.cos(ang),np.sin(ang),0,0])
    for s2ang in np.linspace(0,np.pi,13):
      s2=np.array([np.cos(s2ang),0,np.sin(s2ang),0]) if True else None
      for s2b in [s2, -s, np.array([np.cos(s2ang),-np.sin(s2ang),0,0])]:
        v=tv(1.0*(rr*e+s),1.0*(rr*e+s2b))
        if v>best: best=v;arg=(rr,ang,s2ang)
print("sup TV beta=1 approx",best,arg)
