"""Short Wilson slab calculations. Requires Python 3 and NumPy.
The orbit test is a finite positive matrix control, not a Wilson simulation.
"""
from itertools import product
from fractions import Fraction as Q
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def temporal():
    cases = 0
    for T in (7, 12, 25, 48):
        w = np.arange(T)*2*np.pi/T
        for lam in (.001, .125, 1., 3., 8., 12.):
            a = np.arccosh(1+lam/2)
            inverse = np.fft.ifft(1/(lam+4*np.sin(w/2)**2))
            for j in range(T):
                value = ((np.exp(-a*j)+np.exp(-a*(T-j))) /
                         (2*np.sinh(a)*(-np.expm1(-a*T))))
                assert abs(value-inverse[j]) < 1.e-9
                cases += 1
    print(cases, "temporal identities (numerical)")


def magnetic(k):
    L, T = 12*k, 9*k
    m = np.arange(L)
    x = (m+L//2) % L-L//2
    p = 2*np.pi*m/L
    d = np.exp(1j*p)-1
    dels = [d[:, None, None], d[None, :, None], d[None, None, :]]
    lam = sum(abs(y)**2 for y in dels)
    a = np.arccosh(1+lam/2)
    a[0, 0, 0] = 1  # zeroed below
    ws = []
    for i in (0, 1):
        tent = [np.maximum(0, 2*k-abs(2*x+int(j in (i, 2)))) for j in range(3)]
        assert all(int(u.sum()) == 2*k*k for u in tent)
        f, g, h = tent
        w = f[:, None, None]*g[None, :, None]*h[None, None, :]/(8*k**4)
        assert abs(w.sum()-k**2) < 1.e-10
        assert (w*w).sum() <= 8*k
        assert sum(((np.roll(w, 1, j)-w)**2).sum() for j in range(3)) <= 36/k
        ws.append(np.fft.fftn(w))
    data = []
    for t in (0, k):
        prop = ((np.exp(-a*t)+np.exp(-a*(T-t))) /
                (2*np.sinh(a)*(-np.expm1(-a*T))))
        prop[0, 0, 0] = 0
        # Two spatial curls d_i A_3 - d_3 A_i in common Feynman gauge.
        cov = np.array([[np.mean(ws[i].conj()*ws[j]*prop*
                       (dels[i]*dels[j].conj()+int(i == j)*abs(dels[2])**2))
                         for j in (0, 1)] for i in (0, 1)])
        assert abs(cov[0, 1])+abs(cov[1, 0]) < 1.e-12
        assert abs(cov[0, 0]-cov[1, 1]) < 1.e-12
        data.append(float(cov[0, 0].real))
    assert data[0] > data[1] > 0
    print("k, variance, cross, first chaos-pair lower bound (numerical)",
          k, *data, (data[1]/(1+data[0])**5)**2)


def orbit():
    # Three orbits for the spatial center (Z/2)^3.
    # Start with a symmetric strictly positive, positive definite matrix
    # commuting with every simultaneous center translation.
    rng = np.random.default_rng(217)
    n, g = 3, 8
    raw = rng.integers(1, 6, (n, n, g))
    N = n*g
    a = np.array([[int(raw[i//g, j//g, (i ^ j) % g])
                   for j in range(N)] for i in range(N)], dtype=object)
    a = a @ a.T + np.eye(N, dtype=object)
    c = np.kron(np.eye(n, dtype=object), np.ones((g, g), dtype=object))
    assert np.array_equal(c@a, a@c)
    assert np.array_equal(c@c, g*c)
    cases = 0
    for k, T in [(1, 3), (1, 5), (2, 7), (3, 12)]:
        s = np.linalg.matrix_power(a, k)
        l = np.linalg.matrix_power(a, T-2*k)
        full = np.linalg.matrix_power(a, T)
        assert np.trace(full) <= np.trace(full@c) <= g*np.trace(full)
        assert all(full[i, i] <= (full@c)[i, i] <= g*full[i, i] for i in range(N))
        b = (s@c)[::g, ::g]
        tail = (l@c)[::g, ::g]
        assert np.trace(b@b@tail)*g == np.trace(full@c)
        cuts = list(product(range(n), repeat=3))
        def triple(x, y, z):
            return b[x, y]*b[y, z]*tail[z, x]
        lc = l@c
        for x, y, z in cuts:
            lifted = sum(s[i, j]*s[j, r]*lc[r, i]
                         for i, j, r in product(*(range(g*v, g*v+g) for v in (x, y, z))))
            assert lifted == g*triple(x, y, z)
        bound = max(Q(b[x, y]*b[u, v], b[x, v]*b[u, y])
                    for x, y, u, v in product(range(n), repeat=4))
        for (x, y, z), (u, v, w) in product(cuts, repeat=2):
            assert triple(x, y, z)*triple(u, v, w) <= (
                bound**2 * triple(x, v, z)*triple(u, y, w))
            cases += 1
    print(cases, "exact replica swaps")


if __name__ == "__main__":
    temporal()
    for stride in [1, 2, 3, 4, 6]:
        magnetic(stride)
    orbit()
