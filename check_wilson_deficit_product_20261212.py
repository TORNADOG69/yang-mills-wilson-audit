"""Finite checks for the Wilson deficit product and slab-operator notes.
Run python check_wilson_deficit_product_20261212.py with NumPy and SciPy.

The SU(2) examples are exact formulas evaluated numerically. The matrix
example uses the finite quaternion subgroup and is only an algebra check.
"""
import numpy as np
from scipy.special import ive, roots_jacobi
from scipy.linalg import eigvalsh, svdvals
from functools import reduce
from operator import matmul

rng = np.random.default_rng(9179)


def z(b):
    return 2*ive(1, b)/b


def single_link():
    # Haar quadrature, independent of Bessel functions.
    x, w = roots_jacobi(320, .5, .5)
    w /= w.sum()
    for beta in [.01, .7, 4, 40, 400]:
        b = beta*np.array([.01, .2, .4, .9, 1])
        integ = w*np.exp(-b[:, None]*(1-x))
        np.testing.assert_allclose(integ.sum(1), z(b), rtol=2e-11)
        assert np.all(z(b)/z(beta) <= (beta/b)**1.5+1e-12)
        theta = np.arccos(x)
        n = np.arange(1, 18)
        chi = np.sin(theta[:, None]*n)/np.sin(theta[:, None])/n
        vals = (integ @ chi)/z(b)[:, None]
        np.testing.assert_allclose(vals, ive(n, b[:, None])/ive(1, b[:, None]),
                                   atol=2e-11)
        assert np.min(np.diff(vals, axis=0)) > -2e-11
    print("SU(2) Haar quadrature and normalized multiplier checks passed")


def staple():
    # Integrate a common link aligned along the staple sum.
    x, w = roots_jacobi(320, .5, .5)
    w /= w.sum()
    peak = 0.
    for beta in (1., 4., 16., 64., 256.):
        h = np.linspace(0., 6., 6001)
        a = 6-h
        D = (36-a*a)/2
        Y = beta*h
        b = beta*a
        Z = np.ones_like(b)
        Z[:-1] = z(b[:-1])
        r = -Y*h/12 + np.log(Z/z(6*beta))
        pick = np.r_[0, 1, 100, 2000, 5999, 6000]
        quad = np.exp(-b[pick, None]*(1-x)) @ w
        log_exact = -Y[pick]+np.log(quad/z(6*beta))
        np.testing.assert_allclose(log_exact+beta*D[pick]/6, r[pick], atol=2e-10)
        # Evaluate the increment with its compensating weight before exponentiation.
        weighted = beta*abs(np.exp(-r-.75*Y)-np.exp(-.75*Y))
        peak = max(peak, weighted.max(), (beta*r).max())
    print("sample maximum over scaled positive r and weighted increment", peak)
    assert 0 < peak < 5  # numerical regression threshold only


def matrix_check():
    # Q8 with two spatial loops at one site, projected to invariance
    # under simultaneous conjugation. A finite noncommuting analogue.
    group = np.vstack([np.eye(4), -np.eye(4)])
    x, y = np.repeat(group, 8, axis=0), np.tile(group, (8, 1))
    spatial = 2*np.sum(np.cross(x[:, 1:], y[:, 1:])**2, axis=1)
    ex, ey = 1-x@x.T, 1-y@y.T
    projector = np.zeros_like(ex)
    for signs in ([1, 1, 1, 1], [1, 1, -1, -1],
                  [1, -1, 1, -1], [1, -1, -1, 1]):
        projector += (((x*signs)@x.T+(y*signs)@y.T) == 2)/4
    np.testing.assert_allclose(projector@projector, projector)
    vals, vec = np.linalg.eigh(projector)
    basis = vec[:, vals > .5]
    assert basis.shape[1] == 28
    beta = 1.8

    def conv(a, b):
        return (basis.T @ np.exp(-a*ex-b*ey) @ basis)/64

    def half(b):
        return (basis.T * np.exp(-.5*b*spatial)) @ basis

    def scalar(b):
        return (1+6*np.exp(-b)+np.exp(-2*b))/8

    K, M = conv(beta, beta), half(beta)
    A = M@K@M
    assert np.linalg.norm(K@M-M@K) > 1e-4
    kappa = eigvalsh(A)[-1]
    T = A/kappa
    n = 5
    base = np.trace(np.linalg.matrix_power(A, n))
    for _ in range(25):
        b = beta*rng.random((n, 3))
        hs = [half(t) for t in b[:, 2]]
        ks = [conv(a, c) for a, c in b[:, :2]]
        rs = np.prod(scalar(b[:, :2])/scalar(beta), axis=1)
        factors, costs = [], []
        for j, k in enumerate(ks):
            assert eigvalsh(rs[j]*K-k)[0] >= -1e-12
            factors.append(hs[j]@k@hs[(j+1) % n])
            costs.append(np.trace(np.linalg.matrix_power(hs[j]@K@hs[j], n))/base)
        ratio = np.trace(reduce(matmul, factors))/base
        rhs = rs.prod()*np.prod(costs)**(1/n)
        assert 1 <= ratio <= rhs+1e-10
        # A non-self-adjoint slab with an interior spatial insertion.
        B = M@ks[0]@hs[1]@hs[1]@ks[1]@M/kappa**2
        assert np.linalg.norm(B-B.T) > 1e-9
        for m in (1, 3, 7):
            tr = np.trace(np.linalg.matrix_power(B.T@B, m))
            direct = np.trace(reduce(matmul, [M@ks[j]@hs[1]@hs[1]@ks[1-j]@M
                                               for j in [1, 0]*m]))/kappa**(4*m)
            np.testing.assert_allclose(tr, direct, rtol=1e-11)
            assert svdvals(B)[0] <= tr**(1/(2*m))+1e-10
        # Buffered multiplication at a single time, with no time faces.
        f = (basis.T * np.exp((beta-b[0, 2])*spatial)) @ basis
        ev, u = np.linalg.eigh(T)
        root = (u*np.sqrt(ev.clip(0)))@u.T
        for m in (2, 5):
            np.testing.assert_allclose(np.trace(np.linalg.matrix_power(root@f@root, 2*m)),
                                       np.trace(np.linalg.matrix_power(f@T, 2*m)), rtol=1e-11)
    print("Q8 projected rank 28, time-slice Hölder and replica identities passed")


if __name__ == "__main__":
    single_link()
    staple()
    matrix_check()
