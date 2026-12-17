"""Exact sign / invertibility checks in rational physical frames; not a simulation."""
from fractions import Fraction as F
from itertools import product

def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def transpose(a): return [list(c) for c in zip(*a)]
def det(m): return m[0][0]*m[1][1]-m[0][1]*m[1][0]
J=[[0,1],[1,0]]
n=0
for a,b,c,d,u,v,a0,a1 in product(range(-1,2),range(-1,2),range(-1,2),range(-1,2),
                                     (F(-1,2),F(2,3)),(F(1,4),F(-2,5)),
                                     (F(1,2),F(3,2)),(F(2,3),F(5,2))):
    U=[[a,b],[c,d]]
    if not det(U): continue
    V=[[a,c,-u*a-v*c],[b,d,-u*b-v*d]]
    S=mul(transpose(U),mul(J,U))
    assert det(S)==-det(U)**2
    freqs=(a0,a1)
    for i,j in product(range(2),repeat=2):
        L,R=V[i],V[j]
        electric=freqs[i]*freqs[j]*(L[0]*R[1]+L[1]*R[0])
        # Derivatives at opposite unit momenta: (-i)*(+i)=1.
        magnetic=-(-1)*(+1)*(L[0]*R[1]+L[1]*R[0])
        assert electric+magnetic==(freqs[i]*freqs[j]+1)*S[i][j]
    assert any((freqs[i]*freqs[j]+1)*S[i][j] for i,j in product(range(2),repeat=2))
    n+=1
print(f'PASS: {n} exact opposite-momentum sign and nonvanishing checks')
