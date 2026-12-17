"""Exact checks of the series identities used by the Taylor checker."""
from fractions import Fraction as F
from random import Random
r=Random(191)
def mul(x,y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(4)]
def vec():
    return [F(r.randint(-9,9),r.randint(1,7)) for _ in range(4)]
for _ in range(256):
    h=vec()
    if not h[0]: h[0]=F(1)
    g=[1/h[0]]
    for j in range(1,4):
        g.append(-sum(h[k]*g[j-k] for k in range(1,j+1))/h[0])
    assert mul(h,g)==[1,0,0,0]
    a,b,c=vec(),vec(),vec()
    for k in (1,3):
        w=[(a[i],b[i]) for i in range(4)]
        Q=lambda v:v[0]**2+c[0]*v[0]*v[1]+c[1]*v[1]**2
        pol=sum((Q(tuple(x+y for x,y in zip(w[i],w[k-i])))-
                 Q(tuple(x-y for x,y in zip(w[i],w[k-i]))))/2
                for i in range((k+1)//2))
        assert pol==mul(a,a)[k]+c[0]*mul(a,b)[k]+c[1]*mul(b,b)[k]
print('PASS: 256 exact inverse and 512 exact odd polarization identities')
