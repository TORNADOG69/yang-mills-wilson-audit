"""Proof by interval arithmetic for odd sides 3 through 15, plus exact determinant checks.
Python 3.10+ standard library. Run with assertions enabled.
"""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod, factorial
from functools import cache

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

S = 1 << 128


class I:
    """Closed intervals with integer endpoints in units of 2^-128."""
    def __init__(self, a, b):
        assert a <= b
        self.a, self.b = a, b

    @staticmethod
    def cast(x):
        if isinstance(x, I):
            return x
        assert type(x) is int
        return I(x*S, x*S)

    def __neg__(self):
        return I(-self.b, -self.a)

    def __add__(self, other):
        y = I.cast(other)
        return I(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = I.cast(other)
        p = (self.a*y.a, self.a*y.b, self.b*y.a, self.b*y.b)
        return I(min(p)//S, -((-max(p))//S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = I.cast(other)
        assert y.a > 0
        return self * I(S*S//y.b, -((-S*S)//y.a))

    def __rtruediv__(self, other):
        return I.cast(other)/self


def atan_inv(d):
    # Alternating arctangent series, first omitted term bounds the tail.
    total = sum((-1)**j * (I.cast(1)/((2*j+1)*d**(2*j+1))) for j in range(40))
    assert 81*d**81 > S
    return total + I(0, 1)


pi = 16*atan_inv(5) - 4*atan_inv(239)


@cache
def sine2(j, n):
    """sin^2(pi j / (2n)) via Taylor's theorem for cos(pi j/n)."""
    assert 0 <= j < n
    x = j*pi/n
    assert x.b < 4*S and 4**64*S < factorial(64)
    value = I.cast(1)
    for m in range(62, 0, -2):
        value = 1 - x*x*value/(m*(m-1))
    return (1 - value + I(-1, 1))/2


def aliases(xs):
    for x in product(*[(v, 1-v) for v in xs]):
        a = sum(x)
        B = [1-u for u in x]
        yield a, B, prod(B), 4*a*(a+1)


def times(p, q):
    a, b, c = p
    d, e, f = q
    return a*d, a*e+b*d, a*f+2*b*e+c*d


def curvature(xs, t):
    # Work with P = product(t+b)^2 times the polynomially continued
    # bracket t*c1*c2*c3 + c0*sum_i s_i^2 prod_{j!=i} c_j.
    s2 = [4*x*(1-x) for x in xs]
    cs = [[0]*3 for _ in range(4)]
    log1, log2 = 0, 0
    for a, B, w, b in aliases(xs):
        inv = 1/(t+b)
        log1 += 2*inv
        log2 -= 2*inv*inv
        for j, (m, h) in enumerate([(4*a+4, -2*a-3)] +
                                    [(v*(4*a+4), -2*v) for v in B]):
            f = w*(m+h*t)*inv
            d = (w*h-f)*inv
            for r, term in enumerate((f, d, -2*d*inv)):
                cs[j][r] += term

    p = [0]*3
    for j, factor in enumerate([(t, 1, 0)] + [(u, 0, 0) for u in s2]):
        for k, c in enumerate(cs):
            if k != j:
                factor = times(factor, c)
        for r in range(3):
            p[r] += factor[r]
    f, d, dd = p
    log1 += d/f
    log2 += dd/f - (d/f)*(d/f)
    return 4*(t*(1-t)*log2 + (1-2*t)*log1/2)


def at_origin(t):
    # All transverse angles vanish. P = 8(2-t)^3 prod_{a>0}(t+b)^2.
    d1, d2 = -3/(2-t), -3/((2-t)*(2-t))
    for a, count in [(1, 3), (2, 3), (3, 1)]:
        u = 1/(t+4*a*(a+1))
        d1 += 2*count*u
        d2 -= 2*count*u*u
    return 4*(t*(1-t)*d2 + (1-2*t)*d1/2)


def certify(n):
    assert n % 2 == 1
    total = I.cast(0)
    grid = range(n//2+1)
    for js in combinations_with_replacement(grid, 3):
        xs = [sine2(j, n) for j in js]
        mult = 6 * 2**sum(j != 0 for j in js) // prod(factorial(js.count(j)) for j in set(js))
        for l in grid:
            t = sine2(2*l, n)
            term = at_origin(t) if js[-1] == 0 else curvature(xs, t)
            total += mult * (2 if l else 1) * term
    assert total.b < 0 and (total.b-total.a)*10**18 < S
    if n == 3:
        exact = -F(163476895464581247869910535657, 12868734285624906066606228000)
        assert total.a <= S*exact <= total.b
    print(n, "strictly negative, enclosure width < 1e-18, approx", total.a/S)


def bareiss(a):
    n = len(a)
    old = 1
    for i in range(n-1):
        pivot = a[i][i]
        assert pivot
        for j in range(i+1, n):
            for k in range(i+1, n):
                v, rem = divmod(a[j][k]*pivot-a[j][i]*a[i][k], old)
                assert rem == 0
                a[j][k] = v
        old = pivot
    return a[-1][-1]


def direct(z):
    # Rebuild the doubled constrained plaquette map, cf. #75, #80.
    labels = list(product(product((0, 1), repeat=4), range(4)))
    free = [(r, j) for r, j in labels if (r[j] or any(r[j+1:]))
            and not (r[j] and sum(r) == 1)]
    assert len(free) == 45

    def rows(z):
        def add(out, r, j, sign):
            if r[j] and sum(r) == 1:
                for m, (s, k) in enumerate(free):
                    if k == j:
                        out[m] -= sign*(2 if s[j] else 1+z[j])
            elif (r, j) in free:
                out[free.index((r, j))] += sign*2
        for r, i in labels:
            for j in range(i+1, 4):
                out = [0]*45
                for u, v, sign in [(i, j, 1), (j, i, -1)]:
                    add(out, r, u, sign)
                    s = list(r)
                    s[u] ^= 1
                    add(out, tuple(s), v, sign*z[u]**r[u])
                yield [(i, x) for i, x in enumerate(out) if x]
    m = [[F(0) for _ in free] for _ in free]
    for left, right in zip(rows([1/w for w in z]), rows(z)):
        for i, x in left:
            for j, y in right:
                m[i][j] += x*y
    d = prod(z)**2
    assert all((d*x).denominator == 1 for row in m for x in row)
    return F(bareiss([[int(d*x) for x in row] for row in m]), (4*d)**45)


def reduced(y):
    t = (2-y[0]**2-y[0]**-2)/4
    xs = [(2-u-1/u)/4 for u in y[1:]]
    c, p = [0]*4, 1
    for a, B, w, b in aliases(xs):
        p *= (t+b)**2
        c[0] += w*(4*a+4-(2*a+3)*t)/(t+b)
        for j in range(3):
            c[j+1] += w*B[j]*(4*a+4-2*t)/(t+b)
    weights = [t]+[4*x*(1-x) for x in xs]
    return 2**46*p*sum(s*prod(c[:i]+c[i+1:]) for i, s in enumerate(weights))


if __name__ == "__main__":
    for args in [(2, 1, 1, 1), (2, 3, 4, 5), (5, 2, 3, 4), (3, 2, 1, 1)]:
        y = list(map(F, args))
        assert direct([v*v for v in y]) == reduced(y)
    print("Four exact 45 by 45 Laurent determinant comparisons passed")
    for side in range(3, 16, 2):
        certify(side)
