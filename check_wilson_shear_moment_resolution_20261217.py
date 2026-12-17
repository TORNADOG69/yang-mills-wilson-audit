from fractions import Fraction as F
from itertools import product
from math import prod
def T(n,z):
    a,b=F(1),z
    for _ in range(1,n): a,b=b,2*z*b-a
    return b
cases=0
nodes={1:[-1,1],2:[-1,0,1],3:[-1,F(-1,2),F(1,2),1]}
for n,r in product(nodes,[F(1,8),F(1,3),F(1,2),F(3,4),F(4,5)]):
  for s in [(1+r)/2,(3+r)/4,F(1)]:
    u=[(1+z)*r/2 for z in nodes[n]]
    lam=[prod((s-y)/(x-y) for j,y in enumerate(u) if i!=j) for i,x in enumerate(u)]
    assert all(l*T(n,2*x/r-1)>0 for l,x in zip(lam,u))
    assert sum(abs(l) for l in lam)==T(n,2*s/r-1)
    M=sum(l for l in lam if l>0)
    assert 1/M==2/(1+T(n,2*s/r-1))
    for k in range(n+1):
        assert sum(l*x**k for l,x in zip(lam,u))==s**k
    cases+=1
images=0
for D,t in product(range(2,19),[F(1,7),F(1,2),F(2,3),F(9,10),F(99,100),F(1)]):
  for j in range(D//2+1):
    image=(t**(D-j)-t**(D+j))/(1+t**D)
    # Exact, slightly weaker consequence of the analytic e bound (e>8/3).
    assert 0<=image<=F(3*j,4*(D-j))
    images+=1
print(f'PASS: {cases} sharp extremizers and {images} exact finite-period image bounds')
