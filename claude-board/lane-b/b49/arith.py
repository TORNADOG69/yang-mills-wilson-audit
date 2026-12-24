import numpy as np
from scipy.special import iv
from scipy.integrate import quad
from scipy.optimize import brentq
def dens(a,b,k): return np.sqrt(1-a*a)*np.exp(b*k*a)
def Z(b,k): return quad(lambda a:dens(a,b,k),-1,1)[0]
def tv(b,k1,k2):
    z1,z2=Z(b,k1),Z(b,k2)
    return 0.5*quad(lambda a:abs(dens(a,b,k1)/z1-dens(a,b,k2)/z2),-1,1,limit=200)[0]
for b in [1.0,0.25]:
    ks=np.linspace(0,2,201); t=[tv(b,k,k+2) for k in ks]
    i=int(np.argmax(t)); print("beta",b,"max TV",t[i],"at k",ks[i],"row sum 12x",12*t[i], "TV(0,2)",tv(b,0,2))
r1=lambda b: iv(2,b)/iv(1,b)
print("r1(1)",r1(1),"rho",r1(4))
for mu in [4.684,3.6]:
    f=lambda b: mu*r1(b)*np.sqrt(r1(4*b))
    print(mu,"env factor at 1",f(1.0),"=1 at",brentq(lambda b:f(b)-1,0.5,5))
    g=lambda b: mu*r1(b)**2
    print(mu,"diag factor =1 at",brentq(lambda b:g(b)-1,0.5,8), "r1 there", 1/np.sqrt(mu))
