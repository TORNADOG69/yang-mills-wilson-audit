"""Finite checks for the Gaussian coupling and spectral window.
Run with Python 3 and NumPy. The integrals below are Gaussian reference
calculations. They are not samples from the interacting Wilson theory.
"""
from itertools import combinations, product
import numpy as np

pairs = list(combinations(range(4), 2))


def step(x, i, n, sign=1):
    y = list(x)
    y[i] = (x[i]+sign) % n[i]
    return tuple(y)


def square(x, i, j, n):
    return [(x, i), (step(x, i, n), j), (step(x, j, n), i), (x, j)]


def seams(lengths):
    n = tuple(sum(row) for row in lengths)
    blocks = tuple(map(len, lengths))

    def locate(i, x):
        for j, extent in enumerate(lengths[i]):
            if x < extent:
                return j, x
            x -= extent
        raise ValueError(x)

    sites = list(product(*map(range, n)))
    coarse, local = {}, {}
    for x in sites:
        coarse[x], local[x] = map(tuple, zip(*(locate(i, u) for i, u in enumerate(x))))
    cut, tree, roots, selected = {}, set(), {}, set()
    for x in sites:
        for i in range(4):
            y = step(x, i, n)
            if coarse[x] == coarse[y]:
                if not any(local[x][:i]):
                    tree.add((x, i))
                continue
            edge = (coarse[x], i)
            cut[x, i] = edge
            lower = [j for j in range(4) if j != i and local[x][j]]
            if not lower:
                assert edge not in roots
                roots[edge] = (x, i)
            else:
                j = lower[0]
                parent = step(x, j, n, -1)
                assert cut[parent, i] == edge and sum(local[parent]) < sum(local[x])
                selected.add((parent, min(i, j), max(i, j)))
    assert len(roots) == 4*np.prod(blocks)
    assert len(tree) == len(sites)-np.prod(blocks)
    assert len(selected) == len(cut)-len(roots)
    counts = [0, 0, 0]
    for x in sites:
        for i, j in pairs:
            links = square(x, i, j, n)
            a = [cut[e] for e in links if e in cut]
            assert len(a) in [0, 2, 4]
            counts[len(a)//2] += 1
            if (x, i, j) in selected:
                assert len(a) == 2
            if len(a) == 4:
                assert a == square(coarse[x], i, j, blocks)
            if len(a) == 2:
                assert a[0] == a[1]
                for y, d in links:
                    if (y, d) not in cut:
                        l = i+j-d
                        assert local[y][l] in (0, lengths[l][coarse[y][l]]-1)
    print("box", n, "internal / one-cut-direction / two-cut-direction", counts)


def projection():
    n = (3,)*4
    sites = list(product(*map(range, n)))
    index = {x: j for j, x in enumerate(sites)}
    curl = np.zeros((6*len(sites), 4*len(sites)))
    for x in sites:
        for j, (u, v) in enumerate(pairs):
            for (y, d), sign in zip(square(x, u, v, n), (1, 1, -1, -1)):
                curl[6*index[x]+j, 4*index[y]+d] = sign
    U, s, _ = np.linalg.svd(curl, full_matrices=False)
    u = U[:, s > 1e-9]
    assert u.shape[1] == 3*(len(sites)-1)
    proj = u@u.T
    np.testing.assert_allclose(np.diag(proj), .5*(1-1/len(sites)))
    assert np.max(abs(proj[0, 5::6])) < 1e-12
    # Match the time-axis resolvent to the combinatorial projection.
    for j in range(n[3]):
        total = 0.
        for k in product(*map(range, n[:3])):
            if not any(k):
                continue
            p = 4*np.sin(np.pi*np.array(k)/np.array(n[:3]))**2
            w = 2*np.arcsinh(np.sqrt(sum(p))/2)
            total += sum(p[:2])*(np.exp(-j*w)+np.exp(-(n[3]-j)*w))/(
                2*np.sinh(w)*(1-np.exp(-n[3]*w)))
        np.testing.assert_allclose(total/np.prod(n[:3]), proj[0, 6*index[0, 0, 0, j]])
    print("3^4 curl rank", u.shape[1], "shared-edge entry", proj[0, 1])


def scaled_covariance(R):
    # Infinite spatial volume and time, scaled orthant u=R*k.
    # Piecewise Gauss-Legendre integration, fixed rescaled upper limit.
    x, w = np.polynomial.legendre.leggauss(22)
    points = [0, .1, 1, 4, 12, 32, 96]
    y = np.concatenate([(a+b+(b-a)*x)/2 for a, b in zip(points, points[1:])])
    v = np.concatenate([(b-a)*w/2 for a, b in zip(points, points[1:])])
    assert np.pi*R > points[-1]
    p = 4*np.sin(y/(2*R))**2
    B = p[:, None]+p[None, :]
    V = v[:, None]*v[None, :]
    totals = np.zeros(3)
    for z, wz in zip(p, v):
        omega = 2*np.arcsinh(np.sqrt(B+z)/2)
        coeff = V*B*R*wz/(2*np.sinh(omega))
        for i, t in enumerate((1., 1.5, 2.)):
            totals[i] += (coeff*np.exp(-t*R*omega)).sum()
    return 1.5*(totals/np.pi**3)**2


if __name__ == "__main__":
    seams([[2, 2, 2]]*4)
    seams([[2, 3, 2], [3, 3, 2], [3, 2, 2, 2], [2, 3, 3]])
    projection()
    target = 1.5/np.pi**4
    for r in [32, 64, 128, 256]:
        vals = scaled_covariance(r)
        ratios = vals/vals[0]
        print("R=%d, scaled covariance %.10g, transform" % (r, vals[0]), ratios)
    np.testing.assert_allclose(vals[0], target, rtol=.001)
    np.testing.assert_allclose(ratios, np.array([1., 1.5, 2.])**-8, rtol=.001)
