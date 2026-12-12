"""Open-box versus compact-support variational bounds; floating-point only."""
from itertools import combinations, product
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsmr


def stagger(x, i):
    return x[:i] + (x[i]+1,) + x[i+1:]


def system(r):
    sites = list(product(range(-r, r+2), repeat=4))
    edges = [(v, i) for v in sites for i in range(4) if v[i] < r+1]
    faces = [(v, i, j) for v in sites for i, j in combinations(range(4), 2)
             if v[i] < r+1 and v[j] < r+1]
    colno = {e: k for k, e in enumerate(edges)}
    rows, cols, sign = [], [], []
    for k, (v, i, j) in enumerate(faces):
        rows += [k]*4
        cols += [colno[v, i], colno[stagger(v, i), j],
                 colno[stagger(v, j), i], colno[v, j]]
        sign += [1., 1., -1., -1.]
    d = csr_matrix((sign, (rows, cols)), shape=(len(faces), len(edges)))
    tgt = np.zeros(len(faces))
    k = faces.index(((0,)*4, 0, 1))
    tgt[k] = 1.
    # Both endpoints strict interior means no on-boundary face is missed
    # when the resulting curl is extended by zero.
    inner = [h for h, (v, i) in enumerate(edges)
             if all(-r < z < r+1 for z in v)
             and -r < v[i]+1 < r+1]
    return d, inner, tgt, k


def cost(d, tgt, k):
    a, _, _, _, _, _, _, _ = lsmr(d, tgt, atol=1e-13, btol=1e-13, maxiter=3000)
    projected = d @ a
    assert np.linalg.norm(d.T @ (projected-tgt)) < 1e-9
    np.testing.assert_allclose(np.dot(projected, projected), projected[k],
                               rtol=1e-10, atol=1e-12)
    v = projected / projected[k]
    return 0.5*np.dot(v,v)


if __name__ == "__main__":
    brackets = []
    for r in (1, 2, 3, 4):
        d, inner, tgt, k = system(r)
        low, high = cost(d, tgt, k), cost(d[:,inner], tgt, k)
        assert low < 1. < high
        brackets.append((low, high))
        print(f"r={r}: open {low:.9f}, compact {high:.9f}")
    assert all(a[0] < b[0] and a[1] > b[1] for a,b in zip(brackets,brackets[1:]))
    assert brackets[-1][1]-brackets[-1][0] < .02
