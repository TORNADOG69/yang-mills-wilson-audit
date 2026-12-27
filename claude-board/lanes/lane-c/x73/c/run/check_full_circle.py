"""Exact checks of unpadded compressed readings for noncommuting transfer pairs."""
from fractions import Fraction as F
from itertools import product

def mm(*args):
    a=args[0]
    for b in args[1:]:
        a=[[sum(i*j for i,j in zip(r,c)) for c in zip(*b)] for r in a]
    return a

def tr(a):
    return sum(a[i][i] for i in range(len(a)))

def diag(d):
    return [[v if i==j else F(0) for j in range(len(d))] for i,v in enumerate(d)]

def transpose(a):
    return list(zip(*a))

def power(a,n):
    q=diag([F(1)]*len(a))
    for _ in range(n):
        q=mm(q,a)
    return q

def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]

count=0
for P in range(12,101,4):
    times=list(range(1-P//2,P//2,2))
    assert len(times)==P//2 and len(times)%2==0
    assert times[0]+P-times[-1]==2
    for v in range(P-6):
        slots=[]
        for t in [v+2,P-v-6]:
            slots+=([t] if 2*t<=P else [P//2,t-P//2])
        assert all(0<t<=P//2 for t in slots)
        assert 4+sum(slots)==P and len(slots)<=3
        count+=1
print(count,"arm and high-arity checks passed")

K=diag([F(1),F(3,5),F(1,4)])
X=[[F(1),F(3),F(2)],[F(3),F(-1),F(4)],[F(2),F(4),F(0)]]
V=[[F(3,5),F(0)],[F(4,5),F(0)],[F(0),F(1)]]
W=transpose(V)
T=mm(W,K,V)
Y=mm(W,X,V)
Q=mm(V,T,W)
count=0
for P,b in product([20,24,28],[1,2,3]):
    G=power(T,b)
    D=sub(mm(G,Y),mm(Y,G))
    assert D!=mm(W,sub(mm(power(K,b),X),mm(X,power(K,b))),V)
    def raw(v):
        r,l=v+2,P-v-6
        a=tr(mm(power(T,r),Y,power(T,l),Y))
        assert a==tr(mm(power(Q,r),X,power(Q,l),X))
        return a
    for u in range(b,P-b-6):
        c=raw(u-b)+raw(u+b)-2*raw(u)
        assert c==tr(mm(power(T,u+2-b),D,power(T,P-u-6-b),transpose(D)))>0
        count+=1
print(count,"exact projected commutator comparisons passed")
