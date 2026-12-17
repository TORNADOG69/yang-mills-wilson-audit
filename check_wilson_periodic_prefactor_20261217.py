#!/usr/bin/env python3
"""Exact quick checks of the lattice Gaussian determinant plus Fourier cross-check."""
from itertools import product
import numpy as np
import sympy as sy
from math import cos, pi, exp, acosh
def calc(L):
    V=int(np.prod(L)); sites=list(product(*(range(l) for l in L))); I={x:i for i,x in enumerate(sites)}
    def nbr(x,j):
        w=list(x);w[j]=(w[j]+1)%L[j];return tuple(w)
    tree=set(); close=set()
    for x in sites:
        if any(x):
            j=max(i for i in range(4) if x[i]);y=list(x);y[j]-=1
            tree.add((tuple(y),j))
    for j in range(4):close.add((tuple((L[i]-1 if i==j else 0)for i in range(4)),j))
    edges=[(x,j)for x in sites for j in range(4)if (x,j)not in tree|close]
    assert len(edges)==3*V-3
    J={e:i for i,e in enumerate(edges)}
    B=np.zeros((6*V,len(edges)),dtype=np.int64)
    Lap=np.zeros((V,V),dtype=np.int64)
    rr=0
    for x in sites:
        for j in range(4):
            y=nbr(x,j);Lap[I[x],I[x]]+=2;Lap[I[x],I[y]]-=1;Lap[I[y],I[x]]-=1
            for k in range(j+1,4):
                for e,s in (( (x,j),1),((y,k),1),((nbr(x,k),j),-1),((x,k),-1)):
                    if e in J:B[rr,J[e]]+=s
                rr+=1
    tau=sy.Matrix(Lap[1:,1:].tolist()).det(method='domain-ge')
    G=sy.Matrix((B.T@B).tolist()).det(method='domain-ge')
    assert G==V*tau**2
    return V,len(edges),len(str(G))
for l in ((2,2,2,2),(2,2,2,3),(2,2,3,3)):
    print('PASS exact determinant and gradient cofactor',l,calc(l))
N=0
for p in (.13,.6,1.0,1.8,5.0,8.0,12.0):
    e=acosh(1+p/2)
    for nt in range(2,25):
        log_prod=sum(np.log(p+2-2*cos(2*pi*k/nt))for k in range(nt))
        expected=nt*e+2*np.log1p(-exp(-nt*e))
        assert abs(log_prod-expected)<2e-12
        N+=1
print('PASS floating-point roots-of-unity comparisons',N)
