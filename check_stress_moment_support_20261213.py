from fractions import Fraction as F


def make_poly(q, d):
    p, cur = [F(1)], [F(-1), 2 / q]
    if d == 0:
        return p
    for k in range(1, d):
        nxt = [F(0)] * (k + 2)
        for j, a in enumerate(cur):
            nxt[j] -= 2*a
            nxt[j+1] += 4*a/q
        for j, a in enumerate(p):
            nxt[j] -= a
        p, cur = cur, nxt
    return cur


def ev(p, x):
    y = F(0)
    for a in reversed(p):
        y = x*y + a
    return y


def check(q, b, rho, degree):
    d = degree
    p = make_poly(q, d)
    moments = [sum(w*x**n for x, w in rho) for n in range(2*d+2)]
    form = sum(ci*cj*(moments[i+j+1]-q*moments[i+j])
               for i, ci in enumerate(p) for j, cj in enumerate(p))
    assert form == sum(w*(x-q)*ev(p, x)**2 for x, w in rho)
    tail = sum(w for x, w in rho if x >= b)
    bound = q * moments[0] / ((b-q)*ev(p,b)**2)
    assert form >= (b-q)*ev(p,b)**2*tail - q*moments[0]
    if form <= 0:
        assert tail <= bound
    return form


q, b = F(1, 2), F(3, 4)
for j in range(1, 13):
    eps = F(1, 2**j)
    gapped = [(F(1, 4), F(3, 4)), (q, F(1, 4))]
    mixed = [(F(1, 4), F(3, 4)-eps), (q, F(1, 4)), (b, eps)]
    assert all(check(q,b,gapped,d) <= 0 for d in range(12))
    assert any(check(q,b,mixed,d) > 0 for d in range(12))
print('Exact quadratic-form identities, hidden-tail bounds, and separation verified.')
