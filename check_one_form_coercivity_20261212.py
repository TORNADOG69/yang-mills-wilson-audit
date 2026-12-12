#!/usr/bin/env python3
"""Checker for Balaban-One-Form-Coercivity-Small-Field-2026-12-12.md (piece P4c).

Operator on adjoint 1-forms a(x, mu) in R^3 over a periodic box Z^d_N, block size L:
    F_U(a) = |d_U a|^2 + |delta_U a|^2 + alpha |Q_U a|^2
with the covariant curl of P4b, the covariant divergence delta_U = (d_U^{(0)})^T, and Q_U the
straight-line path average of P1 with every term parallel-transported to its block corner.

Checks
 1. Free case U = 1: |da|^2 + |delta a|^2 = <a, -Delta a> (lattice Hodge), and
    inf spec F_1 >= min(c_L, alpha/L) (piece P1, corollary 2).
 2. Gauge covariance: F_{gU} is unitarily equivalent to F_U (same spectrum) for random large g.
 3. Norm bounds |d_U - d| <= sqrt(2(d-1)) delta, |delta_U - delta| <= sqrt(d) delta,
    |Q_U - Q| <= R delta with R = (L-1)(d+1), where delta = max_l |Ad(U_l) - I|.
 4. Theorem: inf spec F_U >= (sqrt(lambda) - K delta)_+^2, K = sqrt(2(d-1) + d + alpha R^2),
    on random link-small backgrounds, each hidden by a large random gauge transform.
 5. Weak point of the hypothesis: one flux quantum on an N x N torus has every plaquette within
    O(1/N^2) of 1, but a gauge-invariant holonomy forces some link to be >= 1/N in every gauge.
    So "link-small in some gauge" is strictly stronger than "plaquette-small"; the operator stays
    coercive there, the proved floor does not see it. Balaban's block-local gauges are for this.
"""
import itertools
import numpy as np

SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def su2(v):
    th = np.linalg.norm(v)
    if th < 1e-15:
        return np.eye(2, dtype=complex)
    n = v / th
    return np.cos(th / 2) * np.eye(2) + 1j * np.sin(th / 2) * sum(n[i] * SIG[i] for i in range(3))


def Ad(U):
    return np.array([[0.5 * np.trace(SIG[i] @ U @ SIG[j] @ U.conj().T).real for j in range(3)] for i in range(3)])


class Box:
    def __init__(self, d, N, L):
        self.d, self.N, self.L = d, N, L
        self.sites = list(itertools.product(range(N), repeat=d))
        self.sidx = {s: i for i, s in enumerate(self.sites)}
        self.links = [(s, mu) for s in self.sites for mu in range(d)]
        self.lidx = {l: i for i, l in enumerate(self.links)}
        self.plaqs = [(s, mu, nu) for s in self.sites for mu in range(d) for nu in range(mu + 1, d)]

    def sh(self, s, mu, k=1):
        s = list(s)
        s[mu] = (s[mu] + k) % self.N
        return tuple(s)


