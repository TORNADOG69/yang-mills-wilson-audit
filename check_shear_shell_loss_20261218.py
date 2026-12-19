"""Exact checks for the ordered shear comparison after #210.
Python 3.10+, standard library. No Monte Carlo calculations.
"""
from fractions import Fraction as Q
from math import comb
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Assertions are part of the certificate")


def angular():
    # (P11 P22 + P12^2) - (2/3) P12^2, twice the spin-2 component.
    # Spherical averages of n1^2, n1^4 and n1^2 n2^2.
    v = Q(1, 3)
    # Fourth moments u=3w by invariance under a pi/4 rotation.
    w = v/5
    u = 3*w
    assert 3*u+6*w == 1 and u == (2*u+6*w)/4
    return (1, 2*v, (2-Q(2, 3))*w)


def derivative(p):
    # K_i' = -K_{1-i} - i K_i/x for i in {0,1}.
    out = defaultdict(int)
    for (i, j), v in p.items():
        out[1-i, j] -= v
        out[i, j-1] += (j-i)*v
    return out


def shear():
    # Integral of (s^2-1)^(j+1/2) exp(-xs) from 1 to infinity
    # is (2j+1)!! K_{j+1}(x)/x^(j+1).
    a, b, c = angular()
    assert (a, b, c) == (1, Q(2, 3), Q(4, 45))
    # Reduce K2, K3 to K0 and K1 by the three-term recurrence.
    p = defaultdict(int)

    def add(i, j, value):
        if i < 2:
            p[i, j] += value
        else:
            add(i-2, j, value)
            add(i-1, j-1, 2*(i-1)*value)

    for k, value in enumerate((3*a, 9*b, 45*c), 1):
        add(k, -k, value)
    return p


def positive(coeff):
    # Strictly positive on [0,infinity). Split [0,8] into intervals
    # [j/8,(j+1)/8]. Map y>=0 to (j+(j+1)y)/(8(1+y)).
    n = len(coeff)-1
    assert coeff[0] > 0 and coeff[n] > 0
    for j in range(64):
        out = [0]*(n+1)
        for i, v in enumerate(coeff):
            for a in range(i+1):
                z = v*8**(n-i)*comb(i, a)*j**(i-a)*(j+1)**a
                for b in range(n-i+1):
                    out[a+b] += z*comb(n-i, b)
        assert min(out) > 0, (j, out)
    # For the tail substitute x=8+y.
    assert all(sum(coeff[i]*comb(i, a)*8**(i-a)
                   for i in range(a, n+1)) > 0 for a in range(n+1))


def certify(j, num, den):
    p = shear()
    for _ in range(j):
        p = derivative(p)
    lhs = defaultdict(int)
    for (i, k), v in p.items():
        lhs[i, k] -= num*v
    for (i, k), v in derivative(p).items():
        lhs[i, k+1] -= den*v
    # x^(4+j) (-den x d/dx - num) p = A K2 + B K1
    # after using K0=K2-2 K1/x.
    A, B = defaultdict(int), defaultdict(int)
    for (i, k), v in lhs.items():
        k += 4+j
        if i == 0:
            A[k] += v
            B[k-1] -= 2*v
        else:
            B[k] += v
    assert not any(k < 0 and v for c in (A, B) for k, v in c.items())
    # Substitute K2/K1 >= 2/x + (8x-1)/(8x+3), clear x(8x+3).
    P = defaultdict(int)
    for k, v in A.items():
        for l, w in enumerate((6, 15, 8)):
            P[k+l] += w*v
    for k, v in B.items():
        P[k+1] += 3*v
        P[k+2] += 8*v
    for c in (A, B, P):
        coeff = [Q(c[i]) for i in range(1+max(k for k in c if c[k]))]
        assert all(v.denominator == 1 for v in coeff)
        coeff = list(map(int, coeff))
        if c is not B:
            positive(coeff)
        print(("A" if c is A else "B" if c is B else "P"), coeff)
    print("Certified exponent", Q(num, den))


if __name__ == "__main__":
    certify(0, 16, 3)
    certify(2, 29, 4)
