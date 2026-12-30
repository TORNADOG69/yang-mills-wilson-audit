"""E24 checks: averaged versus uniform decay in the line model; the split of supports in Theorem 1."""
import numpy as np
from math import *
rng=np.random.default_rng(5)
p,ts,tw=.3,tanh(6.),tanh(.4)
for d in (5,10,20):
    s=rng.random((400000,d))<p; c=np.where(s,ts,tw).prod(1); print("iid: d=%d mean %.3e exact %.3e; uniform bound %.4f"%(d,c.mean(),(p*ts+(1-p)*tw)**d,ts**d))
# Theorem 1 bookkeeping
for J in (3,10,40):
    u=1.; th=.02; g=sum(2.**(j+1)*th*2**((J-j)/2)*u for j in range(J))/(2.**J*u); e=sum((2.**(J-j)*u*8000)**8*exp(-th*2**((J-j)/2)*u*8000) for j in range(J))
    print("J=%d support growth/d=%.3f, error sum at u=8000: %.2e"%(J,g,e))
# decimated massless scalar in d=4, spacing M: decay rate of the conditional covariance along an axis from the pole of the constrained symbol is the referee's; here only the product rate*M
print("rate*M:",[round(a*b,2) for a,b in zip((1.32,.65,.32,.159,.079),(2,4,8,16,32))])
