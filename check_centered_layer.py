import itertools
import numpy as np
from scipy.special import jn_zeros, ive

# np.trapz was removed in numpy 2; np.trapezoid is missing before numpy 2.
trapezoid = getattr(np, "trapezoid", None) or np.trapz

def p(x, a, b, l):
    def add(k):
        y=list(x); y[k]=(y[k]+1)%l; return tuple(y)
    return {(x,a),(x,b),(add(a),b),(add(b),a)}

for l in (4,8,12):
    e={((x, y, z,0),0) for x in range(l) for y in range(0,l,2) for z in range(0,l,2)}
    b={((x,y,z,1),k) for (x,y,z,t),k in e}
    pairs={u:set() for u in e}
    for x in itertools.product(range(l),repeat=4):
        for a, c in itertools.combinations(range(4),2):
            links=p(x,a,c,l)
            assert len(links&b)<=1
            for u in links&e: pairs[u].update(links&b)
    assert all(ps=={((u[0][0],u[0][1],u[0][2],1),0)} for u,ps in pairs.items())

j=jn_zeros(1,2000)
for beta in (1,4,10,100,1000):
    vals=[4*beta**3*np.sum((j*j+beta**2*(36-2*d))**-2) for d in np.linspace(0,18,31)]
    assert min(vals) > .001
    print(f'beta={beta}: sampled lower bound for -Gpp/beta={min(vals):.6f}')
for lam in (1,6,100,1000):
    y=np.unique(np.r_[np.linspace(-1,1,2001),1-np.geomspace(1e-9,.1,1001),-1+np.geomspace(1e-9,.1,1001)])
    r=np.sqrt(1-y*y)
    for b0 in np.linspace(-1,1,51):
        s=np.sqrt(1-b0*b0)
        u=lam*r*s
        f=np.ones_like(u)
        np.divide(-np.expm1(-2*u),2*u,out=f,where=u>0)
        dens=lam/(np.pi*ive(1,lam))*r*f*np.exp(-lam*((y-b0)**2+(r-s)**2)/2)
        assert abs(trapezoid(dens,y)-1)<.035
        assert max(dens)<=2*(1+lam)
print('geometry, curvature samples, and projected-density checks passed')
