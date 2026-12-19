"""Flat Wilson comb, December 19. Run with Python 3 and NumPy.

Independent finite identity checks for Fiber-Comb-Relative-Shift and
Fiber-Unit-Weight-Obstruction. No numerical supremum is used in the proofs.
"""
from itertools import product
import numpy as np

I = np.eye(4, dtype=int)
BITS = np.array(list(product((0, 1), repeat=4)))
rng = np.random.default_rng(18219)


def close(a, b, tol=3e-10):
    np.testing.assert_allclose(a, b, rtol=tol, atol=tol)


def paths():
    # Average actual oriented paths before forming Fourier symbols.
    out = {}
    for m in range(4):
        for r in BITS:
            x = np.zeros(4, dtype=int)
            for j, sign in ([(j, 1) for j in range(4) if r[j]]
                            + [(m, 1), (m, 1)]
                            + [(j, -1) for j in reversed(range(4)) if r[j]]):
                if sign < 0:
                    x -= I[j]
                key = m, j, tuple(x)
                out[key] = out.get(key, 0) + sign / 16
                if sign > 0:
                    x += I[j]
            close(x, 2 * I[m])
    return [(m, j, np.array(x), a) for (m, j, x), a in out.items() if a]


TERMS = paths()


def beta(p):
    mat = np.zeros((4, 4), complex)
    for m, j, x, a in TERMS:
        mat[m, j] += a * np.exp(1j * (p @ x))
    return mat


def g(p):
    return np.expm1(1j * p)


def test_product():
    for n in range(1, 9):
        for s in (-1, 0, 0.27):
            q = rng.uniform(-np.pi, np.pi, 4) + 1j * s * I[n % 4] / 2**n
            M = np.eye(4)
            A = np.eye(4)
            row = np.zeros(4, complex)
            for j in range(n):
                p = 2**j * q
                e = (1 + np.exp(1j * p)) / 2
                h = np.cumprod(np.r_[1, e[:-1]]) / 2
                row += h @ A
                A = np.diag(2 * e.prod() * e) @ A
                M = beta(p) @ M
                close(M, A - np.outer(g(2 * p), row))
                close(M @ g(q), g(2 * p))
    print("complex product, paths and gradient transport OK")


def test_siblings():
    for P in [np.zeros(4), np.full(4, np.pi), 0.001 * I[0],
              *rng.uniform(-np.pi, np.pi, (60, 4))]:
        p = P / 2 + np.pi * BITS
        b = np.array([beta(x) for x in p])
        u = rng.normal(size=(16, 4)) + 1j * rng.normal(size=(16, 4))
        Y = (b @ u[..., None]).sum(axis=0).ravel() / 4
        a = g(p)
        t2 = np.sum(abs(a)**2, axis=1)
        div = (a.conj() * u).sum(axis=1)
        r = div - div.mean()
        psi = np.divide(div, t2, out=np.zeros(16, complex), where=t2 > 0)
        v = u - a * psi[:, None]
        curl = np.outer(g(P), Y)
        assert np.linalg.norm(curl - curl.T)**2 / 2 <= (
            np.sum(t2[:, None] * abs(v)**2) + 1e-11)
        if not np.any(P):
            close((r[1:] - r[0]) / t2[1:], psi[1:])
            close(Y, u[0] / 2)
            continue
        c = (1 / t2).sum()
        H = 1 / (c * t2)
        tP2 = np.linalg.norm(g(P))**2
        assert c * tP2 >= 4 - 1e-12
        B = np.vdot(g(P), (b @ v[..., None]).sum(axis=0).ravel() / 4) / tP2
        root = np.vdot(g(P), Y) / tP2
        f = (r - H @ r) / t2
        # Avoid subtractive loss in the smallest slot.
        f[0] = -f[1:].sum()
        close(psi, 4 * H * (root - B) + f)
    print("sibling reconstruction and curl monotonicity OK")


