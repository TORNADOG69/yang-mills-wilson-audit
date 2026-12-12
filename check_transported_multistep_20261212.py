"""Checks for the transported multistep estimates, using NumPy only.

All event sizes are deterministic. No Wilson-law sampling or gap inference.
Matrices use component-major order on one-forms. SO(3) matrices represent
adjoint SU(2) transport. Rotations carry endpoint values back to the start.
"""
from itertools import product
import numpy as np

E = np.eye(3)
rng = np.random.default_rng(1226)


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-11, atol=2e-11)


def bounded(x, upper):
    if x > upper + 5e-11:
        raise AssertionError((x, upper))


def op(x):
    return np.linalg.norm(x, 2)


def rot(t, axis=(0., 0., 1.)):
    x, y, z = axis / np.linalg.norm(axis)
    k = np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])
    return E + np.sin(t)*k + (1.-np.cos(t))*(k@k)


def random_rot(t):
    return rot(rng.uniform(-t, t), rng.normal(size=3))


def walk(u, start, runs):
    n = len(u)
    p, t = list(start), E
    for mu, length in runs:
        for _ in range(length):
            t = t @ u[tuple(p)+(mu,)]
            p[mu] = (p[mu]+1) % n
    return tuple(p), t


def coarse(u, h):
    n = len(u)//h
    v = np.empty((n, n, 2, 3, 3))
    for x, y, mu in product(range(n), range(n), range(2)):
        v[x, y, mu] = walk(u, (h*x, h*y), [(mu, h)])[1]
    return v


def curvature(u, h=1):
    worst = 0.
    for x in product(range(len(u)), repeat=2):
        p = walk(u, x, [(0, h), (1, h)])[1]
        q = walk(u, x, [(1, h), (0, h)])[1]
        worst = max(worst, op(p-q))
    return worst


def site(n, x):
    i = 3*(x[0]*n+x[1])
    return slice(i, i+3)


def average(u, h, mu, digits=False):
    n, m = len(u), len(u)//h
    out = np.zeros((3*m*m, 3*n*n))
    for x, y in product(range(m), repeat=2):
        for a, b, j in product(range(h), repeat=3):
            runs = [(0, a), (1, b), (mu, j)]
            if digits:
                assert h & (h-1) == 0
                runs = [(nu, size & (1 << i))
                        for i in reversed(range(h.bit_length()-1))
                        for nu, size in runs]
            p, t = walk(u, (h*x, h*y), runs)
            out[site(m, (x, y)), site(n, p)] += t/h**2
    return out


def kinetic(u):
    n = len(u)
    d = []
    for mu in range(2):
        a = -np.eye(3*n*n)
        for x in product(range(n), repeat=2):
            p, t = walk(u, x, [(mu, 1)])
            a[site(n, x), site(n, p)] += t
        d.append(a)
    curl = np.hstack([-d[1], d[0]])
    grad = np.vstack(d)
    lap = d[0].T @ d[0] + d[1].T @ d[1]
    hodge = curl.T @ curl + grad @ grad.T
    bounded(op(hodge-np.kron(np.eye(2), lap)), curvature(u))
    return hodge


def floor(h, eps, alpha=1., d=2):
    c = 4*np.sin(np.pi/(2*h))**2
    s = min(1., (h*h+2)/(3*h*h)+4/(c*h*h))
    lam = min(c, alpha*s)
    a = (d-1)*(d+2)
    k = (h-1)*np.sqrt(sum(j*j for j in range(d))+lam/s*a*a*(h-1)**2)
    return max(np.sqrt(lam)-k*eps, 0.)**2 - (d-1)*eps


