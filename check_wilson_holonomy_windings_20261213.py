"""Exact alias test plus numerical tests of the SU(2) flat fiber symbol."""
from itertools import product
import numpy as np


def exact_alias_test():
    # In F_13, 2 generates the nonzero group. The two axes have 3, 4 points.
    p, w = 13, 2
    twists = (2, 5)
    ns = (3, 4)
    checks = 0
    for l in product(range(-9, 10), repeat=2):
        average_sum = sum(
            int(np.prod([pow(t, a, p) * pow(w, 12//n*a*j, p)
                         for t, a, n, j in zip(twists, l, ns, k)]))
            for k in product(*(range(n) for n in ns))
        ) % p
        survives = all(a % n == 0 for a, n in zip(l, ns))
        expected = (12 * int(np.prod([pow(t, a, p)
                                     for t, a in zip(twists, l)]))
                    if survives else 0) % p
        assert average_sum == expected
        checks += 1
    print("Exact Laurent character selections:", checks)


sites = list(product(range(2), repeat=4))
links = [(r, i) for r in sites for i in range(4)]


def symbol_logdet(k):
    z = np.exp(1j*np.asarray(k))
    tree = lambda r, i: r[i] == 0 and not any(r[i+1:])
    pivot = lambda r, i: r[i] == 1 and sum(r) == 1
    free = [e for e in links if not (tree(*e) or pivot(*e))]
    assert len(free) == 45
    a = {e: np.zeros(45, dtype=complex) for e in links}
    for i, e in enumerate(free):
        a[e][i] = 1
    for i in range(4):
        u = sum(a[r, i] for r in sites if not r[i])
        v = sum(a[r, i] for r in sites if r[i])
        (e,) = [r for r in sites if pivot(r, i)]
        a[e, i] = -v-(1+z[i])*u/2
    def cross(r, i, j):
        s = tuple(1-ri if v == i else ri for v, ri in enumerate(r))
        return z[i]**r[i]*a[s, j]
    c = np.array([a[r, i]+cross(r, i, j)-a[r, j]-cross(r, j, i)
                  for r in sites for i in range(4) for j in range(i+1, 4)])
    sign, logdet = np.linalg.slogdet(c.conj().T @ c)
    assert abs(sign-1) < 1e-10
    return logdet


def grid_sum(ns, phi):
    ns = np.asarray(ns)
    return sum(symbol_logdet((2*np.pi*np.array(k)+phi)/ns)
               for k in product(*(range(n) for n in ns)))


def checks():
    ns = (2, 3, 2, 2)
    phi = np.array([.29, -.83, 1.07, .5])
    g = grid_sum(ns, phi)
    assert abs(grid_sum(ns, -phi)-g) < 1e-9
    for i in range(4):
        shift = np.eye(4)[i]*2*np.pi
        assert abs(grid_sum(ns, phi+shift)-g) < 1e-9
    n = (3,)*4
    f0 = grid_sum(n, np.zeros(4))
    def second(h):
        s = np.array([6*h, 0, 0, 0]) # phi_0 = 2 n_0 theta
        return (grid_sum(n,s)+grid_sum(n,-s)-2*f0)/h**2
    extrapolated = (4*second(.0075)-second(.015))/3
    expected = -163476895464581247869910535657/12868734285624906066606228000
    assert abs(extrapolated-expected) < 2e-5
    print("Numerical harmonic curvature (extrapolated / #75 exact):",
          extrapolated, expected)
    print("Numerical parity and four separate twist periodicities: passed")


if __name__ == "__main__":
    exact_alias_test()
    checks()
