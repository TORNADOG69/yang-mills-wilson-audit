from fractions import Fraction as F
from itertools import product
import math
ch={'A1':(1,1),'A2':(1,1),'E':(2,2),'T1':(3,-1),'T2':(3,-1)}
for name,(d,c) in ch.items():
    assert F(d+3*c,4)==(d if name in ('A1','A2','E') else 0)
for M in (2,4,6,8):
    pts=list(product(range(M),repeat=3))
    fixed=sum((x,y,z)==(x,(-y)%M,(-z)%M) for x,y,z in pts)
    assert fixed==4*M and (len(pts)-fixed)%2==0
    for q in [F(1,11),F(1,7),F(3,4)]:
        W=M**3
        zp=(1+3*q)**W
        zr=(1-q)**fixed*(1+3*q*q)**((W-fixed)//2)
        assert 0<=zr<=zp
        zV=F(3,4)*(zp-zr)
        assert zV>0
        for r in [F(1,2),F(1,7)]:
            zm=(1+3*r)**W
            znm=(1+3*r*q)**W
            assert zV*zm/(3*znm)>=zV/3
for x,z,y,w in product(range(4),repeat=4):
    K=((x,z),(y,w))
    Z=sum(u*u for r in K for u in r)
    Zr=2*(x*y+z*w)
    assert 2*(Z-Zr)==sum((K[i][j]-K[1-i][j])**2 for i,j in product(range(2),repeat=2))
for c0 in (1.2,1.5,2,3):
    W=10**18; q=W**(-c0)
    logbc=4000000*(math.log1p(-q)-math.log1p(3*q))+(W-4000000)/2*(math.log1p(3*q*q)-2*math.log1p(3*q))
    lQ=math.log(-math.expm1(logbc))-math.log(4)+W*(2*math.log1p(3*q)-math.log1p(3*q*q))
    assert abs(-lQ/(c0*math.log(W))-(1-1/c0))<0.01
print('PASS: five characters, twelve exact finite product traces, 256 squared-kernel identities, and four large-volume asymptotic controls')
