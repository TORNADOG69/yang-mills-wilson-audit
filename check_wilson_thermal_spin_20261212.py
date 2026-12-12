"""Checks for Wilson thermal spin cutoff and low-spin obstruction notes.
Run with Python 3 and NumPy. No numerical estimate of the physical gap.
"""
from itertools import product
import numpy as np

rng = np.random.default_rng(9179)


def check_faces(L):
    sites = list(product(*(range(l) for l in L)))
    links = {(x, j) for x in sites for j in range(3)}

    def step(x, j, sign):
        y = list(x)
        y[j] = (y[j]+sign) % L[j]
        return tuple(y)

    def square(x, i, j):
        assert i != j
        return frozenset([(x, i), (x, j), (step(x, i, 1), j), (step(x, j, 1), i)])

    pairs = []

    def add(x, j, i):
        pairs.append(((x, j), square(step(x, i, -1), i, j)))

    for x in sites:
        if x[0] == 0 and x[1] > 0 and x[2] < L[2]-1:
            add(x, 2, 1)
    for x in sites:
        for j in (1, 2):
            if x[0] > 0 and x[j] < L[j]-1:
                add(x, j, 0)
    for j in range(3):
        for x in sites:
            if x[j] == L[j]-1:
                preds = [i for i in range(3) if i != j and x[i] > 0]
                if preds:
                    add(x, j, preds[0])
    chosen = {link for link, p in pairs}
    assert len({p for link, p in pairs}) == len(chosen) == len(pairs) == 2*len(sites)-2
    for link, p in pairs:
        assert p <= links and len(p) == 4 and p & chosen == {link}
        chosen.remove(link)
    assert not chosen
    print("triangular order", L, len(pairs))


def convolution():
    angle = np.arange(1, 2048)*np.pi/2048
    w = 2/2048*np.sin(angle)**2
    j = np.arange(1, 101)
    chars = np.sin(angle[:, None]*j)/np.sin(angle)[:, None]
    for r in [1, 2, 3, 16, 31, 48]:
        l = (r+1)//2
        k = (chars[:, :l]@j[:l])**2 / (j[:l]@j[:l])
        multipliers = ((w*k)@chars)/j
        assert abs(multipliers[0]-1) < 1e-12
        assert multipliers.min() > -1e-12 and multipliers.max() < 1+1e-12
        assert abs(multipliers[r:]).max() < 1e-12
        assert k[angle <= .3/r].min() > .01*r**3
    print("squared character kernel checked")


sigma = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
eye = np.eye(2)


def random_axis():
    v = rng.normal(size=3)
    return np.einsum("i,ijk->jk", v/np.linalg.norm(v), sigma)


def check_rotations():
    for _ in range(500):
        t = rng.uniform(0, .5, size=4)
        u, b, c = eye, eye, eye
        for i, h in enumerate(t):
            p = random_axis()
            s = rng.uniform(0, np.pi)
            g = np.cos(s)*eye+1j*np.sin(s)*random_axis()
            f = (np.cosh(h)*eye+np.sinh(h)*p)@g
            r = (np.cos(h)*eye+1j*np.sin(h)*p)@g
            if i >= 2:
                g, f, r = map(np.linalg.inv, (g, f, r))
            u, b, c = u@g, b@f, c@r
        assert abs(np.trace(b-u).real/2) <= np.cosh(t.sum())-1+1e-11
        assert abs(np.trace(c).imag) < 1e-11
    for beta in [.05, 1., 10., 1000.]:
        for m in (1, 2, 6, 25, 131):
            t = np.arcsinh(m/(8*beta))/4
            rate = t*m-2*beta*(np.cosh(4*t)-1)
            assert rate >= min(m*m/(128*beta), m/8)-1e-12
            avg = np.logaddexp.reduce(2*t*np.arange(-m, m+1, 2))-np.log(m+1)
            assert avg >= m*t-np.log(4)
    print("oppositely oriented links and averaged magnetic weights checked")


def periodic():
    # Finite noncommuting operators check only the norm-to-trace deduction.
    def hermitian(n):
        x = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
        y = x+x.T.conj()
        return y/np.linalg.norm(y, ord=2)

    def trace_word(T, slots):
        a = np.eye(len(T))
        for f in slots:
            a = a@T@f
        return a.trace()/np.linalg.matrix_power(T, len(slots)).trace()

    for n in (3, 5, 8):
        k = 9
        keep = 6
        z = np.diag([1.]*keep+[.006]*(k-keep))
        x = hermitian(k)
        T = z@x@x@z
        T /= np.linalg.eigvalsh(T)[-1]
        F = [np.eye(k) for _ in range(n)]
        F[0], F[n//2] = hermitian(k), hermitian(k)
        C = T[:keep, :keep]
        tail = T[keep:, keep:]
        def power_trace(y):
            return np.linalg.matrix_power(y, n).trace().real
        delta = (power_trace(tail)/power_trace(T))**(1/n)
        relative = 1-power_trace(C)/power_trace(T)
        assert -1e-12 <= relative <= n*delta+1e-12
        p = np.linalg.matrix_power(T, n)[:keep, :keep].trace().real/power_trace(T)
        q = (power_trace(C)/power_trace(T))**(1/n)
        assert p <= q+1e-12
        def connected(y):
            s = [f[:len(y), :len(y)] for f in F]
            empty = [np.eye(len(y))]*n
            return (trace_word(y, s)-trace_word(y, s[:1]+empty[1:])*
                    trace_word(y, empty[:1]+s[1:]))
        error = abs(connected(T)-connected(C))
        assert error <= 6*n*delta+8*np.sqrt(delta)
        ev = np.linalg.eigvalsh(T)[::-1]
        ec = np.pad(np.linalg.eigvalsh(C)[::-1], (0, k-keep))
        assert abs(ev-ec/ec[0]).max() <= np.linalg.eigvalsh(tail)[-1]+1e-12
        print("time steps %d, partition loss %.4g, connected error %.4g"
              % (n, relative, error))


if __name__ == "__main__":
    for box in [(3, 3, 3), (3, 4, 5), (6, 7, 9), (8, 8, 8)]:
        check_faces(box)
    convolution()
    check_rotations()
    periodic()
