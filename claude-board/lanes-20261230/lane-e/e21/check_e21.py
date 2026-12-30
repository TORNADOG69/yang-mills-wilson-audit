"""E21: shear kernel of one invariant-mass shell. g(x)=x-dependent factor: S_m(t)=const*m^-4 t^-6 g(mt)."""
import numpy as np
from math import *
from scipy.integrate import quad
def g(x,spin):
    def f(q):
        e=sqrt(q*q+x*x)
        P=(q**4*2/45+x*x*q*q/3+x**4/2) if spin==2 else q**4/15
        return 4*pi*q*q/(2*e)*exp(-(e))*P if e>0 else 0
    return quad(f,0,80,limit=400)[0]
rng=np.random.default_rng(0)   # Monte Carlo check of the angular averages of the spin-2 projector
n=rng.normal(size=(10**6,3)); n/=np.linalg.norm(n,axis=1)[:,None]; q,x=1.3,.7
pi_=lambda i,j:(i==j)+q*q*n[:,i]*n[:,j]/x**2
v=(.5*(pi_(0,0)*pi_(1,1)+pi_(0,1)**2)-pi_(0,1)**2/3).mean()*x**4
print("projector average %.4f vs %.4f"%(v,q**4*2/45+x*x*q*q/3+x**4/2))
for s in (2,0):
    X=np.concatenate([[1e-6],np.geomspace(.01,40,300)]); G=np.array([g(x,s) for x in X])
    C=max(np.max(G[i:])/G[i] for i in range(len(X)) if G[i]>0)
    print("spin",s,"g(0)=%.4f max %.4f at x=%.2f  C=sup_{y>=x} g(y)/g(x)=%.3f  min on [0,1]=%.3f"%(G[0],G.max(),X[G.argmax()],C,min(G[X<=1])))
# two-constant exponents: w(A)->1 with rays starting at a/A, strip a/2
for A in (8,32,128,512):
    w=1-2/pi*asin(tanh(2*pi/A)); print("A=%d w=%.4f  smallest delta with kappa~a^4 allowed: %.3f"%(A,w,8*(1-w)/w))
# separation of the four clusters in the tilted direction (units of a)
ph=radians(60); c,s=cos(ph),sin(ph); iv=[]
for t0,t1 in ((1,1.125),(-1.125,-1)):
    for z in (0,.375): iv.append((t0*c+(z-.125)*s,t1*c+(z+.125)*s))
iv.sort(); print("gaps",[round(iv[i+1][0]-iv[i][1],4) for i in range(3)])

print("doubling sup G(2x)/G(x) = %.3f"%max(g(2*x,2)/g(x,2) for x in np.linspace(.01,8,400)))
print("min of 6-xG'/G = %.3f"%min(6-x*(g(x*1.001,2)-g(x*.999,2))/(.002*x)/g(x,2) for x in np.linspace(.05,10,300)))