def assembled(u):
    v = coarse(u, 2)
    eps = curvature(u)
    q, errors = [], []
    for mu in (0, 1):
        matrix = average(v, 2, mu) @ average(u, 2, mu)
        close(matrix, average(u, 4, mu, digits=True))
        direct = average(u, 4, mu)
        error = op(matrix-direct)
        bounded(error, 2*9*eps)
        bounded(error, 6*eps)
        bounded(op(matrix), 1.)
        errors.append(error)
        q.append(matrix)
    h = kinetic(u)
    side = h.shape[0]//2
    for mu, a in enumerate(q):
        sl = slice(mu*side, (mu+1)*side)
        h[sl, sl] += a.T@a
    eigen = np.linalg.eigvalsh(h)
    low = floor(4, eps)
    bounded(low, eigen[0])
    return eigen, max(errors), eps, low


def two_steps():
    n = 8
    for scale in (0., 1.e-4, .003, .3):
        u = np.empty((n, n, 2, 3, 3))
        for x in product(range(n), range(n), range(2)):
            u[x] = random_rot(scale)
        gauge = np.array([[random_rot(3.) for _ in range(n)] for _ in range(n)])
        hidden = u.copy()
        for mu in range(2):
            end = np.roll(gauge, -1, axis=mu)
            hidden[:, :, mu] = gauge @ u[:, :, mu] @ end.swapaxes(-1, -2)
        spectrum, err, eps, low = assembled(u)
        new, err2, eps2, _ = assembled(hidden)
        close(new, spectrum)
        close([err2, eps2], [err, eps])
        print(f"d=2 N=8 L=2 k=2 eps={eps:.6g} norm error={err:.6g} "
              f"floor={spectrum[0]:.7g} lower bound={low:.7g}")


def line():
    for h in (2, 3, 4, 8, 16):
        c = 4*np.sin(np.pi/(2*h))**2
        s = min(1., (h*h+2)/(3*h*h)+4/(c*h*h))
        for phase in np.linspace(-np.pi, np.pi, 151):
            p = (phase+2*np.pi*np.arange(h))/h
            g = np.exp(1j*np.outer(p, np.arange(h))).mean(axis=1)
            row = g**2
            close(np.vdot(row, row), 1-2*(h*h-1)/(3*h*h)*np.sin(phase/2)**2)
            mat = np.diag(4*np.sin(p/2)**2)+(c/s)*np.outer(row.conj(), row)
            bounded(c, np.linalg.eigvalsh(mat)[0])
    assert floor(2, .03, d=4) > 0.


def flux_rows():
    for h in (4, 8, 16, 32):
        n = 8*h
        for alternating in (False, True):
            b = 1/(2*h) if alternating else 4*np.pi/n**2
            eps = 2*np.sin(b/2)
            u = np.tile(E, (n, n, 2, 1, 1))
            phi = b*(np.arange(n) % 2 if alternating else np.arange(n))
            for t in range(n):
                u[t, :, 1] = rot(phi[t])
                if not alternating:
                    u[-1, t, 0] = rot(-b*n*t)
            for x, y in [(0, 0), (0, 1), (n-1, 0), (1, n-1), (n-1, n-1)]:
                p = walk(u, (x, y), [(0, 1), (1, 1)])[1]
                q = walk(u, (x, y), [(1, 1), (0, 1)])[1]
                close(op(p-q), eps)
            # Evaluate just the corner row on the stated normalized test.
            total = 0j
            for x, y, j in product(range(h), repeat=3):
                z = 0
                angle = 0.
                for i in reversed(range(h.bit_length()-1)):
                    bit = 1 << i
                    z += x & bit
                    angle += phi[z]*((y & bit)+(j & bit))
                total += 1-np.exp(1j*(angle-phi[x]*(y+j)))
            row = abs(total)/(h**2*np.sqrt(h*(2*h-1)))
            scale = eps*(h if alternating else h*h)
            bounded(1/((8 if alternating else 32)*np.sqrt(2)), row/scale)
            print(f"H={h}, alternating={alternating}, normalized row={row/scale:.6g}")


if __name__ == "__main__":
    line()
    two_steps()
    flux_rows()
    print("All finite checks passed.")
