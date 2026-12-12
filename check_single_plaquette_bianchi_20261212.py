"""Reproduce finite geometry, SU(2) multiplication and the linear benchmark."""
from itertools import combinations, product
import numpy as np


def xplus(x, i, shape, step=1):
    return tuple((v + step) % n if i == j else v
                 for j, (v, n) in enumerate(zip(x, shape)))


def edge_loop(p, shape):
    x, i, j = p
    return [((x, i), 1), ((xplus(x, i, shape), j), 1),
            ((xplus(x, j, shape), i), -1), ((x, j), -1)]


def box_faces(x, axes, shape):
    return {(y, i, j) for k in axes
            for i, j in [tuple(a for a in axes if a != k)]
            for y in [x, xplus(x, k, shape)]}


def check_geometry(shape, i, j):
    x = (0,)*4
    p = (x, i, j)
    faces = [(y, a, b) for y in product(*(range(n) for n in shape))
             for a, b in combinations(range(4), 2)]
    edges = {e for e, _ in edge_loop(p, shape)}
    multiplicity = {f: len(edges & {e for e, _ in edge_loop(f, shape)})
                    for f in faces}
    assert multiplicity[p] == 4
    assert sum(m == 1 for m in multiplicity.values()) == 20
    assert all(m <= 1 for f, m in multiplicity.items() if f != p)
    stars = [box_faces(xplus(x, k, shape, s), sorted((i, j, k)), shape) - {p}
             for k in range(4) if k not in (i, j) for s in (-1, 0)]
    assert len(stars) == 4 and all(len(s) == 5 for s in stars)
    assert len(set.union(*stars)) == 20
    top = (xplus(x, next(k for k in range(4) if k not in (i, j)), shape), i, j)
    assert multiplicity[top] == 0


def mul(a, b):
    return np.r_[a[0]*b[0] - np.dot(a[1:], b[1:]),
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return a * [1, -1, -1, -1]


def stack(vals):
    a = np.array([1., 0., 0., 0.])
    for q in vals:
        a = mul(a, q)
    return a


def angle(a):
    return np.arctan2(np.linalg.norm(a[1:]), a[0])


def random_quat(rng, theta=None):
    if theta is None:
        a = rng.normal(size=4)
        return a / np.linalg.norm(a)
    axis = rng.normal(size=3)
    return np.r_[np.cos(theta), np.sin(theta)*axis/np.linalg.norm(axis)]


def check_metric(rng):
    # Bottom and top loop-oriented edges; vertical edge connects matching vertices.
    a, b, t = [[random_quat(rng) for _ in range(4)] for _ in range(3)]
    transported = [stack([t[i], b[i], inv(t[(i+1) % 4])]) for i in range(4)]
    side = [angle(mul(a[i], inv(transported[i]))) for i in range(4)]
    assert abs(angle(stack(transported)) - angle(stack(b))) < 1e-12
    assert angle(stack(a)) <= angle(stack(b)) + sum(side) + 1e-12

    # In a gauge where the first three opposite edges and verticals equal I,
    # choose bottom edges and the remaining opposite edge with allowed angles.
    eta, phi = .011, rng.uniform(.1, 2.9)
    g = random_quat(rng, phi / 4)
    a = [random_quat(rng, eta*rng.random()) for _ in range(3)]
    a += [mul(random_quat(rng, eta*rng.random()), random_quat(rng, eta*rng.random()))]
    actual = stack([mul(g, u) for u in a])
    uniform = stack([g]*4)
    assert angle(mul(actual, inv(uniform))) <= 5*eta + 1e-12
    assert angle(actual) >= phi - 5*eta - 1e-12
    assert angle(actual) <= phi + 5*eta + 1e-12


def check_projection(n):
    shape = (n,)*4
    vertices = list(product(range(n), repeat=4))
    links = {(x, i): k for k, (x, i) in enumerate(product(vertices, range(4)))}
    faces = [(x, i, j) for x in vertices for i, j in combinations(range(4), 2)]
    d = np.zeros((len(faces), len(links)))
    for k, p in enumerate(faces):
        for e, sign in edge_loop(p, shape):
            d[k, links[e]] = sign
    u, s, _ = np.linalg.svd(d, full_matrices=False)
    r = np.count_nonzero(s > 1e-9)
    assert r == 3*(len(vertices)-1)
    u = u[:, :r]
    diag = np.sum(u*u, axis=1)
    np.testing.assert_allclose(diag, (len(vertices)-1)/(2*len(vertices)), atol=1e-12)
    constrained = u @ u[0] / diag[0]
    assert abs(constrained[0] - 1.) < 1e-12
    assert abs(np.dot(constrained, constrained) - 1./diag[0]) < 1e-12


if __name__ == "__main__":
    for shape in product((3,4), repeat=4):
        for i, j in combinations(range(4), 2):
            check_geometry(shape, i, j)
    rng = np.random.default_rng(9179)
    for _ in range(240):
        check_metric(rng)
    check_projection(3)
    print("Passed 96 periodic face-incidence cases, 240 SU(2) pairs, and the 3^4 projection check.")
