"""Numerical checks for the averaged Green and signed Hessian notes.
Run python check_wilson_covariant_green_20261212.py with NumPy.
No Wilson sampling, Green decay fit, or physical mass estimate.
"""
from itertools import combinations
import numpy as np

pairs = list(combinations(range(4), 2))
rng = np.random.default_rng(9179)


def product(a, b):
    x, y = a[..., :1], a[..., 1:]
    s, t = b[..., :1], b[..., 1:]
    return np.concatenate((x*s-(y*t).sum(-1, keepdims=True),
                           x*t+s*y+np.cross(y, t)), axis=-1)


def inv(a):
    return a * [1, -1, -1, -1]


def rot(q, a):
    # q = cos(theta) I - i sin(theta) n.sigma
    v = q[..., 1:]
    return a + 2*np.cross(v, np.cross(v, a) + q[..., :1]*a)


def expq(a):
    t = np.linalg.norm(a, axis=-1, keepdims=True)
    return np.concatenate((np.cos(t), np.sinc(t/np.pi)*a), axis=-1)


def shift(x, j):
    return np.roll(x, -1, axis=j)


def cov(q, f, j):
    return rot(q[j], shift(f, j))


def sq(a):
    return (a*a).sum(-1)


def face(q, i, j):
    return product(product(q[i], shift(q[j], i)),
                   inv(product(q[j], shift(q[i], j))))


def derivatives(q, a):
    d = [[cov(q, f, i)-f for f in a] for i in range(4)]
    curl = np.array([d[i][j]-d[j][i] for i, j in pairs])
    div = sum(np.roll(rot(inv(q[i]), f), 1, axis=i)-f
              for i, f in enumerate(a))
    return curl, div, sum(sq(v) for row in d for v in row)


def average(q, a):
    out = []
    for j, f in enumerate(a):
        v = f+cov(q, f, j)
        for i in reversed(range(4)):
            v = v+cov(q, v, i)
        out.append(v[::2, ::2, ::2, ::2]/8)
    return np.array(out)


def check_background(q, a, scale):
    curl, div, grad = derivatives(q, a)
    pair = (div*a.sum(0)).sum()
    for c, (i, j) in zip(curl, pairs):
        pair += (c*(a[j]-a[i])).sum()
    np.testing.assert_allclose(2*pair, -grad.sum(), rtol=2e-11, atol=1e-10)
    mass = sq(a).sum(0)
    energy = sq(curl).sum()+sq(div).sum()
    loss = mass.sum()-sq(average(q, a)).sum()
    assert -1e-9 <= loss <= 160*grad.sum()+1e-9
    p, r = face(q, 0, 1), face(q, 2, 3)
    mat = np.stack([p[..., 1:], r[..., 1:]], axis=-1)
    v = 4*np.linalg.svd(mat, compute_uv=False)[..., -1]**2
    gram = np.zeros(v.shape+(3, 3))
    for h in [p, r]:
        diff = np.stack([rot(h, e)-e for e in np.eye(3)], axis=-1)
        gram += np.swapaxes(diff, -1, -2) @ diff
    np.testing.assert_allclose(np.linalg.eigvalsh(gram)[..., 0], v, atol=1e-13)
    x = np.indices(v.shape)[0]
    slope = np.maximum(0, np.minimum(x, len(x)-x)-1)
    g = np.zeros_like(v, dtype=bool)
    for j in range(4):
        hit = slope != shift(slope, j)
        g |= hit | np.roll(hit, 1, axis=j)
    w = np.exp(-slope/scale)
    ew = (w*grad).sum()
    assert ew <= 4*np.sqrt((mass*w**2).sum()*energy)+64/scale*(w*mass)[g].sum()+1e-9
    assert (w*v*mass).sum() <= 8*np.e*ew+1e-9

    # Extract the quadratic Taylor coefficient from the four ordered
    # generator insertions. Compare with perturbing original links directly.
    def perturb(t):
        return product(expq(t*a/2), q)
    step = 0.002
    offsets = [perturb(t*step) for t in [1, -1, .5, -.5]]
    worst = 0.
    for c, (i, j) in zip(curl, pairs):
        h = face(q, i, j)
        generators = [a[i], rot(q[i], shift(a[j], i)), None,
                      -rot(q[j], shift(a[i], j)), -a[j]]
        unity = np.zeros_like(h)
        unity[..., 0] = 1
        val, first, second = unity, 0*unity, 0*unity
        for b in generators:
            if b is None:
                val, first, second = (product(y, h) for y in (val, first, second))
            else:
                gen = np.concatenate((0*unity[..., :1], b/2), axis=-1)
                second = second+product(first, gen)-val*sq(b)[..., None]/8
                first = first+product(val, gen)
        hess = -8*second[..., 0]
        fp, fm, hp, hm = [face(u, i, j)[..., 0]-h[..., 0] for u in offsets]
        est = -4*(16*(hp+hm)-(fp+fm))/(3*step**2)
        worst = max(worst, np.max(abs(hess-est)))
        budget = 4*np.linalg.norm(h-unity, axis=-1)*sum(sq(b) for b in generators if b is not None)
        assert np.all(abs(hess-sq(c)) <= budget+1e-10)
    assert worst < 2e-7
    print("gradient %.8g, Q loss %.8g, max second variation error %.3g"
          % (grad.sum(), loss, worst))


def crossing():
    # Exact invariant reduction on any even periodic side with H=2.
    # Period-two fields of color 3 see trivial adjoint transport along
    # the path. Every face has real normalized trace cos(pi*u).
    n = 2
    shape = (4, n, n, n, n, 3)
    coords = np.indices(shape[1:5])
    parity = np.array([coords[:j].sum(0) % 2 for j in range(4)])
    basis = np.eye(4*n**4).reshape((-1,)+shape[:-1]+(1,))*[0, 0, 1]
    q = expq(parity[..., None]*[0, 0, np.pi*.37])
    for i, j in pairs:
        np.testing.assert_allclose(face(q, i, j)[..., 0], np.cos(np.pi*.37))
    rows = []
    for a in basis:
        curl, div, _ = derivatives(q, a)
        rows.append((curl.ravel(), np.concatenate((div.ravel(), average(q, a).ravel()))))
    d, b = map(np.array, zip(*rows))
    kinetic, pen = d@d.T, b@b.T
    plus, zero, minus = [np.linalg.eigvalsh(c*kinetic+pen) for c in (1., 0., -1.)]
    assert plus.min() > .9
    # 16 wave vectors. Each nonzero vector has 3 transverse modes.
    assert (abs(zero) < 1e-9).sum() == (minus < -1).sum() == 45
    assert (zero > .9).sum() == 19
    print("period-two color sector, nullity at u=1/2 and final negative count:", 45)


if __name__ == "__main__":
    dims = (4, 6, 6, 6, 6, 3)
    for sigma in (0., .004, 1.):
        u = expq(rng.normal(size=dims)*sigma)
        a = rng.normal(size=dims)
        if sigma < .1:
            a = a*sigma + np.ones(dims)
        check_background(u, a, 13)
    crossing()
