#!/usr/bin/env python3
"""Checker for Open-Estimates-Are-The-Gap-2026-12-12.md.

Free real scalar of mass m in a periodic box of side P (reference units),
momenta k = 2*pi*n/P, energies omega(k) = sqrt(m^2 + |k|^2).

PR #17 covering test: sample a Fock state i with probability
pi_i = exp(-P E_i)/Z, let K_i be the momentum differences P_j - P_i over
states j with a/2 < E_j - E_i < M, and r_i = sup_{k in D} dist(k, K_i)
for the annulus D = {a <= |k| <= b}. All momenta that matter satisfy
|k| < M < pi, so no wrapping on the torus is needed.

Checks:
 1. Gapped side (m > sqrt(M^2-b^2)): from the vacuum, every state with
    energy < M has |K| <= sqrt(M^2-m^2), so r_vac >= b - sqrt(M^2-m^2) > 0.
    We verify this by enumerating every Fock state with energy < M (any
    particle number n with n*m < M), and confirm Pr(vacuum) -> 1.
    Hence the covering probability at small eta tends to 0.
 2. Light side (m < sqrt(M^2-b^2)): adding one particle of momentum k is
    a transition from every state, so K_i contains the whole grid
    {k : a/2 < omega(k) < M} for every i, and r_i <= sqrt(3)*pi/P.
    The covering probability is exactly 1 once P is large.
 3. PR #15 identity: a saving delta in L(M) <= M^3/(6 pi^2) is the same as
    m >= M sqrt(1-(1-delta)^(2/3)); checked both ways on a grid.
"""
import itertools
import math
import numpy as np
from scipy.spatial import cKDTree

M, A, B = 1.0, 0.25, 0.5          # PR #17's example parameters
THRESH = math.sqrt(M * M - B * B)  # sqrt(3)/2


def modes(P, kmax):
    nmax = int(math.ceil(kmax * P / (2 * math.pi)))
    r = np.arange(-nmax, nmax + 1)
    n = np.array(np.meshgrid(r, r, r, indexing="ij")).reshape(3, -1).T
    k = 2 * math.pi * n / P
    k = k[np.linalg.norm(k, axis=1) <= kmax]
    return k


def log_prob_vacuum(m, P):
    # log Pr(vacuum) = sum_k log(1 - exp(-P omega_k)); truncate at P*omega > 60
    kmax = math.sqrt(max((60.0 / P) ** 2 - m * m, 0.0)) + 1e-9
    k = modes(P, kmax)
    w = np.sqrt(m * m + (k * k).sum(1))
    return float(np.log1p(-np.exp(-P * w)).sum())


def annulus_samples(nr=40, nang=4000, seed=0):
    rng = np.random.default_rng(seed)
    d = rng.normal(size=(nang, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    radii = np.linspace(A, B, nr)
    return (radii[:, None, None] * d[None, :, :]).reshape(-1, 3)


def vacuum_targets(m, P):
    """All total momenta of Fock states with a/2 < E < M (any particle number)."""
    kmax = math.sqrt(max(M * M - m * m, 0.0))
    k1 = modes(P, kmax + 1e-12)
    w1 = np.sqrt(m * m + (k1 * k1).sum(1))
    keep = w1 < M
    k1, w1 = k1[keep], w1[keep]
    out = [k1[w1 > A / 2]]
    # multi-particle states: total energy >= n*m, so need n*m < M
    nmax = int(M // m) if m > 0 else 0
    if nmax >= 2:
        # enumerate unordered multisets of up to nmax particles with E < M
        idx = range(len(k1))
        for nparts in range(2, nmax + 1):
            for comb in itertools.combinations_with_replacement(idx, nparts):
                e = w1[list(comb)].sum()
                if A / 2 < e < M:
                    out.append(k1[list(comb)].sum(0)[None, :])
    return np.vstack(out) if out else np.zeros((0, 3))


def sup_dist(points, targets):
    if len(targets) == 0:
        return float("inf")
    d, _ = cKDTree(targets).query(points)
    return float(d.max())


def main():
    D = annulus_samples()
    print(f"PR #17 test with M={M}, a={A}, b={B}; threshold sqrt(M^2-b^2)={THRESH:.4f}\n")

    print("1. gapped side")
    for m in (0.9, 0.95):
        gap_lb = B - math.sqrt(M * M - m * m)
        assert gap_lb > 0
        for P in (8, 16, 32, 64):
            T = vacuum_targets(m, P)
            r0 = sup_dist(D, T)
            maxK = float(np.linalg.norm(T, axis=1).max()) if len(T) else 0.0
            lpv = log_prob_vacuum(m, P)
            print(f"  m={m} P={P:3d}: |K| max={maxK:.4f} <= {math.sqrt(M*M-m*m):.4f}, "
                  f"r_vac={r0:.4f} >= {gap_lb:.4f}, 1-Pr(vac)={-np.expm1(lpv):.3e}")
            assert maxK <= math.sqrt(M * M - m * m) + 1e-12
            assert r0 >= gap_lb - 1e-9
        assert -np.expm1(log_prob_vacuum(m, 64)) < 1e-15
    print("  covering probability <= 1 - Pr(vacuum) -> 0 for eta < b - sqrt(M^2-m^2)\n")

    print("2. light side")
    for m in (0.0, 0.5, 0.7):
        for P in (16, 32, 64):
            kmax = math.sqrt(M * M - m * m)
            k = modes(P, kmax)
            w = np.sqrt(m * m + (k * k).sum(1))
            T = k[(w > A / 2) & (w < M)]   # one-particle additions, from ANY state
            r = sup_dist(D, T)
            bound = math.sqrt(3) * math.pi / P
            print(f"  m={m} P={P:3d}: sup_D dist to one-particle additions = {r:.4f} "
                  f"<= sqrt(3) pi/P = {bound:.4f}")
            assert r <= bound + 1e-12
    print("  every sampled state covers D at resolution sqrt(3) pi/P, so the probability is 1\n")

    print("3. PR #15 saving <-> mass")
    for delta in np.linspace(0.01, 0.99, 50):
        mstar = M * math.sqrt(1 - (1 - delta) ** (2 / 3))
        for m in np.linspace(0, M, 101):
            L = max(M * M - m * m, 0) ** 1.5 / (6 * math.pi ** 2)
            saves = L <= (1 - delta) * M ** 3 / (6 * math.pi ** 2) + 1e-15
            assert saves == (m >= mstar - 1e-12), (delta, m)
    print("  L(M) <= (1-delta) M^3/(6 pi^2)  iff  m >= M sqrt(1-(1-delta)^(2/3)): OK\n")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
