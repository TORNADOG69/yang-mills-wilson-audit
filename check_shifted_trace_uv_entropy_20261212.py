"""Exact orbit checks plus stable numerical checks of the two limit orders."""
from fractions import Fraction
from math import exp, expm1, log1p


def enumerate_trace(p, k, d, q):
    n = (p * k) ** d
    side = p * k
    shift = [i - i % side + (i % side + k) % side for i in range(n)]
    normal = shifted = Fraction(0)
    for bits in range(1 << n):
        w = q ** bits.bit_count()
        normal += w
        if all(((bits >> i) ^ (bits >> j)) & 1 == 0
               for i, j in enumerate(shift)):
            shifted += w
    return normal, shifted


def logs(p, k, m):
    q = exp(-m * p)
    n = (p*k)**3
    log_r = n * (log1p(q**p)/p - log1p(q))
    return log_r, n*q


def main():
    cases = [(2,1,3), (2,2,2), (3,1,2), (3,2,1), (5,2,1)]
    for p, k, d in cases:
        n = (p*k)**d
        for q in [Fraction(1, 7), Fraction(2, 3)]:
            z, z_shift = enumerate_trace(p, k, d, q)
            assert z == (1+q)**n and z_shift == (1+q**p)**(n//p)
    for p in [2, 3, 8, 32, 80]:
        for k in [1, 4, 64, 256]:
            for m in [0.13, 0.7, 1.3]:
                l, nq = logs(p, k, m)
                assert nq/4 <= -l <= nq
    assert -expm1(logs(8, 64, 1)[0]) > 0.999999
    assert -expm1(logs(64, 2, 1)[0]) < 1e-18
    l, nq = logs(80, 2, 1)
    assert abs(-expm1(l)/nq-1) < 1e-12
    print("PASS: 10 exact shifted traces, 60 two-sided bounds, 3 limit checks.")


if __name__ == "__main__":
    main()
