"""Exact two-separator audit. Pure rational arithmetic, no simulated fields."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def dot(weight, x, y):
    return sum(weight[i] * x[i] * y[i] for i in weight)


def project(weight, x, *coords):
    def key(i):
        return tuple(i[j] for j in coords)
    mass, moment = defaultdict(F), defaultdict(F)
    for i, w in weight.items():
        mass[key(i)] += w
        moment[key(i)] += w * x[i]
    return {i: moment[key(i)] / mass[key(i)] for i in weight}


def minus(x, y):
    return {i: x[i] - y[i] for i in x}


def audit(n):
    e = F(1, n)
    s = e**4
    K = ((2*e, s, s, e), (s, F(1), s, e),
         (s, s, F(1), e), (e, e, e, F(1)))
    assert all(K[i][i] > sum(row)-K[i][i] for i, row in enumerate(K))
    X = ((F(0), F(1), F(-1), F(0)),) + ((F(0),)*4,)*3
    w = {(c, a, b, r): K[c][b]*K[a][b]*K[c][r]*K[a][r]
         for c, a, b, r in product(range(4), repeat=4)}
    Z = sum(w.values())
    w = {i: v/Z for i, v in w.items()}
    f = {(c, a, b, r): X[c][b]/K[c][b] for c, a, b, r in w}
    h = project(w, f, 0, 1)
    g = project(w, f, 2, 3)
    z = project(w, f, 0, 2, 3)
    q = minus(project(w, h, 0, 2, 3), project(w, h, 2, 3))
    y = minus(z, g)

    def norm2(x):
        return dot(w, x, x)

    H, G, D, R = map(norm2, (h, g, q, y))
    assert dot(w, q, y) == H-dot(w, h, g)
    assert (H-dot(w, h, g))**2 <= D*R
    assert norm2(project(w, q, 1, 2, 3)) == 0
    assert H*Z == 2*(1-s)**2
    assert G*Z == 2*(5*e**2+2*s**2)
    assert norm2(z)*Z == 2*sum(K[0][k]*K[k][l]*K[l][1]
                               for k, l in product(range(4), repeat=2))/s
    assert sum(w[c,a,b,r]*f[c,a,b,r]*f[a,c,b,r]*f[c,a,r,b]*f[a,c,r,b]
               for c,a,b,r in w)*Z == 4
    assert F(1, 3) < H < 1 and G <= 4*e**2 and D/H <= 16*e**2
    return D/H, R


if __name__ == "__main__":
    for n in [2**j for j in range(2, 19)]:
        d, residual = audit(n)
    print("17 exact symmetric quadrant laws passed")
