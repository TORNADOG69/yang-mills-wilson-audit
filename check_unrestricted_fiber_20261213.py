"""Checks for the single-step unrestricted fiber bounds. Python + SciPy.

Geometry is enumerated exactly. Quaternion and angular tests are
numerical diagnostics. No iteration or infrared rate is tested.
"""
from collections import Counter
from itertools import combinations, product
from math import pi
import numpy as np
from scipy.integrate import quad

axes = range(4)
sites = list(product(range(2), repeat=4))
rng = np.random.default_rng(20261213)
identity = np.array([1., 0., 0., 0.])


def move(x, i):
    return tuple(a + (j == i) for j, a in enumerate(x))


def tree(r, i):
    return not r[i] and not any(r[i+1:])


def mul(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def unit():
    a = rng.normal(size=4)
    return a/np.linalg.norm(a)


def bundles():
    # Directed ring length three. Each free internal link must appear in
    # exactly two bundles and never twice in one bundle.
    counts = Counter()
    err = 0.
    for i in axes:
        for y in range(3):
            occurrences = []
            inside = {}
            cross = {}
            for r in sites:
                if r[i]:
                    continue
                cross[r] = unit()
                for u in (y, (y+1) % 3):
                    key = (u, r, i)
                    if tree(r, i):
                        inside[key] = identity
                    else:
                        occurrences.append(key)
                        inside[key] = unit()
            assert len(occurrences) == len(set(occurrences))
            counts.update(occurrences)
            direct = np.zeros(4)
            for r in sites:
                base = tuple(0 if j == i else r[j] for j in axes)
                if r[i]:
                    direct += mul(cross[base], inside[(y+1) % 3, base, i])
                else:
                    direct += mul(inside[y, base, i], cross[base])
            paired = sum(mul(inside[y, r, i], x) +
                         mul(x, inside[(y+1) % 3, r, i])
                         for r, x in cross.items())
            err = max(err, np.linalg.norm(paired-direct))
    assert len(counts) == 17*3 and set(counts.values()) == {2}
    assert err < 2.e-14
    print("Two appearances per internal variable, pairing error", err)


def faces():
    # Enumerate all plaquettes up to translations by entire blocks.
    # Internal links have a one-site footprint, crossings have two.
    def support(x, i):
        return {tuple(t//2 for t in y) for y in (x, move(x, i))}
    hist = Counter()
    for r in sites:
        for i, j in combinations(axes, 2):
            sets = [support(r, i), support(move(r, i), j),
                    support(move(r, j), i), support(r, j)]
            cells = set.union(*sets)
            diameter = max(sum(abs(x-y) for x, y in zip(a, b))
                           for a, b in product(cells, repeat=2))
            assert diameter <= 2
            hist[len(cells)] += 1
    assert hist == {1: 24, 2: 48, 4: 24}
    print("Cell counts per face", sorted(hist.items()))


def angular():
    # If x is Haar on S^3 and v a fixed unit vector,
    # |(x+v)/2|^2=(1+cos(theta))/2, with weight 2 sin^2(theta)/pi.
    value = quad(lambda t: 8*np.sin(t/2)**2/pi, 0, pi)[0]
    assert abs(value-4.) < 1.e-12
    # For a fixed shift R with norm r, check both sheets of
    # (X+R)/|X+R|. When r>1 the two sheets meet at the cap boundary.
    def density_integral(r):
        endpoint = np.arcsin(1/r) if r > 1 else pi
        def integrand(u):
            theta = endpoint*(1-u*u)
            disc = np.sqrt(max(0., 1-r*r*np.sin(theta)**2))
            axial = r*np.cos(theta)
            jac = sum(max(0., axial+s*disc)**3 for s in (-1, 1))/disc
            return 2/pi*np.sin(theta)**2*jac*(2*endpoint*u)
        return quad(integrand, 0., 1., epsabs=2.e-10)[0]
    errors = [abs(density_integral(r)-1.) for r in (0., .7, .99, 1.02, 2., 7.)]
    assert max(errors) < 1.e-8
    print("Inverse square moment", value, "max sheet integral error", max(errors))


def collar():
    # The universal growth comparison uses only a lower mass per root,
    # an upper bound per site, and a polynomial upper volume bound.
    for eta in (.5, .1, .01):
        j, m = 0, 1.e-4
        while m <= 100*(2*3*j+1)**4:
            j += 1
            m *= 1+eta
        assert m > 100*(6*j+1)**4
        assert m/(1+eta) <= 100*(6*(j-1)+1)**4
        print("Illustrative eta, last repair radius", eta, 3*j-2)


if __name__ == "__main__":
    bundles()
    faces()
    angular()
    collar()
