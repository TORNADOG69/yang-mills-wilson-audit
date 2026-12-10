"""Checks for Wilson-Matched-Energy-Gapless-NoGo-2026-12-10.md.

Free lattice scalar, antiperiodic boundary conditions. For the matched block
energy H_B (block sites and bonds with both ends in the block, normal
ordered) and f0 the softest one-particle state, evaluate the three-particle
visibility ||P_E H_B f0|| restricted to pairs p, q != k0 and the window-lemma
lower bound vis / (2 sqrt(E omega_min)). Massless: visibility tends to a
positive constant and the bound grows like sqrt(L). Massive with E < 3m: the
channel is absent. Also computes the exact chain window quotient by Fock
diagonalization for small L. Numerical evaluation only.
"""
import numpy as np
import scipy.sparse as sps


def chain_modes(L, m):
    k = (2 * np.arange(L) + 1 - L) * np.pi / L
    return k, np.sqrt(m * m + 4 * np.sin(k / 2) ** 2)


def chain_factors(L, b, ks, w, m):
    x0 = L // 2 - b // 2
    B = np.arange(x0, x0 + b)
    ph = lambda xs: np.exp(1j * np.outer(xs, ks))
    facs = [(0.5, -1j * np.sqrt(w / (2 * L)) * ph(B))]
    facs.append((0.5, (ph(B[1:]) - ph(B[:-1])) / np.sqrt(2 * L * w)))
    if m > 0:
        facs.append((0.5 * m * m, ph(B) / np.sqrt(2 * L * w)))
    return facs


def cube_factors(L, b, K, w, m):
    V = L ** 3
    x0 = L // 2 - b // 2
    r = np.arange(x0, x0 + b)
    sites = np.array(np.meshgrid(r, r, r, indexing="ij")).reshape(3, -1).T
    ph = lambda X: np.exp(1j * X @ K.T)
    facs = [(0.5, -1j * np.sqrt(w / (2 * V)) * ph(sites))]
    for d in range(3):
        nb = sites.copy()
        nb[:, d] += 1
        ins = np.isin(nb[:, d], r)
        facs.append((0.5, (ph(nb[ins]) - ph(sites[ins])) / np.sqrt(2 * V * w)))
    if m > 0:
        facs.append((0.5 * m * m, ph(sites) / np.sqrt(2 * V * w)))
    return facs


def pair_visibility(facs, w, w0, E, chunk=800):
    tot = 0.0
    for i in range(0, len(w), chunk):
        Cb = sum(a * F[:, i:i + chunk].conj().T @ F.conj() for a, F in facs)
        mask = (w[i:i + chunk, None] + w[None, :] + w0) <= E
        tot += np.sum(np.abs(Cb[mask]) ** 2)
    return np.sqrt(2 * tot)


def chain_bound(L, b, E, m=0.0):
    k, om = chain_modes(L, m)
    i0 = np.argmin(om)
    w0 = om[i0]
    keep = np.where((om <= E - w0) & (np.arange(L) != i0))[0]
    vis = pair_visibility(chain_factors(L, b, k[keep], om[keep], m), om[keep], w0, E)
    return vis, vis / (2 * np.sqrt(E * w0))


def cube_bound(L, b, E, m=0.0):
    k1 = (2 * np.arange(L) + 1 - L) * np.pi / L
    KX, KY, KZ = np.meshgrid(k1, k1, k1, indexing="ij")
    s = lambda q: 4 * np.sin(q / 2) ** 2
    om = np.sqrt(m * m + s(KX) + s(KY) + s(KZ)).ravel()
    ks = np.stack([KX.ravel(), KY.ravel(), KZ.ravel()], 1)
    i0 = np.argmin(om)
    w0 = om[i0]
    keep = np.where((om <= E - w0) & (np.arange(len(om)) != i0))[0]
    vis = pair_visibility(cube_factors(L, b, ks[keep], om[keep], m), om[keep], w0, E)
    return vis, vis / (2 * np.sqrt(E * w0))


def chain_exact_quotient(L, b, E, m=0.0):
    """Exact window quotient of normal-ordered H_B on the Fock window."""
    k, om = chain_modes(L, m)
    keep = np.where(om <= E)[0]
    ks, w = k[keep], om[keep]
    K = len(w)
    facs = chain_factors(L, b, ks, w, m)
    A = sum(2 * a * F.conj().T @ F for a, F in facs)          # a^dag_k a_q
    C = sum(a * F.conj().T @ F.conj() for a, F in facs)       # a^dag_k a^dag_q
    states = []

    def rec(i, cur, en):
        if i == K:
            states.append(tuple(cur))
            return
        n = 0
        while en + n * w[i] <= E + 1e-12:
            rec(i + 1, cur + [n], en + n * w[i])
            n += 1
    rec(0, [], 0.0)
    states = [s for s in states if sum(s) > 0]
    idx = {s: i for i, s in enumerate(states)}
    rows, cols, vals = [], [], []
    for i, s in enumerate(states):
        for p in range(K):
            if s[p]:
                for q in range(K):
                    t = list(s); amp = np.sqrt(t[p]); t[p] -= 1; amp *= np.sqrt(t[q] + 1); t[q] += 1
                    j = idx.get(tuple(t))
                    if j is not None:
                        rows.append(j); cols.append(i); vals.append(A[q, p] * amp)
        for p in range(K):
            for q in range(K):
                t = list(s); amp = np.sqrt(t[q] + 1); t[q] += 1; amp *= np.sqrt(t[p] + 1); t[p] += 1
                j = idx.get(tuple(t))
                if j is not None:
                    rows += [j, i]; cols += [i, j]; vals += [C[p, q] * amp, np.conj(C[p, q]) * amp]
    n = len(states)
    M = sps.csr_matrix((vals, (rows, cols)), shape=(n, n)).toarray()
    assert np.allclose(M, M.conj().T)
    G = np.array([np.dot(s, w) for s in states])
    T = M / np.sqrt(np.outer(G, G))
    return max(abs(np.linalg.eigvalsh(T)))


if __name__ == "__main__":
    E = 1.2
    Ls = (64, 256, 1024, 4096, 16384)
    massless = [chain_bound(L, 4, E) for L in Ls]
    for L, (v, bd) in zip(Ls, massless):
        print(f"chain m=0 L={L}: visibility {v:.4f}, lemma bound {bd:.3f}")
    assert abs(massless[-1][0] - massless[-2][0]) < 1e-3 and massless[-1][0] > 0.1
    assert massless[-1][1] > 3.3 and abs(massless[-1][1] / massless[-2][1] - 2) < 0.01
    assert all(chain_bound(L, 4, E, m=0.5)[0] == 0 for L in Ls)   # E < 3m: no channel

    cube = [cube_bound(L, 2, 1.6) for L in (16, 32, 48)]
    for L, (v, bd) in zip((16, 32, 48), cube):
        print(f"cube m=0 L={L}: visibility {v:.4f}, lemma bound {bd:.4f}")
    assert cube[0][0] < cube[1][0] < cube[2][0] and cube[2][1] > 3.5 * cube[0][1]

    exact = []
    for L in (16, 24, 32):
        R = chain_exact_quotient(L, 4, E)
        exact.append(R)
        assert R >= chain_bound(L, 4, E)[1] - 1e-12
        print(f"chain m=0 L={L}: exact window quotient {R:.4f}")
    for L in (16, 32, 48):
        R = chain_exact_quotient(L, 4, E, m=0.5)
        print(f"chain m=0.5 L={L}: exact window quotient {R:.4f}")
        assert 0.7 < R < 0.85
    print("massless visibility converges and the bound grows like sqrt(L); all checks pass")
