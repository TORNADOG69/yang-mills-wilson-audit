"""Numerical stress tests for the composed magnetic minimum note.
Requires Python 3 and NumPy. No fitted constants or continuum tests.
"""
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(9179)
axes = range(4)
faces = list(combinations(axes, 2))
eye = np.eye(4, dtype=int)


def mul(a, b):
    s, x = a[..., :1], a[..., 1:]
    t, y = b[..., :1], b[..., 1:]
    return np.concatenate((s*t-(x*y).sum(-1, keepdims=True),
                           s*y+t*x+np.cross(x, y)), axis=-1)


def inv(a):
    return a * np.array([1, -1, -1, -1])


def norm(a):
    return np.linalg.norm(a, axis=-1, keepdims=True)


def expq(v):
    d = norm(v)
    return np.concatenate((np.cos(d), np.sinc(d/np.pi)*v), axis=-1)


def logq(a):
    d = norm(a[..., 1:])
    return a[..., 1:]*np.arctan2(d, a[..., :1])/np.where(d == 0, 1, d)


def rotate(q, v):
    u = 2*np.cross(q[..., 1:], v)
    return v+q[..., :1]*u+np.cross(q[..., 1:], u)


def reference(n, h):
    L = n*h
    b = 2*np.pi/L**2
    x, y = np.indices((L, L))
    a = np.zeros((4,)+(L,)*4+(3,))
    a[0, ..., 0] = (b*(h-1)/2 - L*b*y*(x == L-1))[..., None, None]
    a[1, ..., 0] = (b*x - b*(h-1)/2)[..., None, None]
    a[2:, ..., 0] = np.pi/(2*L)
    return expq(a)


def logs(u):
    out = []
    for i, j in faces:
        a = mul(u[i], np.roll(u[j], -1, axis=i))
        b = mul(u[j], np.roll(u[i], -1, axis=j))
        out.append(logq(mul(a, inv(b))))
    return np.stack(out)


def indices(u, r):
    return np.ix_(*[(np.arange(0, u.shape[1], 2)+v) % u.shape[1] for v in r])


def comb(u, r):
    z = np.zeros(4, dtype=int)
    q = np.broadcast_to([1., 0., 0., 0.], (u.shape[1]//2,)*4+(4,))
    for i in axes:
        for _ in range(r[i]):
            q = mul(q, u[i][indices(u, z)])
            z += eye[i]
    return q


def mean(u):
    out = np.zeros((4,)+(u.shape[1]//2,)*4+(4,))
    for r in product(range(2), repeat=4):
        c = comb(u, r)
        for i in axes:
            a = mul(u[i][indices(u, r)], u[i][indices(u, r+eye[i])])
            out[i] += mul(mul(c, a), inv(np.roll(c, -1, axis=i)))/16
    return out


def block(u):
    a = mean(u)
    return a/norm(a)


def lift(u, target):
    # The two straight contributions per pivot coincide.
    a = 8*mean(u)
    for i in axes:
        even = u[i][indices(u, 0*eye[i])]
        ix = indices(u, eye[i])
        rest = a[i]-mul(even, u[i][ix])
        v = target[i]
        per = rest - (rest*v).sum(-1, keepdims=True)*v
        assert norm(per).max() < 1
        x = np.sqrt(1-norm(per)**2)*v-per
        u[i][ix] = mul(inv(even), x)
    np.testing.assert_allclose(block(u), target, atol=2e-13)


def transport(u, f, v):
    """Compute Q on all faces and four times its transpose on plane 12."""
    out = np.zeros((6,)+(u.shape[1]//2,)*4+(3,))
    back = np.zeros_like(f[0])
    for j, (i, l) in enumerate(faces):
        for r in product(*(range(3) if d in (i, l) else range(2) for d in axes)):
            ix = indices(u, r)
            q = comb(u, r)
            w = (1+(r[i] == 1))*(1+(r[l] == 1))/16
            out[j] += w*rotate(q, f[j][ix])
            if j == 0:
                back[ix] += 4*w*rotate(inv(q), v)
    assert norm(back).max() <= 1+1e-12
    np.testing.assert_allclose((v*out[0]).sum(), (f[0]*back).sum()/4, atol=2e-11)
    return out, back


def test(n, h, scale):
    target = reference(n, 1)
    v = np.zeros_like(target[0, ..., 1:])
    v[..., 0] = 1
    residual = 0.
    for j in range(1, h.bit_length()):
        step = 2**j
        base = reference(n, step)
        np.testing.assert_allclose(block(base), reference(n, step//2), atol=3e-14)
        u = mul(expq(rng.normal(size=base.shape[:-1]+(3,))*scale), base)
        lift(u, target)
        f = logs(u)
        q, back = transport(u, f, v)
        b = 2*np.pi/(n*step)**2
        residual += 4*b*((logs(target)[0]-q[0])*v).sum()
        v, target = back, u
    linear = ((v*f[0]).sum(-1)-b).sum()
    assert abs(b*linear+residual) < 2e-10
    d2 = (f*f).sum()-(n*h)**4*b*b-2*b*linear
    excess = (1-np.cos(norm(f))).sum()-(n*h)**4*(1-np.cos(b))
    assert d2 > 0 and excess > 0
    print(n, h, scale, "excess / squared deviation", excess/d2,
          "transport identity error", abs(b*linear+residual))


def local_test():
    base = reference(3, 2)
    noise = rng.normal(size=base.shape[:-1]+(3,))
    v = np.array([1., 0., 0.])

    def remainder(h):
        u = mul(expq(noise*h), base)
        q, _ = transport(u, logs(u), v)
        return logs(block(u))[0]-q[0]

    a, b = remainder(.0001), remainder(.00005)
    rates = [
        np.linalg.norm(a[..., j])/np.linalg.norm(b[..., j]) for j in range(3)]
    print("Parallel and transverse halving ratios", rates)
    assert abs(rates[0]-4) < .03 and all(abs(x-2) < .03 for x in rates[1:])


if __name__ == "__main__":
    local_test()
    for params in [(3, 2, .003), (3, 4, .001), (4, 4, .0002)]:
        test(*params)
