"""Verify finite-box triangular coordinates and sample analytic link inequalities.
No Monte Carlo measure estimate is inferred from these tests.
"""
from itertools import product
from math import exp, gamma, log, sqrt
import numpy as np
from scipy.special import ive

def step(x,d,h=1):
    return x[:d]+(x[d]+h,)+x[d+1:]

def tree(e):
    x,i=e
    return not any(x[:i])

def parent(e):
    x,i=e
    j=next(j for j in range(i) if x[j]>0)
    return (step(x,j,-1),i),j

def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]

def inv(q):
    return q*np.array([1,-1,-1,-1])

def check_box(shape):
    xs=list(product(*(range(n) for n in shape)))
    ee=[(x,i) for x in xs for i,n in enumerate(shape) if x[i]+1<n]
    free=sorted((e for e in ee if not tree(e)),key=lambda e:sum(e[0]))
    assert len(ee)-len(free)==len(xs)-1
    rng=np.random.default_rng(0)
    ident=np.array([1.,0,0,0])
    links={e:ident if tree(e) else q/np.linalg.norm(q)
           for e,q in zip(ee,rng.normal(size=(len(ee),4)))}
    repaired={e:ident for e in ee if tree(e)}
    used=set()
    for e in free:
        x,i=e
        prev,j=parent(e)
        y,_=prev
        assert tree((y,j)) and tree((step(y,i),j))
        assert (y,j,i) not in used
        used.add((y,j,i))
        q=mul(links[e],inv(links[prev]))
        repaired[e]=mul(q,repaired[prev])
        assert np.allclose(repaired[e],links[e])
    print(shape,":",len(free),"independent plaquette coordinates, reconstruction passed")

def logz(t):
    return 0 if t==0 else t+log(2*ive(1,t)/t)

def logz_deficit(t):
    return logz(t)-t

C=1.5*exp(1)*sqrt(2)*gamma(2.5)
for shape in [(2,2,2,2),(3,2,3,4),(4,4,4,4)]:
    check_box(shape)
for k in range(3,7):
    for beta in (1,2.3,20,100,1000):
        for D in np.linspace(0,k*k/4,401):
            u=beta*D
            err=abs(logz(beta*sqrt(k*k-2*D))-logz(beta*k)+u/k)
            assert err <= (sqrt(2)*u*u/k**3+2*C*u/k**2)/beta+1e-10
print("Near-alignment log-weight bound passed 8,020 numerical checks.")
for beta in (2.3,20,100):
    K=logz_deficit(beta/2)-logz_deficit(24*beta)
    print(f"beta={beta:g}: K_beta={K:.8f}, E[total deficit]/M <= {2*K/beta:.8f}")
