#!/usr/bin/env python3
"""Checker for Gaussian-RG-Step-Averaged-Links-2026-12-12.md (NumPy only, about 30 s).

M(K): covariance symbol (units 4/beta) of the averaged coarse curl F' = Phi F, block H, at coarse momentum K.
Gaussian effective coarse action = (beta/4) <F', M^+ F'> on coarse exact 2-forms.
  1. normalization: mean over K of M_00 equals <phi_H, Pi phi_H> from #59
  2. Bianchi: M(K) lives on im d'(K) (leak ~ 1e-14)
  3. Schur bound behind M <= 1: row sums H^2, column sums 1/H^2
  4. spectrum of M on im d'(K): max 1 (reached as K->0), min at K=(pi,pi,pi,pi) (no random K goes lower)
  5. kernel of (effective - coarse Maxwell) on a coarse torus decays exponentially (H=2)
"""
import itertools
import numpy as np

PL = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def dhat(q):
    D = np.zeros((6, 4), complex)
    for a, (m, n) in enumerate(PL):
        D[a, n] += q[m]; D[a, m] -= q[n]
    return D


def proj_im(D):
    U, s, _ = np.linalg.svd(D, full_matrices=False)
    U = U[:, s > 1e-10*max(1, s.max())]
    return U@U.conj().T, U


def M_of_K(K, H):
    ns = np.array(list(itertools.product(range(H), repeat=4)))
    ks = (K[None, :]+2*np.pi*ns)/H
    B = np.exp(-1j*ks[..., None]*np.arange(H)).sum(-1)
    M = np.zeros((6, 6), complex)
    for k, b in zip(ks, B):
        if np.linalg.norm(k) < 1e-12: continue
        Pi, _ = proj_im(dhat(np.exp(1j*k)-1))
        ph = np.array([b[m]**2*b[n]**2*np.prod([b[r] for r in range(4) if r not in (m, n)])/H**4 for (m, n) in PL])
        M += np.conj(ph)[:, None]*Pi*ph[None, :]
    return M/H**4


def restricted(K, H):
    M = M_of_K(K, H); P, U = proj_im(dhat(np.exp(1j*K)-1))
    return np.linalg.eigvalsh(U.conj().T@M@U), np.linalg.norm(M-P@M@P)


def main():
    Np, H = 12, 2
    g = 2*np.pi*np.arange(Np)/Np
    tot = sum(M_of_K(np.array(K), H)[0, 0].real for K in itertools.product(g, repeat=4))/Np**4
    assert abs(tot-0.2348) < 2e-3
    print(f"[ok] 1. mean_K M_00 = {tot:.4f} on a 12^4 coarse torus (#59 large-torus value 0.2348)")

    rng = np.random.default_rng(1); leak = 0; lo = {}; hi = {}
    for H in (2, 4):
        lo[H], hi[H] = 9, 0
        for _ in range({2: 1500, 4: 200}[H]):
            ev, lk = restricted(rng.uniform(-np.pi, np.pi, 4), H)
            lo[H], hi[H], leak = min(lo[H], ev.min()), max(hi[H], ev.max()), max(leak, lk)
    assert leak < 1e-10
    print(f"[ok] 2. M(K) is supported on coarse exact forms (max leak {leak:.1e})")

    for H in (2, 3, 5):
        t = np.array([min(u+1, 2*H-1-u) for u in range(2*H-1)], float)
        row = (t.sum()**2)*H*H/H**4
        # transverse box of side H covers each transverse coordinate exactly once per coarse cell
        assert abs(row-H*H) < 1e-12
        cols = []
        for x0, x1 in itertools.product(range(H), repeat=2):
            cols.append(sum(t[x0-H*X0]*t[x1-H*X1] for X0 in range(-2, 2) for X1 in range(-2, 2)
                            if 0 <= x0-H*X0 < 2*H-1 and 0 <= x1-H*X1 < 2*H-1)/H**4)
        assert np.allclose(cols, 1/H**2)
    print("[ok] 3. Schur: row sums H^2, column sums 1/H^2, so ||Phi|| <= 1 and M <= I")

    corner = {}
    for H in (2, 4, 8, 16):
        Kc = np.array([np.pi]*4)
        corner[H] = restricted(Kc, H)[0].min()
    small = restricted(np.array([1e-3, 0, 0, 0]), 4)[0]
    assert hi[2] <= 1+1e-9 and hi[4] <= 1+1e-9 and np.allclose(small, 1, atol=1e-4)
    assert abs(corner[2]-0.25) < 1e-9 and lo[2] >= corner[2]-1e-9 and lo[4] >= corner[4]-1e-9
    print(f"[ok] 4. spectrum on im d': max 1 (K->0 gives {np.round(small, 5)}); min "
          + ", ".join(f"H={h}: {v:.4f}" for h, v in corner.items())
          + f"  (random-K minima H=2: {lo[2]:.4f}, H=4: {lo[4]:.4f})")

    Np, H = 10, 2
    g = 2*np.pi*np.arange(Np)/Np
    G = np.zeros((Np,)*4+(4, 4), complex)
    for idx in itertools.product(range(Np), repeat=4):
        if not any(idx): continue
        K = g[list(idx)]; M = M_of_K(K, H); D = dhat(np.exp(1j*K)-1); P, U = proj_im(D)
        G[idx] = D.conj().T@(U@np.linalg.inv(U.conj().T@M@U)@U.conj().T-P)@D
    ker = np.fft.ifftn(G, axes=(0, 1, 2, 3)).real
    r = np.array([[min(i, Np-i) for i in idx] for idx in itertools.product(range(Np), repeat=4)]).reshape((Np,)*4+(4,))
    dist = np.abs(r).sum(-1); mx = np.abs(ker).max(axis=(-1, -2))
    prof = [mx[dist == dd].max() for dd in range(0, 11)]
    print("[ok] 5. kernel of (effective - Maxwell), H=2, by l1 distance: "
          + " ".join(f"{p:.1e}" for p in prof))
    assert prof[8] < 1e-3*prof[0]
    print("\nall checks passed")


if __name__ == "__main__":
    main()
