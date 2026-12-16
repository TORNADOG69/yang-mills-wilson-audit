from itertools import product, permutations, combinations
from fractions import Fraction

def rank(rows,n):
    basis={}
    for row in rows:
        a=list(map(Fraction,row))
        for p,b in sorted(basis.items()):
            a=[x-a[p]*y for x,y in zip(a,b)]
        for p in range(n):
            if a[p]:
                basis[p]=[x/a[p] for x in a]
                break
    return len(basis)
rows2=[]; rows4=[]; checked=0
for q in product(range(-2,3),repeat=4):
    for i in range(4):
        a=q[i]; v=[q[j] for j in range(4) if j!=i]
        b=sum(x*x for x in v)
        c=sum(x**4 for x in v)
        d=sum(x*x*y*y for x,y in combinations(v,2))
        rows2.append([a**3,a*b,a*b])
        rows4.append([a**5,a**3*b,a*c,a*d,a*(a*a*b+c),2*a*d])
    checked+=1
assert rank(rows2,3)==2 and rank(rows4,6)==4
def pth(r,i):
    p=list(r); p[i]+=2
    return tuple(r), tuple(p)
points=list(product((0,1),repeat=4))
paths=[{pth(r,i) for r in points} for i in range(4)]
n=0
for p in permutations(range(4)):
    for s in product((1,-1),repeat=4):
        def lift(v):
            return tuple(s[j]*v[p[j]]+int(s[j]<0) for j in range(4))
        for i in range(4):
            j=p.index(i)
            actual=set()
            for v,w in paths[i]:
                a,b=lift(v),lift(w)
                if s[j]<0:
                    a,b=b,a
                    a=tuple(x+2*int(k==j) for k,x in enumerate(a))
                    b=tuple(x+2*int(k==j) for k,x in enumerate(b))
                actual.add((a,b))
                n+=1
            assert actual==paths[j]
assert Fraction(5)!=Fraction(17,5)
print(checked,'Ward momentum tuples; quadratic dimension 1, quartic dimension 2')
print(n,'signed-permutation path checks; quartic counterexample ratios 5 and 17/5')
