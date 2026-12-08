from itertools import product
from fractions import Fraction as F

# Divide all coordinates by 2: 8 axis points + 16 sign vertices.
q = ([tuple(2*s*(i==j) for i in range(4))
      for j in range(4) for s in (-1,1)] + list(product((-1,1),repeat=4)))
def dot(a,b):
    return sum(i*j for i,j in zip(a,b))
N=len(q)
assert N==24
# Exact coordinate moments of uniform S^3 through degree four.
for exponents in product(range(5),repeat=4):
    n=sum(exponents)
    if n>4: continue
    def moment(x):
        v=1
        for w,e in zip(x,exponents): v*=w**e
        return v
    expected=0 if any(e%2 for e in exponents) else (
        1 if n==0 else F(1,4) if n==2 else F(1,8) if 4 in exponents else F(1,24))
    assert F(sum(map(moment,q)),N*2**n)==expected
# Shared-link X and independent outer paths A,B; inversion is absorbed
# into the choice of Haar paths. Product trace == dot(a,x)*dot(b,x)/4.
p0_sq=p1_sq=mixed=total_sq=0
for a,b in product(q,repeat=2):
    p0=dot(a,b)
    p=[dot(a,x)*dot(b,x) for x in q]
    assert sum(p)==N*p0
    for v in p:
        d=v-p0
        p0_sq+=p0*p0
        p1_sq+=d*d
        mixed+=p0*d
        total_sq+=v*v
denom=16*N**3
assert tuple(F(x,denom) for x in (p0_sq,p1_sq,mixed,total_sq))==(F(1,4),F(3,4),0,1)
assert 4*F(p1_sq,denom)*F(2,3)==2
matrix=[[F(p1_sq,denom)]*2 for _ in range(2)]
def form(w): return sum(w[i]*matrix[i][j]*w[j] for i,j in product(range(2),repeat=2))
assert form((1,-1))==0 and form((1,1))==3
print("Exact Haar checks pass: rim norm² 1/4, chord norm² 3/4, leading selected coefficient +2 for two full traces.")
