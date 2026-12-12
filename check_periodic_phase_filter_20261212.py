"""Finite checks for the periodic word filter and a non-Wilson obstruction.

Run with Python 3. No fitted mass, extrapolation or Monte Carlo is used.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, isclose, prod


def check_filter():
    q = F(3, 4)
    # The atom at 1 may include a classical mixture of distinct vacua.
    good = {F(1): F(40), F(3, 4): F(1), F(1, 2): F(1)}
    bad = {**good, F(7, 8): F(1, 10**10)}

    def residual(atoms, n):
        def moment(k):
            return sum(weight * x**k for x, weight in atoms.items())

        direct = (1 + q) * moment(n + 1) - moment(n + 2) - q * moment(n)
        factored = sum(w * x**n * (1 - x) * (x - q) for x, w in atoms.items())
        assert direct == factored
        return direct / q**n

    assert all(residual(good, n) <= 0 for n in range(100))
    assert all(residual(bad, n) <= 0 for n in range(32))
    assert residual(bad, 256) > 1
    print("Exact three-time identity and delayed spectral violation checked.")


def check_localization():
    # Lattice quadrature replaced by exact integration on [0,1].
    # The selected point 0 has measure zero. The single slot a(x)=x separates.
    # Integral of x^degree * (1 - x^2/8)^h via its monomial expansion.
    from math import comb

    def integral(h, degree):
        return sum(F((-1)**j * comb(h, j), 8**j * (2 * j + degree + 1))
                   for j in range(h + 1))

    readings = [integral(h, 2) / integral(h, 0) for h in (1, 16, 64, 512)]
    assert all(left > right for left, right in zip(readings, readings[1:]))
    assert 0 < readings[-1] < F(1, 100)
    print("Localized x^2 at zero:", [round(float(v), 6) for v in readings])


def check_periodic_enumeration():
    # Directly enumerate the paths of three spins on a four-step circle.
    count, steps, lag = 3, 4, 2
    a = 2.0**(-count)
    masses = [2.0**(-j) for j in range(1, count + 1)]
    states = list(product((-1, 1), repeat=count))
    fields = [sum(m * x for m, x in zip(masses, s)) for s in states]
    rows = [[prod((1 + x * y * exp(-a * m)) / 2
                  for x, y, m in zip(u, v, masses)) for v in states] for u in states]
    total = first = second = 0.0
    for path in product(range(len(states)), repeat=steps):
        weight = prod(rows[path[j - 1]][path[j]] for j in range(steps))
        left = (fields[path[0]] + fields[path[1]]) / 2
        right = (fields[path[lag]] + fields[path[lag + 1]]) / 2
        total += weight
        first += weight * left
        second += weight * left * right

    def covariance(k):
        return sum(m**2 * (exp(-m * a * k) + exp(-m * a * (steps - k)))
                   / (1 + exp(-m * a * steps)) for m in masses)

    expected = (2 * covariance(lag) + covariance(lag - 1) + covariance(lag + 1)) / 4
    assert abs(first / total) < 1e-12
    assert isclose(second / total, expected, rel_tol=1e-12)
    print(f"Periodic slab covariance by path enumeration: {expected:.10f}")


def check_tower():
    # Use stable differences, since C(n)-C(n+1) at late n is small.
    def difference(n):
        return sum(m**2 * exp(-m * n) * (-expm1(-m))
                   for m in (2.0**(-j) for j in range(1, 81)))

    times = (1, 16, 256, 4096, 65536)
    ratios = [difference(n + 1) / difference(n) for n in times]
    assert all(left < right for left, right in zip(ratios, ratios[1:]))
    assert 0.9999 < ratios[-1] < 1
    print("Truncated tower ratios:", [round(x, 8) for x in ratios])


if __name__ == "__main__":
    check_filter()
    check_localization()
    check_periodic_enumeration()
    check_tower()