def operators(box, AdU):
    """AdU: dict link -> 3x3. Returns D1 (curl), D0 (gradient), Q (averaging) as dense arrays."""
    d, N, L = box.d, box.N, box.L
    nl, ns, npl = len(box.links), len(box.sites), len(box.plaqs)
    I3 = np.eye(3)
    D1 = np.zeros((3 * npl, 3 * nl))
    for k, (x, mu, nu) in enumerate(box.plaqs):
        l1, l2 = box.lidx[(x, mu)], box.lidx[(box.sh(x, mu), nu)]
        l3, l4 = box.lidx[(box.sh(x, nu), mu)], box.lidx[(x, nu)]
        r = slice(3 * k, 3 * k + 3)
        D1[r, 3 * l1:3 * l1 + 3] += I3
        D1[r, 3 * l2:3 * l2 + 3] += AdU[(x, mu)]
        D1[r, 3 * l3:3 * l3 + 3] -= AdU[(x, nu)]
        D1[r, 3 * l4:3 * l4 + 3] -= I3
    D0 = np.zeros((3 * nl, 3 * ns))
    for k, (x, mu) in enumerate(box.links):
        r = slice(3 * k, 3 * k + 3)
        j = box.sidx[box.sh(x, mu)]
        i = box.sidx[x]
        D0[r, 3 * j:3 * j + 3] += AdU[(x, mu)]
        D0[r, 3 * i:3 * i + 3] -= I3
    # averaging: transport to block corner c along the axial tree (direction 0 first, then 1, ...)
    nb = (N // L) ** d
    blocks = list(itertools.product(range(N // L), repeat=d))
    Q = np.zeros((3 * nb * d, 3 * nl))
    norm = L ** (-d / 2) / L
    for b, y in enumerate(blocks):
        c = tuple(L * yi for yi in y)
        T = {c: I3}
        for r_ in itertools.product(range(L), repeat=d):
            z = c
            M = I3
            for mu in range(d):
                for _ in range(r_[mu]):
                    M = M @ AdU[(z, mu)]
                    z = box.sh(z, mu)
            T[z] = M
        for mu in range(d):
            row = slice(3 * (b * d + mu), 3 * (b * d + mu) + 3)
            for x in T:
                M = T[x]
                z = x
                for j in range(L):
                    l = box.lidx[(z, mu)]
                    Q[row, 3 * l:3 * l + 3] += norm * M
                    M = M @ AdU[(z, mu)]
                    z = box.sh(z, mu)
    return D1, D0, Q


def F_of(D1, D0, Q, alpha):
    return D1.T @ D1 + D0 @ D0.T + alpha * Q.T @ Q


def random_gauge(box, rng, scale):
    return {s: su2(rng.normal(size=3) * scale) for s in box.sites}


def link_field(box, rng, delta_target):
    """Links U = exp(i v.sigma/2) with |Ad(U)-I| <= delta_target (|Ad - I| = 2 sin(th/2))."""
    th_max = 2 * np.arcsin(min(1.0, delta_target / 2))
    U = {}
    for l in box.links:
        v = rng.normal(size=3)
        v *= th_max * rng.uniform(0, 1) / np.linalg.norm(v)
        U[l] = su2(v)
    return U


def gauge_transform(box, U, g):
    return {(x, mu): g[x] @ U[(x, mu)] @ g[box.sh(x, mu)].conj().T for (x, mu) in box.links}


def lam_min(F):
    return float(np.linalg.eigvalsh(F)[0])


def opnorm(A):
    return float(np.linalg.norm(A, 2))


def delta_of(box, U):
    return max(opnorm(Ad(U[l]) - np.eye(3)) for l in box.links)


def main():
    rng = np.random.default_rng(7)
    alpha = 1.0
    cases = [(2, 6, 2), (2, 6, 3), (3, 4, 2)]
    print("1. free case:")
    for d, N, L in cases:
        box = Box(d, N, L)
        one = {l: np.eye(3) for l in box.links}
        D1, D0, Q = operators(box, one)
        hodge = D1.T @ D1 + D0 @ D0.T
        # minus lattice Laplacian on each component
        lap = np.zeros_like(hodge)
        for k, (x, mu) in enumerate(box.links):
            lap[3 * k:3 * k + 3, 3 * k:3 * k + 3] += 2 * d * np.eye(3)
            for nu in range(d):
                for sgn in (1, -1):
                    k2 = box.lidx[(box.sh(x, nu, sgn), mu)]
                    lap[3 * k:3 * k + 3, 3 * k2:3 * k2 + 3] -= np.eye(3)
        assert np.abs(hodge - lap).max() < 1e-12
        cL = 4 * np.sin(np.pi / (2 * L)) ** 2
        lam = min(cL, alpha / L)
        lm = lam_min(F_of(D1, D0, Q, alpha))
        print(f"   d={d} N={N} L={L}: Hodge = -Laplacian OK; inf spec F_1 = {lm:.6f} >= min(c_L, alpha/L) = {lam:.6f}")
        assert lm >= lam - 1e-10
        assert opnorm(Q) <= 1 + 1e-12

    print("2. gauge covariance and 3./4. bounds on link-small backgrounds:")
    worst = 0.0
    for d, N, L in cases:
        box = Box(d, N, L)
        one = {l: np.eye(3) for l in box.links}
        F1parts = operators(box, one)
        cL = 4 * np.sin(np.pi / (2 * L)) ** 2
        lam = min(cL, alpha / L)
        R = (L - 1) * (d + 1)
        K = np.sqrt(2 * (d - 1) + d + alpha * R ** 2)
        for dt in (0.01, 0.03, 0.06, 0.12):
            U = link_field(box, rng, dt)
            AdU = {l: Ad(U[l]) for l in box.links}
            delta = max(opnorm(AdU[l] - np.eye(3)) for l in box.links)
            D1, D0, Q = operators(box, AdU)
            assert opnorm(D1 - F1parts[0]) <= np.sqrt(2 * (d - 1)) * delta + 1e-12
            assert opnorm(D0 - F1parts[1]) <= np.sqrt(d) * delta + 1e-12
            assert opnorm(Q - F1parts[2]) <= R * delta + 1e-12
            F = F_of(D1, D0, Q, alpha)
            lm = lam_min(F)
            g = random_gauge(box, rng, 3.0)
            Ug = gauge_transform(box, U, g)
            Fg = F_of(*operators(box, {l: Ad(Ug[l]) for l in box.links}), alpha)
            ev, evg = np.linalg.eigvalsh(F), np.linalg.eigvalsh(Fg)
            assert np.abs(ev - evg).max() < 1e-9, np.abs(ev - evg).max()
            bound = max(0.0, np.sqrt(lam) - K * delta) ** 2
            assert lm >= bound - 1e-10
            worst = max(worst, bound / lm if lm > 0 else 0)
            print(f"   d={d} N={N} L={L} delta={delta:.4f}: inf spec F_U = {lm:.5f}, proved floor = {bound:.5f}, "
                  f"spectra of U and gU agree to {np.abs(ev-evg).max():.1e}")
    print(f"   largest floor/true ratio seen: {worst:.3f}")

    print("5. one flux quantum on an N x N torus: plaquettes O(1/N^2), but some link is >= 1/N in every gauge:")
    d, L = 2, 2
    for N in (6, 10, 14):
        box = Box(d, N, L)
        theta = 4 * np.pi / (N * N)  # one quantum: total su(2) angle 4 pi, so the torus holonomy is trivial
        U = {}
        for (x, mu) in box.links:
            if mu == 0:
                ph = -x[1] * theta * N if x[0] == N - 1 else 0.0
                U[(x, mu)] = su2(np.array([0, 0, ph]))
            else:
                U[(x, mu)] = su2(np.array([0, 0, x[0] * theta]))
        eps = max(opnorm(Ad(U[(x, 0)] @ U[(box.sh(x, 0), 1)] @ U[(box.sh(x, 1), 0)].conj().T
                            @ U[(x, 1)].conj().T) - np.eye(3)) for x in box.sites)
        # gauge-invariant holonomy of the square [0, N/2]^2, boundary has 2N links
        h = N // 2
        W = np.eye(2, dtype=complex)
        z = (0, 0)
        for mu, sgn in ((0, 1), (1, 1), (0, -1), (1, -1)):
            for _ in range(h):
                if sgn > 0:
                    W = W @ U[(z, mu)]
                    z = box.sh(z, mu)
                else:
                    z = box.sh(z, mu, -1)
                    W = W @ U[(z, mu)].conj().T
        hol = opnorm(Ad(W) - np.eye(3))
        lower = hol / (2 * N)  # |Ad(prod) - I| <= sum of |Ad(U_l) - I| over the 2N links, in any gauge
        K = np.sqrt(2 * (d - 1) + d + alpha * ((L - 1) * (d + 1)) ** 2)
        lam = min(4 * np.sin(np.pi / (2 * L)) ** 2, alpha / L)
        line = (f"   N={N}: max plaquette |Ad(U_p)-I| = {eps:.4f}, |Ad(holonomy of N/2 square)-I| = {hol:.3f}, "
                f"so every gauge has a link with delta >= {lower:.4f} (= {lower/eps:.2f} x eps)")
        assert hol > 1.9 and lower / eps > N / (4 * np.pi) * 0.9
        if N == 6:
            lm = lam_min(F_of(*operators(box, {l: Ad(U[l]) for l in box.links}), alpha))
            line += f"; true inf spec F_U = {lm:.3f}, floor needs delta < {np.sqrt(lam)/K:.4f}"
            assert lm > 0.5
        print(line)
    s0, K4 = np.sqrt(0.5), np.sqrt(35.0)
    f = lambda t: (s0 - K4 * t) ** 2 / 8 - 12 * t
    assert f(0.0047) > 0 and f(0.0049) < 0
    print("6. corollary threshold for d=4, L=2, alpha=1: positive floor for delta < 0.0047 (root 0.00480): OK")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
