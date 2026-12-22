"""Exact arithmetic: Q8 quaternion second moments, Z2 toy, cubic incidence."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

# Q8 is a 2-design on S^3 (first moments and covariance). After averaging a
# unique Haar link in each face, the joint first and second moments of two
# adjacent face traces can therefore be evaluated this way exactly.
Q=[tuple(s if i==j else 0 for i in range(4)) for j in range(4) for s in (-1,1)]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
for i in range(4):
    assert sum(q[i] for q in Q)==0
    for j in range(4):
        assert F(sum(q[i]*q[j] for q in Q),8)==F(i==j,4)
p2=q2=pq=0
for u,v,s in product(Q,repeat=3):
    p,z=dot(u,s),dot(v,s)
    p2+=p*p
    q2+=z*z
    pq+=p*z
assert (F(p2,512),F(q2,512),pq)==(F(1,4),F(1,4),0)

# Two square faces sharing link 3, 7 independent Z2 links. Compute K and its
# shared-link derivative directly from the transition law, not its modes.
faces=((0,1,2,3),(3,4,5,6))
xs=list(product((-1,1),repeat=7))
v=[x[0]*x[1]*x[2]*x[3]+x[3]*x[4]*x[5]*x[6] for x in xs]
q=F(1,2)
def apply(f, derivative=False):
    out=[]
    for x in xs:
        val=F(0)
        for y,fy in zip(xs,f):
            a=fy
            for i,(u,s) in enumerate(zip(x,y)):
                a*=F(u*s,2) if derivative and i==3 else (1+q*u*s)/2
            val+=a
        out.append(val)
    return out
one=[F(1)]*128
assert apply(one)==one and apply(one,True)==[0]*128
rhs=[(a+b)/2 for a,b in zip(v,apply(v))] # A_gamma derivative on 1
# Independently solve the vacuum tangent using Neumann iteration; use an
# exact residual check for the rational candidate once recovered.
tangent=rhs[:]
for _ in range(8):
    tangent=[a+b for a,b in zip(rhs,apply(tangent))]
w=[a.limit_denominator(40) for a in tangent]
assert sum(w)==0 and [a-b for a,b in zip(w,apply(w))]==rhs
got=apply([a+F(b,2) for a,b in zip(w,v)], True)
assert got==[q**3/(1-q**4)*b for b in v]

for L in (3,4,7):
    def step(v,i):
        return tuple((x+(j==i))%L for j,x in enumerate(v))
    incidence={}
    for v0 in product(range(L),repeat=3):
        for i,j in ((0,1),(0,2),(1,2)):
            p=(v0,i,j)
            for e in ((v0,i),(v0,j),(step(v0,i),j),(step(v0,j),i)):
                incidence.setdefault(e,[]).append(p)
    ee=list(incidence)
    assert all(len(ps)==4 for ps in incidence.values())
    for selected in (ee[:1],ee[:5],ee[::2],ee):
        m=len(selected)
        bp=Counter(p for e in selected for p in incidence[e])
        assert sum(bp.values())==4*m
        assert 4*m<=sum(c*c for c in bp.values())<=16*m
print("Passed exact overlap moments, shared-link mixed derivative, and 12 cubic incidence cases.")
