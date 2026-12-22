"""Exact finite-state regressions for the pair endpoint-potential identity."""
from fractions import Fraction as F
from random import Random


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def check(p, pi, b, f):
    n = len(pi)
    assert sum(pi) == 1 and all(sum(row) == 1 for row in p)
    assert all(pi[i]*p[i][j] == pi[j]*p[j][i] for i in range(n) for j in range(n))
    assert all(b[i][j] == b[j][i] for i in range(n) for j in range(n))
    a = [[b[i][j]*p[i][j] for j in range(n)] for i in range(n)]
    h = list(map(sum, a))
    mu = sum(w*x*x for w, x in zip(pi, h))
    p2, a2 = matmul(p, p), matmul(a, a)
    r = [[a2[i][j]-mu*p2[i][j] for j in range(n)] for i in range(n)]
    g = [sum(a[i][j]*h[j] for j in range(n))-mu for i in range(n)]
    assert list(map(sum, r)) == g and sum(w*x for w, x in zip(pi, g)) == 0
    bmax = max(abs(x) for row in b for x in row)

    def dirichlet(k):
        return sum(pi[i]*k[i][j]*(f[i]-f[j])**2
                   for i in range(n) for j in range(n))/2

    form = sum(pi[i]*f[i]*r[i][j]*f[j] for i in range(n) for j in range(n))
    pot = sum(w*t*x*x for w, t, x in zip(pi, g, f))
    assert form == pot-dirichlet(r)
    assert abs(form-pot) <= (bmax*bmax+mu)*dirichlet(p2)
    assert dirichlet(p2) <= 2*dirichlet(p)
    assert all(abs(r[i][j]) <= (bmax*bmax+mu)*p2[i][j]
               for i in range(n) for j in range(n))
    return h, g, r


def main():
    rng = Random(1212)
    for n in range(2, 10):
        for _ in range(20):
            w = [[0]*n for _ in range(n)]
            b = [[F(0)]*n for _ in range(n)]
            for i in range(n):
                for j in range(i, n):
                    w[i][j] = w[j][i] = rng.randint(1, 19)
                    b[i][j] = b[j][i] = F(rng.randint(-9, 9), rng.randint(1, 9))
            row_mass = list(map(sum, w))
            p = [[F(w[i][j], row_mass[i]) for j in range(n)] for i in range(n)]
            pi = [F(m, sum(row_mass)) for m in row_mass]
            f = [F(rng.randint(-9, 9), rng.randint(1, 9)) for _ in range(n)]
            check(p, pi, b, f)
    p = [[F(1, 3)]*3 for _ in range(3)]
    v = [1, 2, 0]
    b = [[F(3, 5)*(int(i == j)-F(2*v[i]*v[j], 5)) for j in range(3)]
         for i in range(3)]
    h, g, r = check(p, p[0], b, [1, 3, -2])
    assert len({x*x for x in h}) == 3 and g == [0]*3
    assert r == [[(int(i == j)-p[i][j])/25 for j in range(3)] for i in range(3)]
    print("PASS: 160 rational kernels and exact oscillating-midpoint example")


if __name__ == "__main__":
    main()
