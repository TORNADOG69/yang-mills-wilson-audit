#!/usr/bin/env python3
"""Exact identity-background Wilson fiber kernel; Python standard library."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
import sys

BITS = tuple(product(range(2), repeat=4))
ZERO = (0, 0, 0, 0)
N = 45

def plus(x, mu, n=1):
    return tuple(v + (n if i == mu else 0) for i, v in enumerate(x))

def tree(r, mu):
    return r[mu] == 0 and not any(r[mu+1:])

def pivot(r, mu):
    return r == plus(ZERO, mu)

LABELS = tuple((r, mu) for r in BITS for mu in range(4)
               if not tree(r, mu) and not pivot(r, mu))
INDEX = {a: i for i, a in enumerate(LABELS)}

def comb(root, r):
    x = root
    for i, v in enumerate(r):
        if v:
            yield x, i
            x = plus(x, i)

def coarse_stencil(mu):
    out = Counter()
    for r in BITS:
        out.update(comb(ZERO, r))
        out.update(((r, mu), (plus(r, mu), mu)))
        out.subtract(comb(plus(ZERO, mu, 2), r))
    return {key: val for key, val in out.items() if val}

@cache
def link2(x, mu):
    """Integer stencil for twice the link tangent in the zero-blocked tangent slice."""
    y, r = tuple(a//2 for a in x), tuple(a % 2 for a in x)
    if tree(r, mu):
        return ()
    if not pivot(r, mu):
        return ((y, INDEX[r, mu], 2),)
    result = []
    st = coarse_stencil(mu)
    assert st[r, mu] == 2
    for (u, nu), a in st.items():
        off, t = tuple(v//2 for v in u), tuple(v%2 for v in u)
        if (off, t, nu) == (ZERO, r, mu) or tree(t, nu):
            continue
        assert not pivot(t, nu)
        target = tuple(v+w for v, w in zip(y, off))
        result.append((target, INDEX[t, nu], -a))
    return tuple(result)

def plaquette2(x, mu, nu):
    row = Counter()
    for y, j, sign in ((x, mu, 1), (plus(x, mu), nu, 1),
                       (plus(x, nu), mu, -1), (x, nu, -1)):
        for off, col, val in link2(y, j):
            row[off, col] += sign*val
    return [(off, col, val) for (off, col), val in row.items() if val]

def kernel4():
    """K4[d] is four times Hessian block at row cell d, column cell zero."""
    assert len(LABELS) == N
    k = defaultdict(Counter)
    for x in BITS:
        for mu, nu in combinations(range(4), 2):
            c = plaquette2(x, mu, nu)
            for s, i, a in c:
                for t, j, b in c:
                    d = tuple(v-w for v, w in zip(s, t))
                    k[d][i, j] += a*b
    result = {d: [[v[i, j] for j in range(N)] for i in range(N)]
              for d, v in k.items() if any(v.values())}
    assert set(result) == {tuple(-a for a in d) for d in result}
    for d, h in result.items():
        opposite = result[tuple(-a for a in d)]
        assert h == [list(row) for row in zip(*opposite)]
    assert max(abs(a) for d in result for a in d) == 1
    return result

def main():
    k = kernel4()
    print(f"Exact 4K: {len(k)} nonzero shifts, {N} fiber coordinates, range 1")
    print(f"Nonzero integer entries: {sum(bool(c) for A in k.values() for row in A for c in row)}")
    if "--replay-79" in sys.argv:
        import numpy as np
        import check_exact_symbol_zeros_20261213 as previous
        # Every entry is a small integer divided by 4, represented exactly here.
        previous.kernel = lambda _L: {R: np.asarray(A, dtype=np.float64)/4
                                     for R, A in k.items()}
        previous.main()

if __name__ == "__main__":
    main()
