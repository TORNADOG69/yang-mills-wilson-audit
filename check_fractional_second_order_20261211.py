"""Exact geometry, two-sector Haar and perturbation checks (stdlib only)."""
from fractions import Fraction as F
from itertools import combinations, product


def add(x, axis, L):
    return tuple((v + (k == axis)) % L for k, v in enumerate(x))


def face(x, i, j, L):
    return frozenset(((x, i), (x, j), (add(x, i, L), j),
                      (add(x, j, L), i)))


def geometry(b):
    L = b + 4
    allfaces = [face(x, i, j, L) for x in product(range(L), repeat=3)
                for i, j in combinations(range(3), 2)]
    incidence = {}
    for p in allfaces:
        for e in p:
            incidence.setdefault(e, []).append(p)
    seen = set()
    W = 3 * b**3
    for y, z in product(range(b - 1), range(b)):
        p = face((b - 2, y, z), 0, 1, L)
        q = face((b - 1, y, z), 0, 1, L)
        rim = p ^ q
        assert rim not in seen and len(rim) == 6
        seen.add(rim)
        hits = set()
        for first in incidence[next(iter(rim))]:
            second = first ^ rim
            if second in incidence[next(iter(rim - first))]:
                hits.add(frozenset((first, second)))
        assert hits == {frozenset((p, q))}
        inside = lambda edge: all(v < b for v in edge[0])
        (shared,) = p & q
        assert (sum(map(inside, p)), sum(map(inside, q)), inside(shared)) == (4, 3, True)
    return W, len(seen)


def check():
    # Reduce to two independent Haar holonomies. Product character = 4xy,
    # and half the merged character = xy minus the dot product of axes
    # times sqrt((1-x^2)(1-y^2)). The cross moment vanishes.
    ex2, et2 = F(1, 4), F(1, 3)
    gram = (ex2**2, (1-ex2)**2 * et2)
    def inner(a, b):
        return sum(k*x*y for k, x, y in zip(gram, a, b))
    pair = (4, 0)
    channels = ((1, -1), (3, 1))
    norms = [inner(v, v) for v in channels]
    assert inner(*channels) == 0 and norms == [F(1, 4), F(3, 4)]
    for b in (2, 3, 4, 7, 12):
        W, count = geometry(b)
        assert count == b*(b-1)
        for outer_p, outer_q, shared in product((-2, 0, 3), repeat=3):
            S_p, S_q = outer_p+shared, outer_q+shared
            for c, state, norm in zip((0, 4), channels, norms):
                E = 9+c
                # Compute bra matrix elements from the Haar inner product.
                v_omega1 = inner(state, pair) * (F(1, 24) + F(1, 24))
                m_omega1 = inner(state, pair) * (F(S_p, 96) + F(S_q, 96))
                d = F(3, 2)*(outer_p+outer_q)+c*shared
                got = (d*v_omega1/E-m_omega1)/(norm*W)
                assert got == F((c-3)*(8*shared-S_p-S_q), 96*E*W)
        v0 = inner(channels[0], pair)/12
        m0 = inner(channels[0], pair)*F(7, 96)
        unit_amp = (F(15, 2)*v0/9-m0)*2/W
        assert unit_amp == -F(1, 576*W)
        assert count * unit_amp**2 == F(b*(b-1), 1728**2*b**6)
    print("PASS: exact Haar Gram matrix, both spin channels and five cubic boxes")


if __name__ == "__main__":
    check()
