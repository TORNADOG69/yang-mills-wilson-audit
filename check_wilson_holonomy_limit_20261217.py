#!/usr/bin/env python3
"""Exact finite arithmetic corroborations; not a proof of the asymptotics."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod
import random
r=random.Random(20261217)
def det(a):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        *prod(a[i][p[i]] for i in range(len(p))) for p in permutations(range(len(a))))
d=0
for L in ((4,4,4,4),(4,4,4,6),(4,5,6,8),(5,8,9,17)):
  for j in range(4):
    for _ in range(128):
        a=[F(r.randint(-100,100),101) for i in range(4)];a[j]=F(1)
        w=[a[i]/L[i] for i in range(4)];q=sum(x*x for x in w)
        J=[i for i in range(4) if i!=j]
        mat=lambda i,k: (q*(i==k)-w[i]*w[k])/(L[i]*L[k])
        assert det([[mat(i,k) for k in J] for i in J]) == q*q/prod(L)**2
        d+=1
print(f'PASS {d} exact pivot/Jacobian determinant cases')
# Conditional Gaussian covariance from Wick, checked for rational unit directions.
N=0
for _ in range(384):
    a=[F(r.randint(-40,40),41) for _ in range(3)];a2=sum(x*x for x in a)
    v=[(1-a2)/(1+a2)]+[2*x/(1+a2) for x in a]
    assert sum(x*x for x in v)==1
    P=[[int(i==j)-v[i]*v[j] for j in range(4)] for i in range(4)]
    for i,j in ((0,1),(1,2),(2,3)):
        s=v[i]*v[j]
        A=[[s*int(k==l)+F(1,2)*(int(k==i and l==j)+int(k==j and l==i)) for l in range(4)] for k in range(4)]
        AP=[[sum(A[k][m]*P[m][l] for m in range(4)) for l in range(4)] for k in range(4)]
        assert sum(AP[k][k] for k in range(4))==2*s
        assert 2*sum(AP[k][l]*AP[l][k] for k in range(4) for l in range(4)) == 1-v[i]**2-v[j]**2+4*s*s
        N+=2
assert 2*(1-2*F(1,4)+4*F(1,24))+16*F(1,24)==2
print(f'PASS {N} exact conditional Wick identities and total variance')
# Untwisted and half-turn deck labels verify the residual words on all cells.
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-v for v in a)
origin=(0,0,0)
K=0
for M,n,s in product(range(4,10),range(2,12),[(1,1,1),(1,-1,-1)]):
    def A(x):return tuple(a*b for a,b in zip(x,s))
    def power(k,x):return A(x) if k%2 else x
    def times(x,y):return add(x[0],power(x[1],y[0])), x[1]+y[1]
    def inv(x):return neg(power(x[1],x[0])),-x[1]
    def spatial(x,i,sign=1):
        d=list(x);d[i]+=sign;j,d[i]=divmod(d[i],M)
        return tuple(d),(tuple(j*int(k==i) for k in range(3)),0)
    def time_label(x,t):
        if t<n-1:return x,(origin,0)
        v=A(x)
        return tuple(z%M for z in v),(A(tuple(z//M for z in v)),1)
    for x in product(range(M),repeat=3):
      for t in (0,n-1):
       for i in range(3):
        y,h=spatial(x,i);ay,j=time_label(y,t);ax,k=time_label(x,t)
        ax1,l=spatial(ax,i,s[i] if t==n-1 else 1)
        assert ay==ax1 and times(times(times(h,j),inv(l)),inv(k))==(origin,0)
        K+=1
print(f'PASS {K} exact periodic/rotated deck-plaquette cases')
