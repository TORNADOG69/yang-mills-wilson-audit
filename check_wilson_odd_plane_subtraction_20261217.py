"""Exact polynomial checks, not a Wilson loop integral."""
import itertools as it
import sympy as s
q=s.symbols('q0:4')
v=s.Matrix(q)
P=list(it.combinations(range(4),2))
B=s.zeros(6,4)
for p,(a,b) in enumerate(P): B[p,b],B[p,a]=q[a],-q[b]
def curl(H):
    def entry(i,j):
        a,b=P[i]; c,d=P[j]
        return s.diff(H[b,d],q[a],q[c])-s.diff(H[a,d],q[b],q[c])-s.diff(H[b,c],q[a],q[d])+s.diff(H[a,c],q[b],q[d])
    return s.Matrix(6,6,entry)
def zero(H): return all(s.expand(x)==0 for x in H)
for i,j in it.combinations(range(6),2):
    for x in q:
        C=s.zeros(6); C[i,j]=x; C[j,i]=-x
        J=B.T*C*B
        assert zero(J*v) and zero(v.T*J)
        assert zero(B.T*curl(J)*B-10*J)
for i,j in it.combinations_with_replacement(range(6),2):
    C=s.zeros(6); C[i,j]=C[j,i]=1
    H=B.T*C*B
    assert zero(B.T*curl(H)*B-6*H)
a,b=s.symbols('a b')
C=s.zeros(6)
C[0,1]=C[1,0]=a
C[3,1]=C[1,3]=b
cent=[s.Matrix([s.Rational(i in p,2) for i in range(4)]) for p in P]
J=B.T*s.Matrix(6,6,lambda i,j:C[i,j]*(cent[j]-cent[i]).dot(v))*B
assert s.expand(J[1,2].subs(dict(zip(q,[1,0,1,0])))-(a-b)/2)==0
print('PASS: 60 cubic and 21 quadratic basis identities, and common-base phase')