def test_constant():
    for n in (1, 4, 16, 50):
        for s in (0.02, 0.8):
            sides = []
            for z in (-s, s):
                y = 2.**n * I[0].astype(complex)
                stack = []
                for j in range(n):
                    p = 1j * z * I[0] / 2**(n-j)
                    slot = np.zeros(16, complex)
                    slot[0] = g(-p) @ y
                    stack.extend(slot - slot.mean())
                    y = beta(p) @ y / 4
                sides.append(np.r_[stack, 4*y])
            diag = np.vdot(*sides) / 16 - 1

            def avg(j, z):
                return np.expm1(-z * 2.**(j-n)) / (2**j * np.expm1(-z / 2**n))

            def entry(j, z):
                return 2**(n-j) * np.expm1(z * 2.**(j-n)) * avg(j, z)

            predicted = avg(n, s)*avg(n, -s) - 1 + (15/256)*sum(
                entry(j, s)*entry(j, -s) for j in range(n))
            close(diag, predicted)
            assert diag.real <= np.expm1(s) - 15*n*s*s/256 + 1e-10
    print("unit-weight analytic continuation OK")


def block(field, shift):
    # Real-space paths, antiperiodic in the second coordinate only.
    L = len(field)
    out = np.zeros((L//2,)*4 + (4,))
    for m, j, x, a in TERMS:
        idx = [np.arange(0, L, 2) + t for t in x]
        sign = 1 - 2 * ((idx[1] // L) % 2)
        term = field[..., j][np.ix_(*(v % L for v in idx))]
        out[..., m] += a * np.exp(-shift*x[0]) * sign[None, :, None, None] * term
    return out


def translate(x, j, step):
    y = np.roll(x, -step, axis=j)
    if j == 1:
        y[:, -1 if step == 1 else 0] *= -1
    return y


def shape(x):
    def ramp(t):
        t = np.clip(t, 0., 1.)
        return t**3 * (10 + t*(-15 + 6*t))
    # C^2 cutoff suffices for the second difference bound.
    return ramp(8*x - 1) * ramp(5 - 2*x)


def tooth_sum(n):
    # Separable evaluation of the positive sum, O(n^2 2^n).
    total = 0.
    for j in range(n):
        M = 2**j
        idx = np.arange(1, 2*M)
        weights = np.minimum(idx, 2*M-idx) / M**2
        for i in range(2, n-2):
            other = shape(np.arange(M)/2**i).mean()
            first = weights @ shape(idx/2**i)
            total += 2.**(j-i)*first*other**3
    return total


def test_bumps():
    n = 5
    L = 2**n
    chi = np.zeros((L,)*4)
    for i in range(2, n-2):
        f = shape(np.arange(L)/2**i)
        chi += 2**(n-i) * np.einsum("i,j,k,l->ijkl", f, f, f, f)
    u = np.stack([translate(chi, j, 1) - chi for j in range(4)], axis=-1)
    y = u
    energy = 0.
    for j in range(n):
        div = sum(translate(y[..., a], a, -1) - y[..., a] for a in range(4))
        div[::2, ::2, ::2, ::2] = 0
        energy += (0.25**(n-1-j)) * (div**2).sum()
        y = block(y, 0)
        chi = chi[::2, ::2, ::2, ::2]
        close(y, np.stack([translate(chi, a, 1)-chi for a in range(4)], axis=-1))
    close(y, 0.)
    assert energy > 0

    def end(z):
        y = u
        for j in range(n):
            y = block(y, z * 2.**(j-n))
        return y.ravel()[1]

    eps = 1e-4
    slope = (end(eps)-end(-eps))/(2*eps)
    close(slope, tooth_sum(n), 2e-8)
    print("critical endpoint, site energy and slope", energy, slope)
    for n in (5, 8, 12, 16):
        value = tooth_sum(n)
        assert value >= (n-4)/4**5
        print("n, positive sum, sum per bump", n, value, value/(n-4))


if __name__ == "__main__":
    test_product()
    test_siblings()
    test_constant()
    test_bumps()
