import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
n=4
ks=np.arange(n); c=2*np.cos(2*np.pi*ks/n)
a=(c[:,None,None]+c[None,:,None]+c[None,None,:]).ravel()   # adjacency eigenvalues of 4^3 torus
V=n**3; E=3*V
def r(m,b): return iv(m+1,b)/iv(1,b)
def logdet(x): return (E-V)*np.log(1-x*x)+np.sum(np.log(1+5*x*x-x*a))
def TrC_bound(b):
    x=2*r(1,b)
    if 1+5*x*x-6*x<=0: return np.inf
    return np.exp(-logdet(x))-1
# sanity: Tr B^4 via series of -logdet: coefficient of x^4 times 4
xs=1e-3; 
# numeric coefficient check by finite differences is messy; check directly with NB matrix
import itertools
def nb_trace(L):
    # build NB matrix on directed edges
    sites=[(i,j,k) for i in range(n) for j in range(n) for k in range(n)]
    idx={s:t for t,s in enumerate(sites)}
    dirs=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    de=[(s,d) for s in sites for d in range(6)]; di={e:t for t,e in enumerate(de)}
    B=np.zeros((len(de),len(de)))
    for (s,d),t in di.items():
        e=tuple((s[q]+dirs[d][q])%n for q in range(3))
        for d2 in range(6):
            if d2==(d^1): continue
            B[t,di[(e,d2)]]=1
    return np.trace(np.linalg.matrix_power(B,L))
print("Tr B^4 =",nb_trace(4)," (240 unoriented 4-cycles x 8 = 1920 expected)")
for b in (0.1,0.15,0.2,0.22,0.24,0.25,0.26,0.28,0.3):
    t=TrC_bound(b); print("beta %.2f x=2r1=%.4f  TrC<= %.4g  X2<=(TrC)^2 = %.4g  need <= 0.01106"%(b,2*r(1,b),t,t*t))
bstar=brentq(lambda b: TrC_bound(b)-np.sqrt(np.exp(0.011)-1),0.05,0.35)
print("beta* (oriented-walk bound) =",bstar)
