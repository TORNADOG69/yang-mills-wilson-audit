"""Checks finite geometry and pointwise comparisons, not the Wilson measure."""
from itertools import product, combinations
from math import isclose
from random import Random


def vertices(x, i, j):
    return tuple(tuple(x[k] + (k == i)*di + (k == j)*dj for k in range(4))
                 for di, dj in product(range(2), repeat=2))


count = 0
for dims in ((8,8,8,8), (8,8,8,16), (16,16,16,8)):
    blocks = tuple(product(*(range(n//4) for n in dims)))
    for i,j in combinations(range(4), 2):
        for x in product(*(range(1,3) if k in (i,j) else range(1,4) for k in range(4))):
            original = vertices(x,i,j)
            copies = set()
            for block in blocks:
                mapped = tuple(sorted(tuple(4*b + (4-v if b%2 else v)
                                            for b,v in zip(block,point))
                                      for point in original))
                assert all(all(4*b < v < 4*b+4 for v,b in zip(point,block))
                           for point in mapped)
                copies.add(mapped)
            assert len(copies)==len(blocks)
            count += len(copies)
    e = (1,2,2,0)
    m = dims[3]
    for t in (0,2,m-2):
        # All six plaquettes of the link in direction zero; t is the midpoint.
        for j in range(1,4):
            for off in (-1,0):
                x = list(e)
                x[-1] = t
                x[j] += off
                assert all(all(0<v<4 for v in point[:3])
                           for point in vertices(x,0,j))

rng=Random(1701)
for _ in range(20000):
    beta=10**rng.uniform(0,12)
    u=2*beta*rng.random()
    eps=rng.random()/4/(1+2*beta)
    perturbed=u-eps*(u+u*u)
    assert perturbed >= 0.75*u or isclose(perturbed,0.75*u)
    assert perturbed-0.25*u >= 0.5*u or isclose(perturbed-0.25*u,0.5*u)
print(f"{count:,} reflected plaquette placements and 20,000 action comparisons passed.")
