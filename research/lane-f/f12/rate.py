# F12: rate mu = max_x (x - T(x)) in F11's scheme at beta = 1; T(x) = smallest solution of T = e^f - 1, f = 48u^6 e^{12x}(1+T)^11 + 12 rem r^10.
from math import *
u=.24019
def T(x,up,q):
    t=0
    for _ in range(4000):
        r=u*exp(2*x)*(1+t)**2/(up*(1-3*q)**2)
        if r>=1: return None
        n=exp(48*u**6*exp(12*x)*(1+t)**11+12*(q-4*up**6*(1-3*q)**12)*r**10)-1
        if n>.5: return None
        if abs(n-t)<1e-12: return n
        t=n
def mu(up,q): return max((x-t,x,t) for x in [i/5000 for i in range(1,500)] for t in [T(x,up,q)] if t is not None)
for up,q in((.28,.00285),(.28,.0025),(.28,.00213),(.30,.0045),(.30,.0040),(.30,.00333),(.32,.00517),(.33,.00635),(.34,.00787)):
    m=mu(up,q) if any(T(i/5000,up,q) is not None for i in range(1,500)) else None
    print("u'=%.2f q=%.5f -> mu=%.4f at x=%.4f, S<=T=%.4f"%(up,q,*m))
