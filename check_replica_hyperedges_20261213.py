"""Exact checks of the exchange-sign argument. Standard library only.

Represent the even log weight by half the log of a rational square.
Choose powers of four so every symmetrized telescoping factor is
a rational power of two with integral exponent.
"""
from fractions import Fraction
from itertools import product
from collections import defaultdict

points = [0, 1, 5, 8, 9]
n = len(points)
states = list(product((-1, 1), repeat=n))


def energy(s):
    a, b, c, d, e = s
    return 2*a*b - b*c + c*d - d*e + a*b*c*e - 2*b*c*d*e + a*c


def reverse(s):
    return tuple(-x for x in s)


def interactions():
    # Telescope 2*energy in units log(2). Average with the reverse
    # orientation so the resulting table is even on every support.
    pieces = []
    constant = 2*energy([1]*n)
    for i in range(n):
        seen = []
        for j in [None] + sorted(range(i), key=lambda j: abs(points[i]-points[j])):
            def raw(s):
                def increment(indices):
                    u = [s[k] if k in indices else 1 for k in range(n)]
                    old = energy(u)
                    u[i] = s[i]
                    return energy(u)-old
                if j is None:
                    return increment([])
                return increment(seen+[j])-increment(seen)
            table = {s: raw(s)+raw(reverse(s)) for s in states}
            if j is not None:
                seen.append(j)
            support = tuple(sorted(seen+[i]))
            assert all(table[s] == table[reverse(s)] for s in states)
            if len(set(table.values())) == 1:
                constant += table[states[0]]
                continue
            assert j is not None
            assert max(abs(points[k]-points[i]) for k in support) <= abs(points[i]-points[j])
            projected = {tuple(s[k] for k in support): table[s] for s in states}
            assert all(projected[tuple(s[k] for k in support)] == table[s] for s in states)
            pieces.append((support, table))
    for s in states:
        assert constant+sum(t[s] for _, t in pieces) == 2*energy(s)
    return constant, pieces


def connected(edges):
    group = {0}
    for _ in range(n):
        for edge in edges:
            if group.intersection(edge):
                group.update(edge)
    return n-1 in group


def run(glued):
    constant, terms = interactions()
    direct = Fraction()
    count = Fraction()
    pos = defaultdict(Fraction)
    signed = defaultdict(Fraction)
    for s in states:
        if any(len({s[i] for i in edge}) > 1 for edge in glued):
            continue
        w = Fraction(4)**energy(s)
        count += w
        direct += w*s[0]*s[-1]
        factors = []
        base = Fraction(2)**constant
        for _, t in terms:
            m = min(t.values())
            base *= Fraction(2)**m
            factors.append(2**(t[s]-m)-1)
        for bits in product((0, 1), repeat=len(terms)):
            weight = base
            for j, active in enumerate(bits):
                if active:
                    weight *= factors[j]
            pos[bits] += weight
            signed[bits] += weight*s[0]*s[-1]
    assert sum(pos.values()) == count and sum(signed.values()) == direct
    linked = Fraction()
    for bits, weight in pos.items():
        links = glued + [terms[j][0] for j, v in enumerate(bits) if v]
        if connected(links):
            linked += weight
        else:
            assert signed[bits] == 0
    assert abs(direct) <= linked <= count
    print("glued", glued, "correlation", direct/count, "connection", linked/count)


if __name__ == "__main__":
    run([])
    run([(0, 1), (3, 4)])
    run([(0, 4)])
