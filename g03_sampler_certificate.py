"""Exact linear plaquette sampler certificate for pinned G03 at degree four."""
from itertools import combinations

N, P = 4, 65521
pairs = list(combinations(range(N), 2))
zero = (0,) * N
unit = [tuple(int(j == i) for j in range(N)) for i in range(N)]

def add(x, y):
    return tuple(a + b for a, b in zip(x, y))

def compositions(d, n):
    if n == 1:
        yield (d,)
    else:
        for a in range(d + 1):
            for tail in compositions(d - a, n - 1):
                yield (a,) + tail

def edge(g, k, x):
    # Twelve times the integral along x to x + e_k.
    n = g[k]
    assert 12 % n == 0
    out = (12 // n) * ((x[k] + 1)**n - x[k]**n)
    for l in range(N):
        if l != k:
            out *= x[l]**g[l]
    return out

def circulation(g, k, i, j, x):
    if k == i:
        return edge(g, i, x) - edge(g, i, add(x, unit[j]))
    if k == j:
        return edge(g, j, add(x, unit[i])) - edge(g, j, x)
    return 0

def main():
    offsets = [zero] + unit + [add(e, e) for e in unit] + [
        add(unit[i], unit[j]) for i, j in pairs
    ]
    basis = []
    for d in range(2, 5):
        for g in compositions(d, N):
            nz = [i for i, m in enumerate(g) if m]
            basis.extend((g, nz[0], j) for j in nz[1:])
    matrix = [
        [circulation(g, v, i, j, x) - circulation(g, u, i, j, x)
         for g, u, v in basis]
        for i, j in pairs for x in offsets
    ]
    assert (len(matrix), len(basis)) == (90, 71)
    rows = [[val % P for val in row] for row in matrix]
    ids = list(range(len(rows)))
    det = 1
    for j in range(len(basis)):
        k = next(i for i in range(j, len(rows)) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        ids[j], ids[k] = ids[k], ids[j]
        pivot = rows[j][j]
        det = det * pivot % P
        inverse = pow(pivot, -1, P)
        for i in range(j + 1, len(rows)):
            factor = rows[i][j] * inverse % P
            if factor:
                rows[i][j:] = [
                    (x - factor * y) % P
                    for x, y in zip(rows[i][j:], rows[j][j:])
                ]
    assert det == 18207
    print(f"90 x 71; rank 71; selected ordered minor = {det} mod {P}")
    print("Selected rows (zero-indexed):", ids[:len(basis)])

if __name__ == "__main__":
    main()
