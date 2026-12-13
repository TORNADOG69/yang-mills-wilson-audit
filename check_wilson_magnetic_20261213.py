"""Finite checks of the SU(2) magnetic comparison. Requires NumPy.

Independent quaternion energy variation, plane determinant, exact walk
area moments and differentiated normalized averages. The slopes use the
charged determinant before the final coarse constraint is imposed.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from fractions import Fraction
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(9179)
axes = range(4)


def area_test():
    for m, n in ((2, 2), (4, 2), (4, 4), (6, 4)):
        total = count = 0
        for horizontal in combinations(range(m+n), m):
            vertical = sorted(set(range(m+n))-set(horizontal))
            for right in combinations(horizontal, m//2):
                for up in combinations(vertical, n//2):
                    x = area = 0
                    for j in range(m+n):
                        if j in horizontal:
                            x += 1 if j in right else -1
                        else:
                            area += x if j in up else -x
                    total += area**2
                    count += 1
        assert Fraction(total, count) == Fraction(m*n, 12)


def field(L, H, b):
    x, y = np.indices((L, L))
    return np.exp(1j*np.stack([np.where(x == L-1, -L*b*y, 0.) + b*(H-1)/2,
                               b*x-b*(H-1)/2]))


def plane(L, H):
    b = 2*np.pi/L**2
    base = field(L, H, b)
    I = np.eye(L*L, dtype=complex)
    loc = np.arange(L*L).reshape(L, L)
    t, u = [base[j].reshape(-1, 1)**2*I[np.roll(loc, -1, axis=j).ravel()]
            for j in range(2)]
    z = np.exp(2j*b)
    assert np.max(abs(t@u-z*u@t)) < 1.e-12
    D = np.vstack((t-I, u-I))
    # Four left tangents in the transported frame, eq. (2) of the note.
    zero = np.zeros_like(I)
    blocks = [np.hstack(row) for row in ((I, zero), (zero, t),
                                         (-z*u, zero), (zero, -z*I))]
    coeff = np.exp(1j*b*np.sign(np.subtract.outer(np.arange(4), np.arange(4))))
    np.fill_diagonal(coeff, np.cos(b))
    m = sum(blocks[j].conj().T @ sum(coeff[j, k]*blocks[k] for k in range(4))
            for j in range(4))
    assert np.max(abs(m @ D)) < 2.e-12
    assert np.max(abs(m-m.conj().T)) < 1.e-12
    if L == 6:
        action_check(base, m)
    return m + D @ D.conj().T


def mul(x, y):
    # Quaternion a + b*j with complex coefficients.
    a, b = x
    c, d = y
    return a*c-b*np.conj(d), a*d+b*c.conj()


def inv(q):
    return q[0].conj(), -q[1]


def action_check(base, m):
    v = rng.normal(size=base.shape)+1j*rng.normal(size=base.shape)
    def energy(s):
        w = mul((np.cos(s*abs(v)), s*v*np.sinc(s*abs(v)/np.pi)), (base, 0j))
        def read(j, k=None):
            return tuple(a[j] if k is None else np.roll(a[j], -1, axis=k) for a in w)
        q = mul(mul(read(0), read(1, 0)), inv(mul(read(1), read(0, 1))))
        return np.sum(1-q[0].real)
    def second(h):
        return (energy(h)+energy(-h)-2*energy(0.))/h**2
    fd = (4*second(.0005)-second(.001))/3
    exact = np.vdot(v.ravel(), m @ v.ravel()).real
    print("Plane Hessian, group finite difference", exact, fd)
    assert abs(exact-fd) < 2.e-6


def determinant(L):
    # Gauge fixing cancels mixed plane/perpendicular blocks. The remaining
    # two perpendicular copies of the scalar cancel both ghost factors.
    m = np.linalg.eigvalsh(plane(L, 1))
    q = (2*np.pi/L)*np.arange(L)
    def two(t):
        a = 4*np.sin(t/2)**2
        return np.add.outer(a, a).ravel()
    perp = two(q+np.pi/L)
    free = two(q)
    assert m.min()+perp.min() > 0
    return np.log(np.add.outer(m, perp)).sum()-2*np.log(np.add.outer(free, perp)).sum()


def gradient(u, w):
    return np.stack([u[j]**2*np.roll(w, -1, axis=j)-w for j in axes])


def block(u, a):
    # Use the charged first variation of the path in quaternion coordinates.
    # The differential of its real normalization is zero on this plane.
    r = u.shape[1]//2
    paths = np.zeros((4,)+(r,)*4, dtype=complex)
    tangents = paths.copy()
    for j in axes:
        for offset in product(range(2), repeat=4):
            comb = [i for i in axes if offset[i]]
            route = [(i, 1) for i in comb]+[(j, 1)]*2+[(i, -1) for i in reversed(comb)]
            at = [0]*4
            p, dp = 1., 0.
            for i, sign in route:
                if sign < 0:
                    at[i] -= 1
                sl = (i,)+tuple(slice(k % 2, None, 2) for k in at)
                x, v = u[sl], a[sl]
                for axis in axes:
                    if at[axis] >= 2:
                        x = np.roll(x, -1, axis=axis)
                        v = np.roll(v, -1, axis=axis)
                dx = v*x.conj()
                if sign < 0:
                    x, dx = x.conj(), -dx
                p, dp = p*x, p*dx+dp*x.conj()
                if sign > 0:
                    at[i] += 1
            paths[j] += p
            tangents[j] += dp
    v = paths/abs(paths)
    return v, v*tangents/abs(paths)


def constraints(L, H):
    b = 2*np.pi/L**2
    a = field(L, H, b)
    u = np.empty((4,)+(L,)*4, dtype=complex)
    u[:2] = a[..., None, None]
    u[2:] = np.exp(.5j*np.pi/L)
    w = rng.normal(size=u.shape[1:])+1j*rng.normal(size=u.shape[1:])
    v = gradient(u, w)
    while H > 1:
        u, v = block(u, v)
        w = w[::2, ::2, ::2, ::2]
        L //= 2
        H //= 2
        b *= 4
        assert np.max(abs(u[:2]-field(L, H, b)[..., None, None])) < 1.e-12
        assert np.max(abs(u[2:]-np.exp(.5j*np.pi/L))) < 1.e-12
        assert np.max(abs(v-gradient(u, w))) < 1.e-11
    print("Fixed terminal side, passed seam and gauge transport", L)


def profiles():
    for H in (2, 4, 8, 16, 64, 256):
        v = np.arange(H)
        t = (v+.5)/H
        p = t*(1-t)
        a = np.stack([p, p*t])
        z = np.stack([np.ones(H), (v+1)/H])
        f = np.linalg.solve(z @ a.T/H, [1, 1]) @ a
        assert abs(f.mean()-1) < 1.e-12
        assert abs(f @ (v+1)/H**2-1) < 1.e-12
        assert np.max(abs(np.diff(np.r_[0., f, 0.]))) * H < 50


if __name__ == "__main__":
    area_test()
    profiles()
    constraints(12, 4)
    last = None
    for L in (4, 6, 8, 12, 16, 20):
        value = determinant(L)
        print("L, log ratio, residual", L, value, value+(22/3)*np.log(L))
        if last:
            print("Numerical slope", (value-last[1])/np.log(L/last[0]))
        last = (L, value)
