"""Exact small representation check for the SU(2) degree-four shear.

The radial linear coefficient is an alternating 4 x 4 array of color
vectors. After color invariance there are 21 quadratic dot products.
Only Python's standard library is needed. No lattice dynamics enters.
"""
from itertools import combinations, combinations_with_replacement, permutations, product

axes = range(4)
edges = list(combinations(axes, 2))
pairs = list(combinations_with_replacement(edges, 2))


def transform(edge, perm, signs):
    a, b = edge
    i, j = perm[a], perm[b]
    sign = signs[a]*signs[b]*(1 if i < j else -1)
    return tuple(sorted((i, j))), sign


def act(pair, perm, signs):
    (a, i), (b, j) = (transform(edge, perm, signs) for edge in pair)
    return tuple(sorted((a, b))), i*j


def main():
    group = [(p, s) for p in permutations(axes) if {p[1], p[2]} == {1, 2}
             for s in product((-1, 1), repeat=4)]
    assert len(group) == 64 and len(pairs) == 21
    q = {((0, 1), (0, 2)), ((1, 3), (2, 3))}
    assert sum(s[1]*s[2] for _, s in group) == 0  # excludes constant
    cols = []
    for a in pairs:
        col = dict.fromkeys(pairs, 0)
        for p, s in group:
            b, sign = act(a, p, s)
            col[b] += sign*s[1]*s[2]
        cols.append(col)
        for b in pairs:
            assert col[b] == (32 if a in q and b in q else 0)
    assert sum(col[a] for col, a in zip(cols, pairs)) == len(group)
    print("Character projector rank 1 with range spanned by", sorted(q))
    # Verify the time reflection and two independent spatial sign flips.
    for i in axes:
        signs = tuple(-1 if j == i else 1 for j in axes)
        for a in q:
            assert act(a, axes, signs) == (a, -1 if i in (1, 2) else 1)
    # The full orbit under permutations has one vector per unordered shear.
    orbit = set()
    for p in permutations(axes):
        orbit.add(frozenset(act(a, p, (1,)*4) for a in q))
    assert len(orbit) == 6
    assert len({pair for row in orbit for pair, sign in row}) == 12
    print("Time even, spatial 1 and 2 odd. Six disjoint shear supports.")


if __name__ == "__main__":
    main()
