"""Finite checks for the cut and comb notes of 20 December 2026.

Python 3 standard library. All assertions are integer or rational.
These tests check identities, not a continuum extrapolation.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial


def step(x, mu, delta=1):
    return x[:mu] + (x[mu] + delta,) + x[mu+1:]


def add_path(out, x, directions, coefficient):
    for mu, sign in directions:
        y = step(x, mu, sign)
        out[(x if sign == 1 else y, mu)] += coefficient * sign
        x = y
    return x


def adjoint16(field):
    """16 times the flat adjoint, without assuming tooth cancellation."""
    result = Counter()
    for (x, mu), weight in field.items():
        start = tuple(2*i for i in x)
        for bits in product((0, 1), repeat=4):
            tooth = [(j, 1) for j, bit in enumerate(bits) if bit]
            back = [(j, -1) for j, _ in reversed(tooth)]
            end = add_path(result, start, tooth+[(mu, 1)]*2+back, weight)
            assert end == step(start, mu, 2)
    return Counter({e: v for e, v in result.items() if v})


def norm2(field):
    return sum(x*x for x in field.values())


def check_patch():
    for R in range(1, 5):
        w = Counter()
        for x in product(range(R), repeat=4):
            assert add_path(w, x, [(0, 1), (1, 1), (0, -1), (1, -1)],
                            (-1)**sum(x[:2])) == x
        assert norm2(w) == 2*(4*R-2)*R**3
        v = w
        for j in range(1, 4 if R == 1 else 3):
            v = adjoint16(v)
            m = 2**j
            ratio = Q(norm2(v), 16**(2*j)*norm2(w))
            expected = (1+Q(2, m*m)+(1-Q(1, m*m))/R)/(3*m*m)
            assert ratio == expected
    print("Patch transfer: 9 full oriented-path checks passed")


def check_tents():
    for L in (2, 4, 8, 16, 32, 64):
        counts = Counter(i+j for i, j in product(range(L), repeat=2))
        tent = lambda s: max(0, L-4*abs(s))
        center = spill = 0
        for s in range(-L//2, L//2):
            x = L-1+s
            if not tent(s):
                continue
            adjacent = counts[x-L]+counts[x+L]
            assert counts[x] == L-abs(s) and adjacent == abs(s)
            center += counts[x]*tent(s)
            spill += adjacent*tent(s)
        transverse = sum(tent(i-L//2) for i in range(L))
        assert 3*spill <= center
        assert Q(center*transverse**3, L**9) >= Q(1, 512)
    print("Stationary tent: six exact triangular counts passed")


def check_translations():
    """Verify translation counts and a Fourier projection using fourth roots."""
    for M in (4, 8, 12):
        sites = list(product(range(M), repeat=3))
        edges = {(i, i, 0, 0, 0) for i in range(M)}
        edges |= {(i, 0, i, 1, 0) for i in range(M)}
        edges |= {(i, i, 0, 0, 1) for i in range(M)}
        ell = M
        overlaps = {}
        for z in sites:
            shifted = {tuple((x[i]+z[i]) % M for i in range(3))+x[3:]
                       for x in edges}
            overlaps[z] = len(edges & shifted)
        assert sum(overlaps.values()) == 3*M*M
        assert ell*sum(2*u > ell for u in overlaps.values()) <= 2*len(edges)**2
        # Fourier squared norms of the spatial permutations of an edge array.
        for k in product(range(4), repeat=3):
            def phase(z):
                return sum(i*j for i, j in zip(k, z)) % 4
            by_phase = Counter()
            for z, count in overlaps.items():
                by_phase[phase(z)] += count
            assert by_phase[1] == by_phase[3]
            norm = 0
            for label in {x[3:] for x in edges}:
                c = Counter(phase(x[:3]) for x in edges if x[3:] == label)
                norm += (c[0]-c[2])**2 + (c[1]-c[3])**2
            assert norm == by_phase[0]-by_phase[2]
            assert norm <= sum(overlaps.values())
    print("Cut translations: 192 Fourier autocorrelation checks passed")


def check_bessel():
    # Coefficients of the differential identity
    # lambda*(A-A'') = (2*nu+1)*A' for A=lambda^(-nu)*I_nu.
    for nu in range(1, 12):
        coeff = lambda j: Q(1, 4**j*factorial(j)*factorial(j+nu))
        for j in range(16):
            assert (coeff(j)-(2*j+2)*(2*j+1)*coeff(j+1)
                    == (2*nu+1)*(2*j+2)*coeff(j+1))
    print("Single-link integral: 176 coefficient checks passed")


def check_anchor():
    count = 0
    for P, x, y, r in product((16, 24, 32), (Q(1, 3), Q(9, 10)),
                               (Q(1, 2), Q(4, 5)), (Q(1, 4), Q(3, 4))):
        B = lambda t: 5+sum(z**t+z**(P-t) for z in (x, y))
        D = [B(i)+B(i+2)-2*B(i+1) for i in range(P//2)]
        for i in range(len(D)-1):
            for s in range(i+1):
                ratio = D[s+1]/D[s]
                assert (max(0, ratio-r)*ratio**(i-s)*D[s]
                        <= max(0, D[i+1]-r*D[i]))
                count += 1
    print("Fixed anchor:", count, "exact earlier-ratio tests passed")


if __name__ == "__main__":
    check_patch()
    check_tents()
    check_translations()
    check_bessel()
    check_anchor()
