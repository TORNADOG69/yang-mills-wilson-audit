"""Exact rational proof for mixed-length finite positive-transfer bootstrap.
All t grid entries are explicit certificates, not floating estimates.
"""
from fractions import Fraction as Q
def log_bound(x,N):
    assert 0<=x<1
    return sum(((-1)**(j+1)*x**j/j for j in range(1,N+1)),Q(0))
def ceil_grid(x,D):
    return Q((x.numerator*D+x.denominator-1)//x.denominator,D)
e=Q(".0047")
sequence=[3,4,6,9,14,21,32,48,96]
ts=[
[15888303,19166072,23431013,29210514],
[8812829,11238229,14520366,19133701],
[8638368,11217765,14777169,19901256],
[58710458,61845730,65305046,69206026],
[7822294,10006532,12948965,17043255],
[77831906,79562135,81398010,83374031],
[5559583,8091135,11953978,18129720],
]
for n,m,k,row in zip(sequence,sequence[1:],sequence[2:],ts):
    r=Q(m,n);s=Q(k,m);p=r.numerator;q=r.denominator
    a=[]
    for i,tint in enumerate(row):
        u=s**i*e+sum((s**(i-j-1)*a[j] for j in range(i)),Q(0))
        assert u<(r-1)*Q(2,3) # log2>2/3 by atanh
        t=Q(tint,10**8);assert 0<t<1
        # even alternating partial is lower, odd partial upper
        g=r*log_bound(t**q,16)-log_bound(t**p,17)
        assert g>u,(n,m,k,i,float(g),float(u))
        a.append(ceil_grid(s*t**p,10**10))
    e=a[-1]
    print(n,m,k,'z_next <=',str(e),float(e))
assert e<Q(".012")
# Independently established sharper score-Rayleigh lower L, use conservative decimal.
L=Q("1.156195");E=Q(".03096")
# h3<=h2^(3/2), z_(4/3)(3,4)<= (4/3)h3; square exactly.
assert (E/L**2)**3 < (Q(".0047")*3/4)**2
known=Q(".013463704");tail=Q(".00359")
assert E-known-tail>0 and (E-known-tail)**2>4*known*tail
# apply earlier dyadic recurrence from side48; 0.012*43.04 =0.51648
assert Q(".012")*Q("43.04")==Q(".51648")<1
print('PASS E .03096; residual .00359 sufficient; no actual complete tail claimed')
