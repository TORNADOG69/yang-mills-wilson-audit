"""Run with Python 3, NumPy, SciPy. Finite identities, no Wilson simulation."""
from collections import Counter
from itertools import combinations, product
import numpy as np
from scipy.special import ive


def step(x, i, h=1, n=None):
    y = list(x)
    y[i] += h
    if n:
        y[i] %= n
    return tuple(y)


def filling(h):
    # Integrate the piecewise-constant incidence vectors for v in [0,1)^4.
    w = Counter()
    for t in range(1, h):
        for j in range(4):
            swept = Counter()
            ranges = [range(t+int(l < j)) for l in range(4)]
            for z in product(*ranges):
                # z_j=floor(t*v_j); also require floor((t+1)*v_j)=z_j+1.
                prob = (z[j]+1)/(t*(t+1))
                for l in range(4):
                    if l != j:
                        prob /= len(ranges[l])
                for i in (0, 1):
                    if i == j:
                        continue
                    for side in [0, h]:
                        for x in range(h):
                            p = step(step(z, 1-i, side), i, x)
                            swept[(p, tuple(sorted((i, j))))] += prob
            assert max(swept.values()) <= t**-3+1e-12
            w.update(swept)
    for z in product(range(h), repeat=4):
        for i, j in product(range(h), repeat=2):
            w[(step(step(z, 0, i), 1, j), (0, 1))] += h**-4
    a = np.array(list(w.values()))
    # Four moves per stage in expectation weighted by the motion probability.
    np.testing.assert_allclose(a.sum(), h*h+6*h*(h-1))
    assert a@a <= 625*h
    assert all(0 <= min(x) <= max(x) <= 2*h for x, _ in w)
    print("h=%d, mass=%.6g, squared norm/h=%.6g" % (h, a.sum(), a@a/h))


def geometry(H, m):
    n = H*m
    # Use a translated origin so the segments cross periodic seams.
    links = set()
    for b in product(range(m), repeat=4):
        p = tuple((H*j+n-2) % n for j in b)
        for i in range(4):
            for s in range(1, H-1):
                links.add((step(p, i, s, n), i))
    assert len(links) == 4*m**4*(H-2)
    for x in product(range(n), repeat=4):
        for i, j in combinations(range(4), 2):
            edges = {(x, i), (x, j), (step(x, i, 1, n), j), (step(x, j, 1, n), i)}
            assert len(links & edges) <= 1
    print("interior links", H, m, len(links))


def product_q(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:])]


def rotations():
    rng = np.random.default_rng(45)
    a = np.arcsin(.02/2)
    for h in (1, 2, 7, 20):
        g = rng.normal(size=(h, 4))
        g /= np.linalg.norm(g, axis=1, keepdims=True)
        increments = []
        for sign in [-1, 1]:
            x = np.array([1., 0, 0, 0])
            y = x
            v = np.array([np.cos(3*a/h), 0, 0, sign*np.sin(3*a/h)])
            shifted = []
            for i, edge in enumerate(g, 1):
                rot = product_q(product_q(x*[1, -1, -1, -1], v), x)
                q = product_q(rot, edge)
                shifted.append(q)
                x, y = product_q(x, edge), product_q(y, q)
                vi = np.array([np.cos(3*i*a/h), 0, 0, sign*np.sin(3*i*a/h)])
                np.testing.assert_allclose(y, product_q(vi, x), atol=2e-13)
            increments.append(shifted)
        np.testing.assert_allclose(np.mean(increments, axis=0), g*np.cos(3*a/h), atol=1e-13)
    for b in [.01, 1., 5., 50., 500.]:
        for k in range(1, 101):
            assert ive(k+1, b)/ive(1, b) <= np.exp(-k/(1+b))+1e-13
    q = np.exp(-3)
    factor = 6400*((1+q)/(1-q)**3*(2*a-np.sin(2*a))/np.pi)**(8/9)
    assert factor < 1
    print("good component factor at threshold .02 and s=3", factor)


if __name__ == "__main__":
    for h in [1, 2, 3, 5, 8]:
        filling(h)
    for H, m in [(3, 3), (4, 3), (5, 3)]:
        geometry(H, m)
    rotations()
