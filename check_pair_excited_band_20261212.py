from fractions import Fraction as F

P = F(1, 8)
B = F(1, 4)


def solve(f, sign, magnitude):
    n = len(f)
    h = [F((-1)**i, 2) for i in range(n)]
    edges = [B * (-1)**i * sign(f[(i+1)%n]**2 - f[i]**2)
             for i in range(n)]
    diag = [(h[i] - P*(edges[i-1] + edges[i])) / (1-2*P)
            for i in range(n)]
    assert all(abs(x) <= F(3, 4) for x in diag + edges)
    assert all((1-2*P)*diag[i] + P*(edges[i-1]+edges[i]) == h[i]
               for i in range(n))
    u = [(1-2*P)*f[i] + P*(f[i-1] + f[(i+1)%n]) for i in range(n)]
    a = [(1-2*P)*diag[i]*f[i] + P*(edges[i-1]*f[i-1] +
          edges[i]*f[(i+1)%n]) for i in range(n)]
    d = [a[i]-h[i]*u[i] for i in range(n)]
    energy = sum(f[i]*(f[i]-u[i]) for i in range(n)) / n
    raw = sum(a[i]**2 - u[i]**2/4 for i in range(n)) / n
    cross = sum(h[i]*u[i]*d[i] for i in range(n)) / n
    assert raw == sum(z*z for z in d)/n + 2*cross
    variation = sum(magnitude(f[(i+1)%n]**2 - f[i]**2) for i in range(n))
    assert sum(h[i]*f[i]*d[i] for i in range(n))/n == (
        P*B*variation/(2*n) + energy/4)
    return energy, raw, u


class Q:
    """Exact Q(sqrt(2)); signs use squared magnitudes, never floats."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, other):
        t = other if isinstance(other, Q) else Q(other)
        return Q(self.a+t.a, self.b+t.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        t = other if isinstance(other, Q) else Q(other)
        return Q(self.a*t.a+2*self.b*t.b, self.a*t.b+self.b*t.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (1/F(other))

    def __pow__(self, power):
        assert power == 2
        return self*self

    def __eq__(self, other):
        t = other if isinstance(other, Q) else Q(other)
        return (self.a, self.b) == (t.a, t.b)

    def sign(self):
        a, b = self.a, self.b
        s = lambda x: (x > 0)-(x < 0)
        if a*b >= 0:
            return s(a or b)
        return s(a) * s(a*a-2*b*b)

    def __abs__(self):
        return self*self.sign()


def main():
    q = Q(0, F(1, 2))
    f = [Q(1), q, Q(), -q, Q(-1), -q, Q(), q]
    energy, raw, u = solve(f, Q.sign, abs)
    lam = F(3, 4)+q/4
    assert sum(f) == 0 and all(y == x*lam for x,y in zip(f,u))
    assert energy == (Q(1)-lam)/2
    assert (raw - lam*(4*P*B/8)).sign() >= 0
    for n in (8, 12, 16, 32, 64, 128, 256):
        f = [1-F(4, n)*min(i,n-i) for i in range(n)]
        assert sum(f) == 0
        energy, raw, _ = solve(f, lambda x: (x>0)-(x<0), abs)
        assert energy == F(2,n*n)
        assert raw >= F(1, 9*n), (n,raw)
        print(f"N={n:3} E={energy} R={raw} R/E={raw/energy}")
    print("Exact Q(sqrt(2)) eigenvector and seven rational checks passed.")


if __name__ == "__main__":
    main()
