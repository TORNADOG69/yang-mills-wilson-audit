#!/usr/bin/env python3
"""Exact rational symbol identities and direct finite-grid cancellation checks."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import numpy as np
r=Random(181223);N=0
for _ in range(1000):
    normvec=[F(r.randint(-30,30)**2+r.randint(-30,30)**2,1024) for _ in range(4)]
    if sum(normvec)==0: continue
    for i,j in combinations(range(4),2):
        diag=[(normvec[a]+normvec[b])/sum(normvec) for a,b in combinations(range(4),2) if len({a,b}&{i,j})==1]
        assert sum(diag)/4==F(1,2);N+=1
print("PASS exact projection-trace identities",N)
for L in ((4,4,4,4),(4,4,4,6),(5,5,5,4),(3,4,5,6)):
    k=np.stack(np.meshgrid(*[2*np.pi*np.fft.fftfreq(l)for l in L],indexing='ij'),-1)
    q=np.abs(np.exp(1j*k)-1)**2
    den=q.sum(-1)
    grid=np.zeros(L); nonzero=den>0
    for a,b in ((0,1),(0,2),(1,3),(2,3)):
        grid[nonzero]+=(q[...,a][nonzero]+q[...,b][nonzero])/(4*den[nonzero])
    V=int(np.prod(L))
    mixed=4/V*np.fft.ifftn(grid).real
    correction=mixed+2/V**2
    contact=np.zeros(L);contact[(0,)*4]=2/V
    assert np.max(np.abs(correction-contact))<1e-13
    print("PASS actual Fourier grid",L,"sites:",V)
