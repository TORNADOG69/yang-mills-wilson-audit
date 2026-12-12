#!/usr/bin/env python3
"""Checker for Shifted-Ratio-Strong-Coupling-2026-12-12.md.

1. Injectivity length of the shifted lattice Gamma_1 = <P e_1, P e_2, P e_3, P e_0 + e_1>:
   every nonzero vector has sup-norm >= P (so any set of lattice diameter < P lifts injectively).
2. A link-connected set of n plaquettes has vertex sup-diameter <= n (random growth test, d = 4).
3. SU(2) Wilson character coefficients a_r(beta) = I_{2r+1}(beta)/I_1(beta) and the polymer
   bound eps(beta) = sum_{r>=1/2} d_r^2 a_r(beta); eps <= beta*exp(beta) on the grid.
4. Falsification test of the bookkeeping: in two dimensions there are no small closed surfaces,
   so Z_1 = Z_0 exactly. Checked by brute force for Z_2 gauge fields on
   P x P tori with and without the shift.
5. Control: in three dimensions the shift does change Z (P = 2, Z_2), so test 4 is not vacuous.
6. An explicit radius: counting constants for link-connected plaquette sets in d = 4 and the
   resulting beta_0 at which the Kotecky-Preiss criterion of the note holds.
The leading wrapping-tube rate 4|log u|, u = a_{1/2}(beta), is printed for reference.
"""
import itertools
import math
import numpy as np
from scipy.special import iv


def check_injectivity():
    for P in range(2, 41):
        best = None
        R = 3
        for c in itertools.product(range(-R, R + 1), repeat=4):
            if not any(c):
                continue
            v = np.array([P * c[3], P * c[0] + c[3], P * c[1], P * c[2]])
            s = int(np.abs(v).max())
            best = s if best is None else min(best, s)
        assert best == P, (P, best)
    print("1. shifted lattice: shortest nonzero vector has sup-norm exactly P, P = 2..40: OK")


def plaquettes_at(v, d):
    out = []
    for mu in range(d):
        for nu in range(mu + 1, d):
            out.append((tuple(v), mu, nu))
    return out


def plaq_links(p):
    v, mu, nu = p
    v = np.array(v)
    e = np.eye(len(v), dtype=int)
    return [(tuple(v), mu), (tuple(v + e[mu]), nu), (tuple(v + e[nu]), mu), (tuple(v), nu)]


def plaq_vertices(p):
    v, mu, nu = p
    v = np.array(v)
    e = np.eye(len(v), dtype=int)
    return [v, v + e[mu], v + e[nu], v + e[mu] + e[nu]]


def check_diameter(trials=300, d=4, seed=1):
    rng = np.random.default_rng(seed)
    for _ in range(trials):
        n = int(rng.integers(1, 40))
        start = (tuple([0] * d), 0, 1)
        S = [start]
        Sset = {start}
        while len(S) < n:
            p = S[int(rng.integers(len(S)))]
            # neighbours sharing a link
            l = plaq_links(p)[int(rng.integers(4))]
            x, mu = l
            cands = []
            for nu in range(d):
                if nu == mu:
                    continue
                for sgn in (0, -1):
                    w = np.array(x)
                    w[nu] += sgn
                    a, b = sorted((mu, nu))
                    q = (tuple(w), a, b)
                    if (x, mu) in plaq_links(q):
                        cands.append(q)
            q = cands[int(rng.integers(len(cands)))]
            if q not in Sset:
                Sset.add(q)
                S.append(q)
        V = np.array([v for p in S for v in plaq_vertices(p)])
        diam = int((V.max(0) - V.min(0)).max())
        assert diam <= n, (n, diam)
    print(f"2. {trials} random link-connected plaquette sets in d=4: vertex sup-diameter <= n: OK")


def check_characters():
    print("3. SU(2) coefficients a_r = I_{2r+1}/I_1 and eps = sum d_r^2 a_r:")
    for beta in (0.05, 0.1, 0.2, 0.4, 0.8):
        a = [iv(2 * r + 1, beta) / iv(1, beta) for r in np.arange(0.5, 30, 0.5)]
        eps = sum((2 * r + 1) ** 2 * ar for r, ar in zip(np.arange(0.5, 30, 0.5), a))
        u = a[0]
        print(f"   beta={beta:4.2f}: u=a_1/2={u:.5f} (beta/4={beta/4:.5f}), eps={eps:.5f}, "
              f"tube rate 4|log u|={4*abs(math.log(u)):.3f}")
        assert eps <= beta * math.exp(beta) + 1e-12


def z2_partition_2d(P, shift, beta):
    # Z_2 gauge field on a P x P square-lattice torus whose time identification is
    # (t + P, x) ~ (t, x + shift). Sites indexed by (t, x) with 0<=t,x<P.
    sites = [(t, x) for t in range(P) for x in range(P)]
    idx = {s: i for i, s in enumerate(sites)}

    def wrap(t, x):
        while t >= P:
            t -= P
            x += shift
        while t < 0:
            t += P
            x -= shift
        return (t, x % P)

    links = [(s, mu) for s in sites for mu in (0, 1)]
    lidx = {l: i for i, l in enumerate(links)}
    plaqs = []
    for (t, x) in sites:
        a = lidx[((t, x), 0)]
        b = lidx[(wrap(t + 1, x), 1)]
        c = lidx[(wrap(t, x + 1), 0)]
        d = lidx[((t, x), 1)]
        plaqs.append((a, b, c, d))
    nl = len(links)
    cfg = ((np.arange(2 ** nl)[:, None] >> np.arange(nl)[None, :]) & 1) * -2 + 1
    act = np.zeros(2 ** nl)
    for (a, b, c, d) in plaqs:
        act += cfg[:, a] * cfg[:, b] * cfg[:, c] * cfg[:, d]
    return np.exp(beta * act).sum()


