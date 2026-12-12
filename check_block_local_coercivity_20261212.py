#!/usr/bin/env python3
"""Checker for Balaban-Block-Local-Coercivity-2026-12-12.md (piece P4d).

Ingredients of: plaquette-small backgrounds (no global gauge condition) give
    inf spec F_U >= (sqrt(lambda_0) - K (d-1)(2l+4L) eps)_+^2 - (d/2)(pi L / l)^2 S.

 1. 1D partition of unity on a ring: sum_k phi_k^2 = 1 and sum_k phi_k(t) phi_k(t') >= cos(pi|t-t'|/2l).
 2. Row sums of the block-norm matrix of F_U are at most S = 8(d-1) + 4d + alpha.
 3. IMS identity  F_U = sum_j chi_j F_U chi_j + E/2  exactly, with |E| <= d (pi L/l)^2 S.
 4. Comb-tree axial gauge on a cube of side s: every link has |Ad(U)-I| <= (d-1) s eps,
    eps = max plaquette |Ad(U_p)-I|, on backgrounds that are plaquette-small but not link-small.
 5. Explicit thresholds for d = 4, L = 2, alpha = 1, and the eps^{2/3} rate.
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_one_form_coercivity_20261212 import Box, Ad, su2, operators, F_of, opnorm  # noqa: E402


def phi(k, t, l, N):
    """k-th bump on the ring Z_N: cos(pi (t - k l)/(2 l)) for circular distance < l, else 0."""
    dd = (t - k * l) % N
    if dd > N / 2:
        dd -= N
    return math.cos(math.pi * dd / (2 * l)) if abs(dd) <= l else 0.0


def check_partition():
    print("1. 1D partition of unity:")
    for l, N in ((4, 12), (5, 15), (9, 27)):
        K = N // l
        for t in range(N):
            assert abs(sum(phi(k, t, l, N) ** 2 for k in range(K)) - 1) < 1e-12
            for t2 in range(N):
                dist = min((t - t2) % N, (t2 - t) % N)
                if dist <= l:
                    s = sum(phi(k, t, l, N) * phi(k, t2, l, N) for k in range(K))
                    assert s >= math.cos(math.pi * dist / (2 * l)) - 1e-12
        print(f"   l={l} N={N}: sum phi^2 = 1 and overlap >= cos(pi|t-t'|/2l): OK")


def block_abs(H, n):
    A = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            A[i, j] = opnorm(H[3 * i:3 * i + 3, 3 * j:3 * j + 3])
    return A


def check_rowsum_and_ims(rng):
    alpha = 1.0
    print("2./3. row sums and the IMS localization identity:")
    for d, N, L, l in ((2, 12, 2, 4), (3, 8, 2, 4)):
        box = Box(d, N, L)
        U = {lk: su2(rng.normal(size=3) * 1.5) for lk in box.links}  # arbitrary, large background
        F = F_of(*operators(box, {lk: Ad(U[lk]) for lk in box.links}), alpha)
        nl = len(box.links)
        A = block_abs(F, nl)
        S = 8 * (d - 1) + 4 * d + alpha
        assert A.sum(axis=1).max() <= S + 1e-9, (A.sum(axis=1).max(), S)
        # range: coupled links have base points within sup-distance 2L
        for i, (x, mu) in enumerate(box.links):
            for j in np.nonzero(A[i] > 1e-12)[0]:
                y = box.links[j][0]
                dist = max(min((a - b) % N, (b - a) % N) for a, b in zip(x, y))
                assert dist <= 2 * L
        K1 = N // l
        chis = []
        for ks in itertools.product(range(K1), repeat=d):
            c = np.array([np.prod([phi(k, x[i], l, N) for i, k in enumerate(ks)]) for (x, mu) in box.links])
            chis.append(np.repeat(c, 3))
        assert np.allclose(sum(c ** 2 for c in chis), 1)
        loc = sum((c[:, None] * F) * c[None, :] for c in chis)
        E = 2 * (F - loc)
        Eb = d * (math.pi * L / l) ** 2 * S
        nE = opnorm(E)
        assert nE <= Eb + 1e-9
        print(f"   d={d} N={N} L={L} l={l}: max row sum {A.sum(axis=1).max():.2f} <= S = {S:.0f}; "
              f"range <= 2L; |E| = {nE:.3f} <= d(pi L/l)^2 S = {Eb:.1f}")


def comb_gauge_links(box, U, c, s):
    """Fix the comb-tree axial gauge on the cube c + {0..s}^d; return max |Ad(U^g)-I| over cube links."""
    d = box.d
    g = {}
    for r in itertools.product(range(s + 1), repeat=d):
        z = c
        G = np.eye(2, dtype=complex)
        for mu in range(d):
            for _ in range(r[mu]):
                G = G @ U[(z, mu)]
                z = box.sh(z, mu)
        g[z] = G
    worst = 0.0
    for z in g:
        for mu in range(d):
            z2 = box.sh(z, mu)
            if z2 in g:
                # only links whose both ends are in the cube without wrapping
                if all(0 <= ((z2[i] - c[i]) % box.N) <= s for i in range(d)) and ((z[mu] - c[mu]) % box.N) < s:
                    Ug = g[z] @ U[(z, mu)] @ g[z2].conj().T
                    worst = max(worst, opnorm(Ad(Ug) - np.eye(3)))
    return worst


def plaquette_eps(box, U):
    e = 0.0
    for (x, mu, nu) in box.plaqs:
        P = U[(x, mu)] @ U[(box.sh(x, mu), nu)] @ U[(box.sh(x, nu), mu)].conj().T @ U[(x, nu)].conj().T
        e = max(e, opnorm(Ad(P) - np.eye(3)))
    return e


def check_axial(rng):
    print("4. comb-tree axial gauge on a cube: links <= (d-1) s eps for plaquette-small backgrounds:")
    for d, N, s in ((2, 16, 8), (3, 8, 5)):
        box = Box(d, N, 2)
        for trial in range(3):
            # small random gauge-invariant content: U = g(x) exp(small) g(x+mu)^dagger with large random g,
            # plus a flux background in the (0,1) plane, so links are large in the original gauge
            theta = 4 * math.pi / (N * N)
            g = {x: su2(rng.normal(size=3) * 3.0) for x in box.sites}
            U = {}
            for (x, mu) in box.links:
                base = np.eye(2, dtype=complex)
                if mu == 1:
                    base = su2(np.array([0, 0, x[0] * theta]))
                if mu == 0 and x[0] == N - 1:
                    base = su2(np.array([0, 0, -x[1] * theta * N]))
                noise = su2(rng.normal(size=3) * 0.002 * (trial + 1))
                U[(x, mu)] = g[x] @ base @ noise @ g[box.sh(x, mu)].conj().T
            eps = plaquette_eps(box, U)
            worst = comb_gauge_links(box, U, tuple([0] * d), s)
            assert worst <= (d - 1) * s * eps + 1e-12
            print(f"   d={d} N={N} s={s}: eps={eps:.4f}, max link in comb gauge = {worst:.4f} <= (d-1) s eps = {(d-1)*s*eps:.4f}")


def floor(d, L, alpha, l, eps):
    lam0 = min(4 * math.sin(math.pi / (2 * L)) ** 2, alpha / L)
    R = (d + 1) * (L - 1)
    K = math.sqrt(2 * (d - 1) + d + alpha * R * R)
    S = 8 * (d - 1) + 4 * d + alpha
    return max(0.0, math.sqrt(lam0) - K * (d - 1) * (2 * l + 4 * L) * eps) ** 2 - 0.5 * d * (math.pi * L / l) ** 2 * S


def best_floor(eps, d=4, L=2, alpha=1.0, lmax=30000):
    return max((floor(d, L, alpha, l, eps), l) for l in range(4 * L + 1, lmax))


def check_thresholds():
    print("5. explicit floor for d=4, L=2, alpha=1 (lambda_0 = 1/2), best l >= 4L+1:")
    rows = {}
    for eps in (1e-4, 3e-5, 1e-6, 1e-7, 1e-8):
        rows[eps] = best_floor(eps)
        print(f"   eps={eps:.0e}: floor {rows[eps][0]:+.4f} at l = {rows[eps][1]}  (deficit {0.5-rows[eps][0]:.4f})")
    assert rows[1e-4][0] <= 0 < rows[3e-5][0]
    lo, hi = 1e-6, 1e-3
    for _ in range(50):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if best_floor(mid, lmax=3000)[0] > 0 else (lo, mid)
    assert 5e-5 < lo < 7e-5, lo
    print(f"   floor is positive for eps < {lo:.2e}")
    r = (0.5 - rows[1e-8][0]) / (0.5 - rows[1e-7][0])
    assert abs(r - 10 ** (-2 / 3)) < 0.05, r
    print(f"   deficit ratio for eps 1e-7 -> 1e-8: {r:.3f} (eps^(2/3) predicts {10**(-2/3):.3f}): OK")


def main():
    rng = np.random.default_rng(11)
    check_partition()
    check_rowsum_and_ims(rng)
    check_axial(rng)
    check_thresholds()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
