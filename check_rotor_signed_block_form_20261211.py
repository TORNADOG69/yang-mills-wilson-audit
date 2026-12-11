"""Exact identity checks; not an interacting spectrum calculation."""
from functools import lru_cache
from sympy import Poly, Rational as Q, expand, factorial, symbols

x, y, k = symbols("x y k")

@lru_cache(None)
def moment(n):
    # First Cartesian coordinate of a uniform point on the unit 3-sphere.
    if n % 2:
        return 0
    return 1 if n == 0 else Q(n - 1, n + 2) * moment(n - 2)

def haar(p):
    return sum(c * moment(a) * moment(b)
               for (a, b), c in Poly(p, x, y).terms())

def delta(f, z):
    return (1 - z**2) * f.diff(z, 2) - 3*z*f.diff(z)

def run(S, p, q, weight):
    grad_dot = lambda a, b: sum(w*(1-z*z)*a.diff(z)*b.diff(z)
                                for z, w in zip((x, y), weight))
    B = -sum(w*delta(S, z) for z, w in zip((x, y), weight))/2 - grad_dot(S, S)/2
    C = grad_dot(S, S)/2
    # Include the complex-state real part exactly, with f = p + i q.
    rho = p**2 + q**2
    diff = Poly(expand(rho*(B-C) - grad_dot(rho, S)/2), k)
    for n in range(9):
        # Coefficient of k^n in the weighted integral, not an approximation.
        result = sum(haar(diff.nth(j)*expand((2*S.diff(k))**(n-j)))/factorial(n-j)
                     for j in range(min(diff.degree(), n)+1))
        assert result == 0, (n, result)

for S in (k*x, k*x*y, k*(x*y+x*x/3-y/2)):
    for w in ((Q(1),Q(0)), (Q(1,2),Q(1,2)), (Q(-2,3),Q(7,4))):
        run(S, 1+x+2*y, x*y-2*y, w)
        run(S, 1+0*x, 0*y, w)  # vacuum mean identity

# Verify the threshold and simplification of the dimensionless prefactor.
R = Q(1,12)
K = 15*R/2
rho_min = 2 - 2*K
assert rho_min == Q(3,4)
assert 1+2*K/rho_min == 2/rho_min == Q(8,3)
print("PASS: 162 exact weighted Haar identities and rotor constants")
