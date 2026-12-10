"""Checks for Wilson-Centered-Response-Gap-Link-2026-12-10.md.

1. The window lemma R_E >= ||P_E A f0|| / (2 sqrt(E eps)) on random finite
   models (G >= 0 with a simple zero vacuum, A Hermitian, f0 in the window).
2. A gapless control: the free massless lattice scalar on an antiperiodic
   L^3 torus, with A = :pi_x^2: (one-site kinetic energy, the analogue of D_e).
   The lemma's lower bound on R_E grows like sqrt(L); with a mass it saturates.
3. The one-face rotor sector of check_hamiltonian_rotor_20261210.py at large
   tau: the actual window quotient stays near 1/4 while the deletion bound
   1 + 4 tau / gap grows like sqrt(tau). One face is a degenerate model
   (there D = 4 D_e), so this is not evidence about volume dependence.
Numerical checks only; the lemma's proof is in the note.
"""
import numpy as np
from scipy.linalg import eigh

rng = np.random.default_rng(20261210)


def window_quotient(Vw, gw, A):
    return max(abs(eigh(Vw.conj().T @ A @ Vw, np.diag(gw), eigvals_only=True)))


# 1. Random finite models.
slack = np.inf
for _ in range(3000):
    n = int(rng.integers(4, 30))
    ev = np.sort(np.concatenate([[0.0], rng.exponential(rng.uniform(0.01, 3), n - 1)]))
    Q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    A = (X + X.conj().T) / 2
    E = np.quantile(ev[1:], rng.uniform(0.2, 1.0))
    idx = np.where((ev > 0) & (ev <= E))[0]
    Vw, gw = Q[:, idx], ev[idx]
    R = window_quotient(Vw, gw, A)
    c = rng.normal(size=len(idx)) + 1j * rng.normal(size=len(idx))
    c /= np.linalg.norm(c)
    eps = float(np.real(c.conj() @ (gw * c)))
    vis = np.linalg.norm(Vw.conj().T @ (A @ (Vw @ c)))
    bound = vis / (2 * np.sqrt(eps * E))
    assert R >= bound * (1 - 1e-9), (R, bound)
    slack = min(slack, R / bound)


# 2. Free lattice scalar, antiperiodic so there is no zero mode.
def free_field_bound(L, E, m=0.0):
    k = (2 * np.arange(L) + 1) * np.pi / L
    s = 4 * np.sin(k / 2) ** 2
    om = np.sqrt(s[:, None, None] + s[None, :, None] + s[None, None, :] + m * m).ravel()
    i0 = int(np.argmin(om))
    w0 = om[i0]
    rest = np.delete(om, i0)
    w = rest / (2 * L**3)  # |c_q|^2 for pi_x = B + B^dagger
    order = np.argsort(rest)
    cum = np.concatenate([[0.0], np.cumsum(w[order])])
    cap = E - w0 - rest
    W = cum[np.searchsorted(rest[order], cap, side="right")]
    ordered = np.sum(w * (W - np.where(2 * rest <= E - w0, w, 0.0)))
    vis = np.sqrt(2 * ordered)  # 3-particle part of P_E :pi_x^2: a_k0^dagger Omega
    return w0, vis, vis / (2 * np.sqrt(w0 * E))


E = 9.0
massless = [free_field_bound(L, E) for L in (8, 16, 32, 64, 96)]
for (w0, vis, R) in massless:
    assert abs(R * np.sqrt(w0) - massless[-1][2] * np.sqrt(massless[-1][0])) < 2e-3
assert massless[-1][2] > 1.1 and massless[-1][2] > 3 * massless[0][2]
massive = [free_field_bound(L, E, m=0.5)[2] for L in (16, 32, 64, 96)]
assert max(massive) < 0.45 and massive[-1] - massive[-2] < 0.01


# 3. One-face rotor sector at large tau.
def one_face_quotient(tau, M, nexc=3):
    m = np.arange(M + 1)
    local = m * (m + 2) / 2
    face = np.diag(np.full(M, 0.5), 1)
    face += face.T
    energy, states = eigh(np.diag(4 * local) - tau * face)
    centered = local - states[:, 0] @ (local * states[:, 0])
    B = states[:, 1:1 + nexc]
    gaps = energy[1:1 + nexc] - energy[0]
    R = max(abs(eigh(B.T @ (centered[:, None] * B), np.diag(gaps), eigvals_only=True)))
    return R, 1 + 4 * abs(tau) / gaps[0]


face = []
for tau in (2, 32, 512, 8192):
    r1, d1 = one_face_quotient(tau, 300)
    r2, d2 = one_face_quotient(tau, 600)
    assert abs(r1 - r2) < 1e-8
    face.append((tau, r2, d2))
assert all(0.2 < r < 0.3 for _, r, _ in face) and face[-1][2] > 90

print(f"window lemma: 3000 random models, min R_E/bound = {slack:.3f}")
print("free massless field, E=9: " + ", ".join(
    f"L={L} R_E>={R:.3f}" for L, (_, _, R) in zip((8, 16, 32, 64, 96), massless))
      + f"; with mass 0.5 the bound stays <= {max(massive):.3f}")
print("one face: " + ", ".join(f"tau={t} R_E={r:.4f} (deletion bound {d:.1f})"
                               for t, r, d in face))
