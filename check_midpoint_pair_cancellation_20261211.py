"""Exact rational checks of the pair identity; not a Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(20261211)


def check(p, pi, b, f):
    inds = range(len(pi))
    h = [sum(p[y][x] * b[y][x] for x in inds) for y in inds]
    v = [sum(p[y][x] * (b[y][x] - h[y]) ** 2 for x in inds) for y in inds]
    d = [sum(p[y][x] * (b[y][x] - h[y]) * f[x] for x in inds) for y in inds]
    mp = [h[y] * sum(p[y][x] * f[x] for x in inds) for y in inds]
    path = [(x, y, z, pi[x] * p[x][y] * p[y][z])
            for x, y, z in product(inds, repeat=3)]
    pair = sum(q * (b[y][x] - h[y]) * (b[y][z] - h[y]) * f[x] * f[z]
               for x, y, z, q in path)
    assert pair == sum(pi[y] * d[y] ** 2 for y in inds)
    increment = [sum(p[y][x] * (f[x] - f[y]) ** 2 for x in inds) for y in inds]
    energy2 = sum(pi[y] * increment[y] for y in inds)
    assert 0 <= pair <= sum(pi[y] * v[y] * increment[y] for y in inds) <= max(v) * energy2
    mean_h2 = sum(pi[y] * h[y] ** 2 for y in inds)
    centered = sum(q * (b[y][x] * b[y][z] - mean_h2) * f[x] * f[z]
                   for x, y, z, q in path)
    midpoint = sum(pi[y] * (h[y] ** 2 - mean_h2)
                   * sum(p[y][x] * f[x] for x in inds) ** 2 for y in inds)
    assert centered == pair + 2 * sum(pi[y] * d[y] * mp[y] for y in inds) + midpoint


for _ in range(160):
    n = rng.randrange(2, 6)
    v = [[rng.randrange(1, 7) for _ in range(3)] for _ in range(n)]
    # Positive Gram conductances give a reversible positive-semidefinite P.
    c = [[sum(a * b for a, b in zip(i, j)) for j in v] for i in v]
    m = [sum(row) for row in c]
    pi = [F(a, sum(m)) for a in m]
    p = [[F(x, a) for x in row] for a, row in zip(m, c)]
    b = [[F(rng.randrange(-8, 9), rng.randrange(1, 7)) for _ in range(n)] for _ in range(n)]
    f = [F(rng.randrange(-9, 10), rng.randrange(1, 8)) for _ in range(n)]
    check(p, pi, b, f)
p = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
h = [F(3, 4), 0]
assert [h[0] ** 2 - F(9, 32), -F(9, 32)] == [F(9, 32), -F(9, 32)]
for k in (10, 100, 1000):
    eps = F(1, k)
    f = [1 + eps, 1 - eps]
    centered = F(9, 32) * (1 + eps) ** 2 - F(9, 32) * (1 + eps ** 2 / 4)
    assert centered / (eps ** 2 / 2) > k
    check(p, [F(1, 2), F(1, 2)], [[1, 0], [0, 0]], f)
for k in (10, 100, 1000):
    eps = F(1, k)
    p = [[1 - eps, eps], [eps, 1 - eps]]
    v = eps * (1 - eps)
    b = [[0, 1], [1, 0]]
    f = [1, -1]
    d = [sum(p[y][x] * (b[y][x] - eps) * f[x] for x in range(2))
         for y in range(2)]
    assert sum(x*x for x in d) / (2 * v * 2 * eps) == 2 * (1 - eps)
    check(p, [F(1, 2), F(1, 2)], b, f)
print("160 exact rational chains and six two-state witness checks passed.")
