"""Finite identity checks for Fiber-Curved-Wilson-Hessian-2026-12-19.md.

Run with NumPy. Uses the 2 by 2 realization of unit quaternions. The
numerical sizes are examples only, with no claim on the theorem's constants.
"""
from itertools import product, combinations
import numpy as np

rng = np.random.default_rng(219221)
I = np.eye(2, dtype=complex)
E = np.eye(4, dtype=int)
SIG = 1j * np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
HALF = (slice(None, None, 2),)*4


def adj(a):
    return a.conj().swapaxes(-2, -1)


def dot(a, b):
    return (a.conj()*b).real.sum(axis=(-2, -1))/2


def sq(a):
    return dot(a, a).sum()


def alg(shape, scale):
    return np.einsum("...k,kij->...ij", rng.normal(size=(*shape, 3))*scale, SIG)


def exp(x):
    a = np.sqrt(dot(x, x))[..., None, None]
    return np.cos(a)*I + np.sinc(a/np.pi)*x


def shifted(a, s):
    return np.roll(a, tuple(-s), (0, 1, 2, 3))


def path(U, X, steps, block=False):
    # Exact ordered product with first and second derivative along exp(tX)U.
    x = np.zeros(4, int)
    p, d, h = I, 0*I, 0*I
    for j, sign in steps:
        if sign < 0:
            x -= E[j]
        a = shifted(U[..., j, :, :], x)
        v = shifted(X[..., j, :, :], x)
        if block:
            a, v = a[HALF], v[HALF]
        b = v @ a
        c = v @ b
        if sign < 0:
            a, b, c = adj(a), adj(b), adj(c)
        else:
            x += E[j]
        p, d, h = p@a, d@a + p@b, h@a + 2*d@b + p@c
    return p, d, h


def comb(U, X):
    fields, tangents = [], []
    for j in range(4):
        m, dm = I*0, I*0
        for bits in product((0, 1), repeat=4):
            head = [(r, 1) for r in range(4) if bits[r]]
            steps = head + [(j, 1)]*2 + [(r, -1) for r, _ in reversed(head)]
            p, d, _ = path(U, X, steps, True)
            m, dm = m+p/16, dm+d/16
        length = np.sqrt(dot(m, m))[..., None, None]
        assert length.min() > 0.8
        V = m/length
        dV = (dm - V*dot(V, dm)[..., None, None])/length
        fields.append(V)
        tangents.append(dV @ adj(V))
    return np.stack(fields, axis=4), np.stack(tangents, axis=4)


def divergence(U, X):
    r = -X.sum(axis=4)
    for j in range(4):
        a, b = U[..., j, :, :], X[..., j, :, :]
        r += shifted(adj(a) @ b @ a, -E[j])
    r[HALF] = 0
    return r


def parts(U, X):
    action = slope = gram = remainder = 0.
    for i, j in combinations(range(4), 2):
        p, d, h = path(U, X, [(i, 1), (j, 1), (i, -1), (j, -1)])
        action += sq(p-I)/2
        slope += dot(p-I, d).sum()
        gram += sq(d)
        remainder += dot(p-I, h).sum()
        np.testing.assert_allclose(sq(d)+dot(p-I, h).sum(), -dot(I, h).sum(),
                                   atol=1e-11)
    return action, slope, gram, remainder


def hierarchy(U, X, n):
    out = []
    for j in range(n):
        out.append(0.7**(n-1-j)*sq(divergence(U, X)))
        U, X = comb(U, X)
        np.testing.assert_allclose(X+adj(X), 0, atol=1e-12)
    return np.array(out+[16*sq(X)]), U, X


def gauge(U, X, G):
    H = np.stack([shifted(G, e) for e in E], axis=4)
    G = G[..., None, :, :]
    return G@U@adj(H), G@X@adj(G)


def main():
    n = 2
    shape = (2**n,)*4
    for scale in (0., 0.01/4**n, 0.4/4**n):
        U = exp(alg(shape+(4,), scale))
        X = alg(shape+(4,), 0.12)
        a, slope, gram, rem = parts(U, X)
        rows, V, Y = hierarchy(U, X, n)
        G = exp(alg(shape, 1.4))
        Ua, Xa = gauge(U, X, G)
        np.testing.assert_allclose(parts(Ua, Xa), (a, slope, gram, rem), atol=1e-11)
        rows_a, Va, Ya = hierarchy(Ua, Xa, n)
        np.testing.assert_allclose(rows_a, rows, atol=1e-11)
        Vg, Yg = gauge(V, Y, G[HALF][HALF])
        np.testing.assert_allclose(Va, Vg, atol=1e-12)
        np.testing.assert_allclose(Ya, Yg, atol=1e-12)

        def evaluate(t):
            W = exp(t*X)@U
            # Evaluate only the nonlinear map, with zero tangent supplied.
            Z = np.zeros_like(X)
            return parts(W, Z)[0], hierarchy(W, Z, n)[1]

        h = 0.0005
        ap, vp = evaluate(h)
        am, vm = evaluate(-h)
        np.testing.assert_allclose((ap-am)/(2*h), slope, atol=2e-7)
        np.testing.assert_allclose((ap-2*a+am)/h**2, gram+rem, rtol=2e-7)
        err = np.max(abs((vp-vm)/(2*h) - Y@V))
        assert err < 2e-7
        print("scale, Gram, remainder, soft Hessian, tangent error",
              scale, gram, rem, gram+rem+rows.sum(), err)


if __name__ == "__main__":
    main()