def check_2d():
    print("4. two dimensions, Z_2 brute force (shift must not matter):")
    for P in (2, 3):
        for beta in (0.3, 1.0):
            z0 = z2_partition_2d(P, 0, beta)
            z1 = z2_partition_2d(P, 1, beta)
            print(f"   P={P} beta={beta}: Z1/Z0 = {z1/z0:.15f}")
            assert abs(z1 / z0 - 1) < 1e-12


def z2_partition_3d(P, shift, beta, chunk=1 << 20):
    # Z_2 gauge field on a P^3 torus, time identification (t+P, x, y) ~ (t, x+shift, y).
    sites = [(t, x, y) for t in range(P) for x in range(P) for y in range(P)]

    def wrap(t, x, y):
        while t >= P:
            t -= P
            x += shift
        return (t, x % P, y % P)

    links = [(s, mu) for s in sites for mu in range(3)]
    lidx = {l: i for i, l in enumerate(links)}
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    plaqs = []
    for s in sites:
        for mu in range(3):
            for nu in range(mu + 1, 3):
                sm = wrap(*[s[i] + e[mu][i] for i in range(3)])
                sn = wrap(*[s[i] + e[nu][i] for i in range(3)])
                plaqs.append((lidx[(s, mu)], lidx[(sm, nu)], lidx[(sn, mu)], lidx[(s, nu)]))
    nl = len(links)
    total = 0.0
    bits = np.arange(nl)
    for start in range(0, 2 ** nl, chunk):
        n = np.arange(start, min(start + chunk, 2 ** nl))
        cfg = (((n[:, None] >> bits[None, :]) & 1) * -2 + 1).astype(np.int8)
        act = np.zeros(len(n))
        for (a, b, c, d) in plaqs:
            act += cfg[:, a] * cfg[:, b] * cfg[:, c] * cfg[:, d]
        total += np.exp(beta * act).sum()
    return total


def check_3d_control():
    print("5. control: in three dimensions the shift does change Z (P = 2, Z_2 brute force):")
    for beta in (0.2, 0.5):
        z0 = z2_partition_3d(2, 0, beta)
        z1 = z2_partition_3d(2, 1, beta)
        D = 1 - z1 / z0
        print(f"   beta={beta}: 1 - Z1/Z0 = {D:.3e}")
        assert 0 < D < 1


def eps_of_beta(beta):
    rs = np.arange(0.5, 40, 0.5)
    return float(sum((2 * r + 1) ** 2 * iv(2 * r + 1, beta) / iv(1, beta) for r in rs))


def connected_counts(nmax=4, d=4):
    """Number of link-connected plaquette sets of size n containing a fixed plaquette."""
    p0 = ((0,) * d, 0, 1)
    link_to_plaqs = {}

    def plaqs_on_link(l):
        if l in link_to_plaqs:
            return link_to_plaqs[l]
        v, mu = l
        v = np.array(v)
        e = np.eye(d, dtype=int)
        out = []
        for nu in range(d):
            if nu == mu:
                continue
            a, b = min(mu, nu), max(mu, nu)
            out.append((tuple(v), a, b))
            out.append((tuple(v - e[nu]), a, b))
        link_to_plaqs[l] = out
        return out

    def nbrs(p):
        out = set()
        for l in plaq_links(p):
            out.update(plaqs_on_link(l))
        out.discard(p)
        return out

    deg = len(nbrs(p0))
    # Redelmeier-style enumeration of connected sets containing p0
    counts = [0] * (nmax + 1)
    seen = set()
    frontier = {frozenset([p0])}
    counts[1] = 1
    for n in range(2, nmax + 1):
        nxt = set()
        for S in frontier:
            cand = set()
            for p in S:
                cand |= nbrs(p)
            for q in cand - S:
                nxt.add(S | {q})
        frontier = nxt
        counts[n] = len(frontier)
    return deg, counts


def check_explicit_radius():
    print("6. explicit Kotecky-Preiss radius for SU(2), d = 4:")
    deg, counts = connected_counts()
    assert deg == 20, deg
    K0 = 20 * math.e
    for n in range(1, len(counts)):
        assert counts[n] <= K0 ** (n - 1), (n, counts[n])
        print(f"   connected sets of size {n} through a plaquette: {counts[n]} <= (20e)^{n-1} = {K0**(n-1):.0f}")
    eps_max = 1.0 / (22 * 20 * math.e ** 2)
    lo, hi = 1e-6, 1e-2
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if eps_of_beta(mid) < eps_max:
            lo = mid
        else:
            hi = mid
    beta0 = lo
    print(f"   each plaquette shares a link with {deg} others; eps_max = 1/(22*20*e^2) = {eps_max:.4e}")
    print(f"   beta_0 (eps(beta_0) = eps_max) = {beta0:.4e}")
    for beta in (1e-5, 5e-5, 1e-4, 2e-4):
        a = math.log(eps_max / eps_of_beta(beta))
        print(f"   beta={beta:.0e}: proved rate a >= log(eps_max/eps) = {a:.3f}, "
              f"leading tube guess 4|log u| = {4*abs(math.log(iv(2, beta)/iv(1, beta))):.2f}")
        assert a > 0
    assert 2.5e-4 < beta0 < 3.5e-4


def main():
    check_injectivity()
    check_diameter()
    check_characters()
    check_2d()
    check_3d_control()
    check_explicit_radius()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
