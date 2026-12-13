"""Exact lattice packing and action checks. No Monte Carlo or gap test."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def signed_witness(L):
    pts = list(product(range(L), repeat=4))
    E = {(x, 0) for x in pts if all(t % 2 == 0 for t in x[1:])}
    assert len(E) == L**4 // 8

    def step(x, d):
        y = list(x)
        y[d] = (y[d] + 1) % L
        return tuple(y)

    def face(x, a, b):
        return (((x, a), 1), ((step(x, a), b), 1),
                ((step(x, b), a), -1), ((x, b), -1))

    groups = {e: [] for e in E}
    faces = []
    for x in pts:
        for a, b in combinations(range(4), 2):
            p = face(x, a, b)
            faces.append(p)
            inside = [e for e, _ in p if e in E]
            assert len(inside) <= 1
            if inside:
                groups[inside[0]].append(p)

    assert Counter(map(len, groups.values())) == {6: len(E)}
    targets = {face(x, 0, 1) for x, _ in E}
    assert len(targets) == len(E)
    assert all(face(x, 0, 1) in groups[(x, 0)] for x, _ in E)
    return pts, groups, faces


# Q8 elements: +/-1, +/-i, +/-j, +/-k, represented by signed integers.
MUL = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(a, b):
    return (1 if a*b > 0 else -1) * MUL[abs(a)-1][abs(b)-1]


def re(p, u):
    a = 1
    for e, s in p:
        b = u[e]
        a = mul(a, -b if s < 0 and abs(b) != 1 else b)
    return a if abs(a) == 1 else 0


def check_action(lattice, rng):
    pts, groups, faces = lattice
    U = {(x, a): rng.choice((1, -1, 2, -2, 3, -3, 4, -4))
         for x in pts for a in range(4)}
    V = dict(U)
    for e in groups:
        V[e] = rng.choice((1, -1, 2, -2, 3, -3, 4, -4))
    joint = sum(re(p, V)-re(p, U) for p in faces)
    separated = 0
    for e, pp in groups.items():
        base = U[e]
        b = sum(re(p, U) for p in pp)
        U[e] = V[e]
        separated += sum(re(p, U) for p in pp)-b
        U[e] = base
    assert joint == separated


def check_constants():
    # 3/(8 pi) > 3/32 > 1/12 from pi < 4.
    assert Fraction(3, 32) > Fraction(1, 12)
    # [pi^(5/2)/(4 sqrt(2))]^2 < 16, via pi < 22/7.
    assert Fraction(22, 7)**5 < 32*16
    assert Fraction(1, 12)/4 == Fraction(1, 48)
    assert Fraction(1, 48)/8 == Fraction(1, 384)
    assert Fraction(1, 384)/8 == Fraction(1, 3072)


if __name__ == "__main__":
    rng = Random(9179)
    for L in (4, 6, 8, 10):
        lattice = signed_witness(L)
        for _ in range(3):
            check_action(lattice, rng)
        print(f"L={L}: {len(lattice[1])} independent conditional targets, exact checks passed")
    check_constants()
    print("Passed rational constant checks.")
