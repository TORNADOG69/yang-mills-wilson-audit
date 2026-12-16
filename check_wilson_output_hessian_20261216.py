"""Diagnostic for the private pivot and the exact scalar Hessian formula."""
import itertools
import numpy as np
from numpy.polynomial.legendre import leggauss
for M in (2,3,5):
    all_x=list(itertools.product(range(M), repeat=4))
    owner={}
    for x in all_x:
        for mu in range(4):
            v=list(2*np.array(x)); v[mu]+=1
            owner[(tuple(v),mu)]=(x,mu)
    for x in all_x:
        for mu in range(4):
            cnt=0
            for r in itertools.product(range(2),repeat=4):
                for i in range(2):
                    v=list(2*np.array(x)+r); v[mu]+=i
                    key=(tuple(a%(2*M) for a in v),mu)
                    if key in owner:
                        assert owner[key]==(x,mu)
                        cnt+=1
            assert cnt==2
z,w=leggauss(180); z=10*z; w=10*w*np.exp(-.5*z*z); w=w/w.sum()
phi=lambda x:x*x-np.log1p(x*x)
dp=lambda x:2*x*x*x/(1+x*x)
ddp=lambda x:2*x*x/(1+x*x)+4*x*x/(1+x*x)**2
slope=w@ddp(z)
err=0
for eps,y in itertools.product((1e-4,.005,.03,.07), (0.,.15,.44,.91)):
    u=y+z
    W=w*np.exp(-eps*phi(u)); W=W/W.sum()
    a=eps*(W@ddp(u))-eps**2*((W@(dp(u)**2))-(W@dp(u))**2)
    ff=lambda y:-np.log(w@np.exp(-eps*phi(y+z)))
    h=0.001
    fd=(ff(y+h)+ff(y-h)-2*ff(y))/h**2
    err=max(err,abs(a-fd))
r=1e-7
P=w*np.exp(-r*phi(z)); P=P/P.sum()
slope_at_r=P@ddp(z)-r*(P@(dp(z)**2)-(P@dp(z))**2)
print('2888 private-pivot checks; 16 scalar identities; max error',err)
print('positive regenerated quadratic slope at zero',slope,'small-eps check',slope_at_r)
assert err<1e-7 and slope>0.5 and abs(slope_at_r-slope)<1e-6
