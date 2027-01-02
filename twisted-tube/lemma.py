# rounding-safe replay of the induction (d0 <= .15) and of the free seeds
from mpmath import mp, mpf, exp, log, sqrt
from free import logZ
mp.dps=3000
phi=lambda d:(exp(d)-1)/(1+sqrt(1-(exp(d)-1)**2))
d=mpf('.15'); m=None
for k in range(10):
    assert d<log(2); D=2*d+2*phi(d)**2; assert D<log(2); de=phi(D); g=log(1/de)/2**k; m=g if m is None else min(m,g)
    if k<7: print(k,"d",mp.nstr(d,5),"nu",mp.nstr(de,5),"gap*s >=",mp.nstr(g,6))
    d=2*de**2
print("inf over k<10:",mp.nstr(m,6)," limit log(1/(2 nu))/2^k:",mp.nstr(log(1/(2*de))/2**9,6))
def d_free(s,W): return 2*logZ(s,2*s,W)-logZ(2*s,2*s,W)
for W in(2,3,4,5,6,8,12,16,24,32):
    s=next(s for s in range(2,9*W) if d_free(s,W)<.15); print("W",W,"s",s,"d_free",round(float(d_free(s,W)),4),"s/W",round(s/W,3),"d at s=2W",round(float(d_free(2*W,W)),5))
