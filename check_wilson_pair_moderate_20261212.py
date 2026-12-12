"""Floating-point checks of the linear rate, not interacting Wilson Monte Carlo."""
import itertools as it
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr

ORIENTATIONS = list(it.combinations(range(4), 2))
ORIGIN = (0, 0, 0, 0)
TARGETS = [(ORIGIN, ij) for ij in ((0, 1), (0, 2), (2, 3))]

def step(x, i):
    return tuple(v + (j == i) for j, v in enumerate(x))

def face_curl(r, compact):
    vertices = list(it.product(range(-r, r + 2), repeat=4))
    def interior(x):
        return all(-r < v < r + 1 for v in x)
    edges = {}
    for x in vertices:
        for i in range(4):
            y = step(x, i)
            if y[i] <= r+1 and (not compact or (interior(x) and interior(y))):
                edges[x, i] = len(edges)
    rr, cc, vv, faces = [], [], [], {}
    for x in vertices:
        for i, j in ORIENTATIONS:
            if x[i] == r+1 or x[j] == r+1:
                continue
            row = len(faces)
            faces[x, (i, j)] = row
            for e, sign in [((x, i), 1), ((step(x, i), j), 1),
                            ((step(x, j), i), -1), ((x, j), -1)]:
                if e in edges:
                    rr.append(row)
                    cc.append(edges[e])
                    vv.append(sign)
    d = coo_matrix((vv,(rr,cc)), shape=(len(faces),len(edges))).tocsr()
    rows = [faces[p] for p in TARGETS]
    g = np.empty((3,3))
    for j, row in enumerate(rows):
        e = np.zeros(d.shape[0])
        e[row] = 1
        field = d @ lsqr(d, e, atol=1e-13, btol=1e-13)[0]
        assert np.linalg.norm(d.T @ (field-e), np.inf) < 1e-10
        g[:, j] = field[rows]
    np.testing.assert_allclose(g, g.T, atol=1e-11)
    return g

def rates(g):
    # In these cubical boxes, the three face diagonals agree by axis permutation.
    np.testing.assert_allclose(g.diagonal(), g[0,0], atol=2e-11)
    assert np.linalg.eigvalsh(g)[0] > 0
    return 1/(g[0,0]+np.abs(g[0,1:]))

def fourier(n):
    u = 1-np.cos(2*np.pi*np.arange(n)/n)
    w = [u.reshape([n if i == j else 1 for i in range(4)]) for j in range(4)]
    den = 2*sum(w)
    den[0,0,0,0] = np.inf  # discard the harmonic mode on the finite grid
    a = np.mean(2*(w[0]+w[1])/den)
    c = np.mean(w[1]*w[2]/den)
    assert abs(a - .5*(1-n**-4)) < 1e-12
    return c, 1/(.5+c)

def main():
    prev_lo, prev_hi = np.zeros(2), np.full(2, np.inf)
    c, rate = fourier(48)
    print(f"Fourier n=48: c_12,13={c:.10f}, edge-sharing rate ~{rate:.10f}")
    for r in range(1,5):
        lo, hi = rates(face_curl(r,False)), rates(face_curl(r,True))
        assert np.all(lo >= prev_lo-1e-10) and np.all(hi <= prev_hi+1e-10)
        assert np.all(lo < [rate, 2]) and np.all(hi > [rate, 2])
        print(f"r={r}: edge sharing [{lo[0]:.10f}, {hi[0]:.10f}]; "
              f"disjoint planes [{lo[1]:.10f}, {hi[1]:.10f}]")
        prev_lo, prev_hi = lo, hi
    assert max(prev_hi-prev_lo) < .001
    print("PASS: independent Fourier and sparse real-space checks")
if __name__ == "__main__":
    main()
