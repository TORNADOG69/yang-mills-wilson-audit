"""Numerical checks for the renormalized slab cutoff and wrong-limit example.
Run with Python 3 and NumPy. No simulation of a continuum spectrum.
"""
import numpy as np

rng = np.random.default_rng(9179)
adj = lambda a: a.conj().T
power = np.linalg.matrix_power


def positive_power(a, p):
    x, u = np.linalg.eigh(a)
    assert x.min() > 0
    return (u*x**p)@adj(u)


def schatten(a, p):
    x = np.linalg.svd(a, compute_uv=False)
    # Scaling is necessary for tiny leakage raised to a large power.
    return x[0]*np.linalg.norm(x/x[0], ord=p) if x[0] else 0.


def readings(R, F, P, w, s):
    z = np.trace(power(R, P)).real
    mean = np.trace(power(R, P-w)@F)/z
    pair = np.trace(power(R, P-2*w-s)@adj(F)@power(R, s)@F)/z
    c = pair-abs(mean)**2
    values, v = np.linalg.eigh(R)
    assert values.min() > 0
    g = adj(v)@(F-mean*power(R, w))@v
    weights = abs(g)**2*values[None, :]**(P-2*w)/z
    ratio = values[:, None]/values[None, :]
    np.testing.assert_allclose((weights*ratio**s).sum(), c, atol=1e-11)
    return z, mean, pair, c.real


def noncommuting(P, D, b):
    # The two upper left corners are restrictions to the retained space.
    # A tiny rotation keeps the discarded projector noncommuting.
    width = b+3
    m = (P-2)//(2*b)
    h = P/(2*m)-b
    assert 0 < h <= 1 and P >= 2*width+2
    q = np.diag([0., 0., 0., 1., 1.])
    theta = 3e-5
    v = np.eye(5)
    v[0, 0] = v[3, 3] = np.cos(theta)
    v[0, 3], v[3, 0] = np.sin(theta), -np.sin(theta)
    t = (v*np.array([1., .94, .78, 4e-5, 3e-5]))@v.T
    n = P*D
    S = power(t, D)
    Z = np.trace(power(S, P))
    delta = schatten(q@positive_power(t, .5), 2*n)**2/Z**(1/n)
    assert 2*P*np.sqrt(delta) < 1 and np.linalg.norm(S@q-q@S) > 0
    W = (rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5)))/5
    X = adj(W)@W
    replicated = np.trace(power(S, P-2*m*b)@power(X, m)).real
    M = (replicated/Z)**(1/(2*m))
    cost = schatten(W@positive_power(t, D*h), 2*m)/Z**(1/(2*m))
    assert cost <= M+1e-12
    B = S@W@S@S
    C = B.copy()
    C[3:, :] = 0
    C[:, 3:] = 0
    assert schatten(B-C, P/width)/Z**(width/P) <= 2*np.sqrt(delta)*M+1e-12
    eps = 4*P*np.sqrt(delta)/(1-2*P*np.sqrt(delta))
    for s in [0, 1, 2]:
        z, mu, a, c = readings(S, B, P, width, s)
        zj, muj, aj, cj = readings(S[:3, :3], B[:3, :3], P, width, s)
        assert abs(zj/z-1) <= 2*P*np.sqrt(delta)+1e-12
        assert abs(mu-muj) <= eps*M+1e-12
        assert abs(a-aj) <= eps*M*M+1e-12
        assert abs(c-cj) <= eps*(M*M+M*(abs(mu)+abs(muj)))+1e-12
    print("period %d, copies %d, fractional padding %.5g, cost ratio %.5g"
          % (P, 2*m, h, cost/M))


def limit_obstruction(P, mass=.37):
    t = np.exp(-P)
    lam = np.exp(-mass)
    e0 = np.ones(3)/np.sqrt(3)
    e1 = np.array([1., 1., -2.])/np.sqrt(6)
    e2 = np.array([1., -1., 0.])/np.sqrt(2)
    u = (e0+e1)/np.sqrt(2)
    c, s = np.sqrt(1-2*t), np.sqrt(2*t)
    rotation = (np.eye(3)+(c-1)*(np.outer(u, u)+np.outer(e2, e2))
                +s*(np.outer(u, e2)-np.outer(e2, u)))
    columns = rotation@np.column_stack((e0, e1, e2))
    S = (columns*[1, lam, t])@columns.T
    assert S.min() > 0
    # Evaluate the off-block overlaps in exact rotation coordinates.
    # Direct subtraction of large matrix entries would erase the signal.
    overlaps = np.eye(2)+(c-1)*np.ones((2, 2))/2
    R = (overlaps*[1., lam])@overlaps.T+t*t*np.ones((2, 2))
    F = np.ones((2, 2))
    np.testing.assert_allclose(np.column_stack((e0, e1)).T@S@np.column_stack((e0, e1)),
                               R, atol=1e-14)
    z = 1+lam**P+t**P
    log_raw = (P-10)*np.log(t)-np.log(z)+np.log1p(-t**P/z)
    projected = np.array([readings(R, F, P, 4, j)[3] for j in range(5)])
    max_err = abs(projected-lam**np.arange(5)).max()
    print("period %d, log original %.3g, retained at time 2 %.8g, max line error %.3g"
          % (P, log_raw, projected[2], max_err))
    return max_err


if __name__ == "__main__":
    for args in [(16, 1, 1), (23, 2, 2), (34, 3, 3), (51, 2, 4)]:
        noncommuting(*args)
    errors = [limit_obstruction(p) for p in [16, 32, 64, 96]]
    assert all(b < a for a, b in zip(errors, errors[1:]))
    assert errors[-1] < 1e-11
