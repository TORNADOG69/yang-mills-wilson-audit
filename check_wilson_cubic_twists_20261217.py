#!/usr/bin/env python3
"""Rational checks of the local algebra; not a partition-integral or continuum proof."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
from random import Random
Q=F
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return dot(x,x)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cx(x,y):
    a,b,c=x;d,e,f=y
    return b*f-c*e,c*d-a*f,a*e-b*d
def par(x):return (0,0,x[2])
def trans(x):return (x[0],x[1],0)
def qprod(q,p):
    a,x=q[0],q[1:];b,y=p[0],p[1:]
    v=add(add(tuple(a*z for z in y),tuple(b*z for z in x)),cx(x,y))
    return (a*b-dot(x,y),*v)
def powers(g,x,j):
    for _ in range(j):
        x=qprod(qprod(g,(0,*x)),(g[0],-g[1],-g[2],-g[3]))[1:]
    return x
def fquat(w):
    n=norm(w);return ((1-n)/(1+n), *(2*z/(1+n) for z in w))
def seam(g,x,sign,j):
    p=powers(g,x,j)
    return norm(sub(p,x) if sign==1 else add(p,x))
def spatial(x,y,z):return norm(cx(x,y))+norm(cx(x,z))+norm(cx(y,z))
def detp(p):return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
def diag_id(x):
    x=tuple(x[0]*v for v in x)
    return (x[1]+1)//2+2*((x[2]+1)//2)
def cycle_type(p):
    seen=set();ans=[]
    for i in range(len(p)):
        if i in seen:continue
        j=i;k=0
        while j not in seen:
            seen.add(j);j=p[j];k+=1
        ans.append(k)
    return tuple(sorted(ans))
def permutations_check():
    D=list(product([1],[-1,1],[-1,1]))
    maps=[]; sizes=Counter()
    for p in permutations(range(3)):
        for s in product([-1,1],repeat=3):
            if detp(p)*s[0]*s[1]*s[2]!=1: continue
            v=[0]*4
            for d in D:
                v[diag_id(d)]=diag_id(tuple(s[i]*d[p[i]] for i in range(3)))
            typ=cycle_type(v);sizes[typ]+=1;maps.append(tuple(v))
    assert len(set(maps))==24
    order=[(1,1,1,1),(1,1,2),(2,2),(1,3),(4,)]
    assert [sizes[k] for k in order]==[1,6,3,8,6]
    chars=[(1,1,1,1,1),(1,-1,1,1,-1),(2,0,2,-1,0),(3,1,-1,0,-1),(3,-1,-1,0,1)]
    for i,a in enumerate(chars):
        for j,b in enumerate(chars):
            assert sum(sizes[k]*u*v for k,u,v in zip(order,a,b))==24*(i==j)
    assert sum(x[0]**2 for x in chars)==24
    return len(maps),len(chars)**2

r=Random(17); total=Counter()
for _ in range(512):
    x=fquat(tuple(Q(r.randint(-12,12),13) for _ in range(3)))[1:]
    y=fquat(tuple(Q(r.randint(-12,12),13) for _ in range(3)))[1:]
    k=Q(r.randint(-80,80),31);g=fquat((0,0,k))
    p=g[0];q=g[3];sin2=2*p*q;cos2=p*p-q*q
    assert seam(g,x,1,1)==4*q*q*norm(trans(x))
    assert seam(g,x,1,2)==4*sin2*sin2*norm(trans(x))
    assert seam(g,x,-1,1)==4*(norm(par(x))+p*p*norm(trans(x)))
    assert seam(g,x,-1,2)==4*(norm(par(x))+cos2*cos2*norm(trans(x)))
    assert seam(g,x,1,3)==4*(3*q-4*q**3)**2*norm(trans(x))
    total['exact seam identities']+=5
    Gx=powers(g,x,1); Gy=powers(g,y,1)
    for a,Ga in [(x,Gx),(y,Gy)]:
        c=cx(a,Ga)
        assert c[2] == sin2*norm(trans(a))
        assert norm(trans(c))==a[2]**2*norm(sub(trans(Ga),trans(a)))
        total['exact rotated cross products']+=2
    c=x[2];d=y[2];b=trans(x);e=trans(y)
    h=tuple(-j for j in b); x0=add(par(x),h)
    assert spatial(x,x0,y)==4*c*c*norm(b)+2*(c*c*norm(e)+d*d*norm(b)+norm(cx(b,e)))
    total['exact equatorial cross products']+=1
    if abs(p)<=Q(1,4):
        raw=seam(g,x,1,2)+seam(g,y,-1,1)+spatial(x,Gx,y)
        ref=d*d+(p*p+c*c)*(norm(b)+norm(e))+norm(cx(b,e))
        assert ref<=128*raw and raw<=128*ref
        total['edge half-turn bounded-comparison samples']+=1
    if abs(cos2)<=Q(1,4):
        raw=seam(g,x,1,1)+seam(g,y,-1,2)+spatial(x,y,Gy)
        ref=norm(b)+d*d+(cos2*cos2+c*c)*norm(e)+norm(e)**2
        assert ref<=128*raw and raw<=128*ref
        total['quarter-turn bounded-comparison samples']+=1
    if Q(1,4)<=p*p<=Q(1,3):
        G2x=powers(g,x,2)
        raw=seam(g,x,1,3)+spatial(x,Gx,G2x)
        ref=((3*q-4*q**3)**2+c*c)*norm(b)+norm(b)**2
        assert ref<=128*raw and raw<=128*ref
        total['third-turn bounded-comparison samples']+=1
sizes,exact=permutations_check()
print(dict(total));print(f'PASS: {sizes} proper rotations and {exact} exact character inner products')
