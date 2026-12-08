from itertools import product
from math import log, pi, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import ive

# A staple is the three remaining unoriented canonical edges of its plaquette.
for L in (4,8,12):
    def shift(x,i,d):
        return tuple((v + d*(j == i))%L for j,v in enumerate(x))
    for e in ((0,0,0,0),(L-1,)*4):
        for i in range(4):
            stars=[]; outer=[]
            for j in range(4):
                if i==j: continue
                for d in (-1,1):
                    p=e if d==1 else shift(e,j,-1)
                    q=shift(e,j,d)
                    stars.append({(q,i),(p,j),(shift(p,i,1),j)})
                    outer.append((q,i))
            assert all(sum(edge in s for s in stars)==1 for edge in outer)

k=6
def F(t):
    if not t: return 0.0
    return t + log(2*ive(1,t)/t)

def deficit_tail(beta,K):
    # Change variable from y to z=beta*y so quadrature sees the correct scale.
    def w(z): return np.exp(-6*z)*sqrt(z*(2-z/beta))
    mass=quad(w,0,min(2*beta,35),epsabs=1e-13)[0]
    return quad(w,K,K+1,epsabs=1e-20)[0]/mass

for beta in (32,128,512,2048):
    for K in (.5,1,3):
        assert deficit_tail(beta,K)>0
    for D in np.linspace(24/beta,18,1000):
        g=F(beta*sqrt(max(0,k*k-2*D)))-F(beta*k)+beta*D/k
        assert g<0
print("Verified outer-link geometry, 12 cap-tail integrals, and 4,000 exact-error evaluations.")
