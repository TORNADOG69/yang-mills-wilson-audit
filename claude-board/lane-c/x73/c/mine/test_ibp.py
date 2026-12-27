# Test PhysicalCells' moment bound E_t r^{2k} <= (2k+7)!/((k+7)! T^k) E_t E^k
# (a) pure densities r^alpha dE (claimed), (b) with an E-dependent profile weight w.
import numpy as np
from math import factorial
from scipy.integrate import quad
b=1.0
U=lambda E:(1-np.exp(-b*E))**2
def ratio(alpha,m,T,k,w):
    r=lambda E: np.sqrt(max(E*E-m*m,0))
    f=lambda E,p,q: np.exp(-T*(E-m))*U(E)*r(E)**(alpha+p)*E**q*w(r(E))
    num=sum(quad(lambda E:f(E,2*k,0),lo,hi,limit=400,epsabs=0,epsrel=1e-11)[0] for lo,hi in [(m,m+5/T),(m+5/T,m+80/T),(m+80/T,m+400)])
    den=sum(quad(lambda E:f(E,0,k),lo,hi,limit=400,epsabs=0,epsrel=1e-11)[0] for lo,hi in [(m,m+5/T),(m+5/T,m+80/T),(m+80/T,m+400)])
    return num/den*T**k*factorial(k+7)/factorial(2*k+7)
one=lambda r:1.0
ball=lambda r: (3*(np.sin(r)-r*np.cos(r))/r**3)**2 if r>1e-6 else 1.0
lap=lambda r: r**4*np.exp(-r*r)   # profile of a mean-zero smear (Laplacian of Gaussian), not compact
for name,w in [("pure",one),("ball profile",ball),("r^4 profile",lap)]:
    worst=max(ratio(a,m,T,k,w) for a in (1,3,5) for m in (0,0.5,2) for T in (1,2,4,8,16,32) for k in (1,2,3,4))
    print(f"{name:14s} max(LHS/RHS) = {worst:.4f}")
print("--- pure detail")
for a in (1,3,5):
  for m in (0,0.5,2):
    for T in (1,2,4,8,16,32):
      for k in (1,2,3,4):
        v=ratio(a,m,T,k,one)
        if v>1: print(a,m,T,k,round(v,4))
