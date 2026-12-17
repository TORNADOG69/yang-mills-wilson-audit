from fractions import Fraction
from itertools import combinations, product
from math import prod

powers=[p for p in product(range(4),repeat=4) if sum(p)==3]
es=[tuple(int(i==j) for i in range(4)) for j in range(4)]
rays=es+[
    tuple(a+s*b for a,b in zip(es[i],es[j]))
    for i,j in combinations(range(4),2) for s in (1,-1)
]+[tuple(sum(es[j][i] for j in inds) for i in range(4))
    for inds in combinations(range(4),3)]
matrix=[[Fraction(prod(x**d for x,d in zip(v,p))) for p in powers]
        for v in rays]
assert len(matrix)==len(powers)==20
for i in range(20):
    row=next(j for j in range(i,20) if matrix[j][i])
    matrix[i],matrix[row]=matrix[row],matrix[i]
    for j in range(i+1,20):
        c=matrix[j][i]/matrix[i][i]
        matrix[j]=[a-c*b for a,b in zip(matrix[j],matrix[i])]

# Python complex numbers here only hold small Gaussian integers exactly.
def kernel(z):
    u,v,w,_=(x-1 for x in z)
    a,b=(-v,u,0,0),(-w,0,u,0)
    c=(z[2]-z[2].conjugate())/2
    return [[c*(a[i].conjugate()*b[j]-b[i].conjugate()*a[j])
             for j in range(4)] for i in range(4)]
for z in product((1,1j,-1,-1j),repeat=4):
    h=kernel(z)
    assert all(sum(x*(y-1) for x,y in zip(row,z))==0 for row in h)
    assert all(h[i][j]==h[j][i].conjugate() for i,j in product(range(4),repeat=2))
    assert kernel(tuple(y.conjugate() for y in z))==[[x.conjugate() for x in row] for row in h]
    if sum(y!=1 for y in z)<=1:
        assert not any(any(row) for row in h)
assert kernel((1j,1,1j,1))[1][2]==2j
print("PASS: 20 independent cubic rays, 256 exact phase checks, one nonzero mixed-ray witness")
