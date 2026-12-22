"""Exact arithmetic checks; the analytic estimates are proved in the note."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

def cas(n):
    return F(n*(n+2),2)

for n,m in product(range(17),repeat=2):
    assert n<=cas(n) and n*n<=2*cas(n) and n*m<=cas(n)+cas(m)

bits=list(product((0,1),repeat=4))
for flips in bits:
    entries=defaultdict(int)
    for x in bits:
        y=x[1:]+x[:1]
        I=tuple(y[k] if flips[k] else x[k] for k in range(4))
        J=tuple(x[k] if flips[k] else y[k] for k in range(4))
        entries[I,J]+=1
    assert sum(v*v for v in entries.values())==16

faces=tuple(frozenset(range(3*k,3*k+4)) for k in range(5))
tags={}
for i in range(5):
    for j in range(i+1,6):
        C=frozenset(range(i,j))
        tags[C]=frozenset.union(*(faces[k] for k in C))
roots=frozenset.union(*faces)
rng=Random(1211)

def weights():
    out=[]
    for C,U in tags.items():
        lam={e:cas(rng.randrange(5)) for e in sorted(U)}
        if any(lam.values()):
            out.append((C,U,lam,F(rng.randrange(1,6),rng.randrange(1,8))))
    return out

def rooted_norm(A,s):
    return max(sum(s**len(C)*sum(lam.values())*a
                   for C,U,lam,a in A if g in U) for g in roots)

def quadratic_majorant(A,B,s):
    rows=defaultdict(F)
    for C,U,lam,a in A:
        for P,V,mu,b in B:
            dot=sum(lam[e]*mu[e] for e in U&V)
            if dot:
                for g in U|V:
                    rows[g]+=F(3,2)*s**len(C|P)*a*b*dot
    return max(rows.values(),default=F(0))

for s in (1,2,3):
    for _ in range(20):
        A,B=weights(),weights()
        assert quadratic_majorant(A,B,s)<=3*rooted_norm(A,s)*rooted_norm(B,s)

for s in (1,2,3,8):
    R=64*s*F(1,768*s)
    assert R==F(1,12) and R/2+3*R*R<=R and 6*R==F(1,2)
    assert R+F(3,2)*R*R==F(3,32)
for m in range(1,65):
    assert 3*F(4*m+1,2**m)<=F(15,2)
assert 1-F(15,2)*R==F(3,8)
print("PASS: orientations, generator normalization, 60 rooted majorants, threshold and gap constants")
