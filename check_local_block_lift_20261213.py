"""Numerical checks for the factor-two SU(2) link lift. Requires NumPy.

The checker constructs all 16 paths, differentiates by dual numbers,
then compares with actual small group variations and gauge transforms.
"""
from itertools import product
import numpy as np

rng = np.random.default_rng(9179)
axes = range(4)
offsets = list(product(range(2), repeat=4))
one = np.array([1., 0., 0., 0.])


def dot(a, b):
    return (a*b).sum(-1, keepdims=True)


def norm(a):
    return np.sqrt(dot(a, a))


def sup(a):
    return norm(a).max()


def imag(q):
    return q - one*q[..., :1]


def adj(q):
    return 2*one*q[..., :1] - q


def mul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0)
    b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a1*b0+a0*b1+a2*b3-a3*b2,
                     a2*b0+a0*b2+a3*b1-a1*b3, a3*b0+a0*b3+a1*b2-a2*b1], -1)


def expq(a):
    return one*np.cos(norm(a)) + a*np.sinc(norm(a)/np.pi)


def ad(q, a):
    return mul(mul(q, a), adj(q))


def shift(a, i):
    return np.roll(a, -1, axis=i)


def coarse(a, r=(0,)*4):
    return a[tuple(slice(i, None, 2) for i in r)]


def stack(items):
    return np.stack(list(items), axis=-2)


def edges(a, i):
    return a[..., i, :]


def curl(u, a):
    return stack(edges(a, i) + ad(edges(u, i), shift(edges(a, j), i))
                 - edges(a, j) - ad(edges(u, j), shift(edges(a, i), j))
                 for i in axes for j in axes if i < j)


def gauge(u, g):
    return stack(mul(mul(g, edges(u, i)), adj(shift(g, i))) for i in axes)


def block(u, a):
    # Compose quaternion and quaternion derivative, without simplifying
    # paths that backtrack, so pivot multiplicities are checked.
    du = mul(a, u)
    result, variation, lengths = [], [], []
    for i in axes:
        m, dm = 0., 0.
        for r in offsets:
            path = [(j, 1) for j in axes if r[j]]
            path += [(i, 1)]*2
            path += [(j, -1) for j in reversed(axes) if r[j]]
            v, dv, at = one, 0*one, [0]*4
            for j, sign in path:
                if sign < 0:
                    at[j] -= 1
                sl = tuple(slice(k % 2, None, 2) for k in at)
                def read(field):
                    x = edges(field[sl], j)
                    for k in axes:
                        if at[k] >= 2:
                            x = shift(x, k)
                    return x if sign > 0 else adj(x)
                q, dq = read(u), read(du)
                v, dv = mul(v, q), mul(dv, q) + mul(v, dq)
                if sign > 0:
                    at[j] += 1
            m, dm = m + v/16, dm + dv/16
        t = norm(m)
        v = m/t
        result.append(v)
        variation.append(imag(mul(dm, adj(v)))/t)
        lengths.append(8*t)
    return stack(result), stack(variation), stack(lengths)


def interpolate(u, b):
    a = np.zeros_like(u)
    for r in offsets:
        for i in axes:
            choices = [[0, 2] if r[j] and j != i else [0] for j in axes]
            vals = []
            for corner in product(*choices):
                val, at, path = edges(b, i), list(r), one
                for j in axes:
                    if corner[j] == 2:
                        val = shift(val, j)
                    step = corner[j] - at[j]
                    if not step:
                        continue
                    if step < 0:
                        at[j] -= 1
                    link = coarse(edges(u, j), [x % 2 for x in at])
                    for k in axes:
                        if at[k] >= 2:
                            link = shift(link, k)
                    path = mul(path, link if step > 0 else adj(link))
                    at[j] = corner[j]
                vals.append(ad(path, val))
            edges(coarse(a, r), i)[...] = np.mean(vals, axis=0)/2
    return a


def lift(u, b):
    a = interpolate(u, b)
    v, db, s = block(u, a)
    for i in axes:
        t = coarse(edges(u, i))
        r = tuple(int(j == i) for j in axes)
        z = coarse(edges(u, i), r)
        x, y = mul(t, z), edges(v, i)
        c = dot(x, y)
        assert c.min() > .5
        dy = mul(edges(b-db, i), y)
        dx = edges(s, i)*(dy-y*dot(x, dy)/c)
        edges(coarse(a, r), i)[...] += imag(mul(mul(adj(t), dx), adj(z)))
        # Invert the mean in the regular sheet.
        rest = edges(s, i)*y - x
        root = dot(rest, y)+np.sqrt(1-dot(rest, rest)+dot(rest, y)**2)
        assert sup(root*y-rest-x) < 2.e-13
    return a


def jacobian():
    for _ in range(100):
        x = expq(imag(rng.normal(size=4)))
        r = rng.normal(size=4)
        s = norm(x+r)
        y = (x+r)/s
        # Differentiate in orthonormal left tangent frames.
        h = 1.e-5
        def f(v):
            m = mul(expq(v), x)+r
            return mul(m/norm(m), adj(y))[1:]
        d = np.stack([(f(h*w)-f(-h*w))/(2*h) for w in np.eye(4)[1:]])
        assert abs(abs(np.linalg.det(d))-abs(dot(x, y))/s**3) < 2.e-8


def run(n, noise):
    shape = (n,)*4 + (4, 4)
    u = expq(noise*imag(rng.normal(size=shape)))
    u[..., 0, :] = mul(expq(np.array([0., .27, 0., 0.])), edges(u, 0))
    v, _, _ = block(u, u*0)
    b = imag(rng.normal(size=v.shape))
    a = lift(u, b)
    err = sup(block(u, a)[1]-b)
    assert err < 1.e-11
    h = 1.e-5
    plus, minus = [block(mul(expq(k*a), u), u*0)[0] for k in (h, -h)]
    numeric = sup((plus-minus)/(2*h)-mul(b, v))
    assert numeric < 3.e-7
    g = rng.normal(size=u.shape[:-2]+(4,))
    g /= norm(g)
    ag = lift(gauge(u, g), ad(coarse(g)[..., None, :], b))
    equiv = sup(ag-ad(g[..., None, :], a))
    assert equiv < 1.e-10
    if noise == 0:
        p = imag(rng.normal(size=v.shape[:-2]+(4,)))
        grad = stack(ad(edges(v, i), shift(p, i))-p for i in axes)
        assert sup(curl(v, grad)) < 1.e-11
        assert sup(curl(u, lift(u, grad))) < 1.e-10
    print(n, noise, "right inverse, difference, covariance errors", err, numeric, equiv)


if __name__ == "__main__":
    jacobian()
    run(6, 0.)
    run(8, 2.e-5)
