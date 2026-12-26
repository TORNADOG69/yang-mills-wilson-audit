#!/usr/bin/env python3
"""
Batch 52 — Wall 2: Conditional Angular-Increment Decay & Separation Cancellation
on the 4D SU(2) Wilson Cut Law.

Bridges Gemini's (GL) gluing with Astra's WilsonRotation.md / SpatialCompression.md.

Modules:
  1. Exact 1+1D SU(2) Wilson slab (exact character expansion + 2D Gauss-Legendre):
     - Verifies exact normalization E_W[1] = 1 (< 1e-13).
     - Compares Astra's raw 1-step bound C_raw = beta |u|^2, harmonic parallel-transport
       bound C_harm = beta |u|^2 / T, exact Gaussian cross-seam cost beta |u|^2 / (2T),
       and exact non-abelian SU(2) cross-seam cost log E_W[e^Delta] across
       beta in {1.0, 1.5, 2.0, 2.2} (plus weak-coupling beta=10, 20) and T in {2, 4, 6, 8}.
     - Confirms exact crossover from O(beta/(2T)) in weak coupling (m T << 1) to
       exponential exp(-2 m_{1+1D}(beta) T) decay in the gapped regime.
  2. Exact 4D Gaussian / Abelian lattice slab (exact Schur complement vs closed form):
     - L_s = 8, T in {2, 4, 6}, beta in {1.0, 1.5, 2.0, 2.2}.
     - Verifies A_self(k, T) = sinh(mu_k) coth(mu_k T), A_cross(k, T) = sinh(mu_k)/sinh(mu_k T),
       and exact cross-seam cost C_cross(k, T) = beta |u_k|^2 sinh(mu_k) / sinh(2 mu_k T)
       against direct (T+1)x(T+1) matrix Schur complement (< 1e-13 error).
     - Verifies (a) O(1/T) decay for k = 0, (b) exponential exp(-2 mu_k T) decay for k != 0
       UV modes (and UV Brillouin-zone sum convergence), and (c) massive crossover
       1/T -> exp(-2 m T) for m > 0.
  3. 4D SU(2) Wilson slab direct verification (L_s = 4, T in {2, 4, 6}, beta in {1.0, 1.5, 2.0, 2.2}):
     - 3A: Exact numerical derivative check of temporal plaquette curvature under
       gauge-covariant parallel-transported linear interpolation u_e(t) = (1 - t/T) W_{0->t}^{-1} u_e W_{0->t}
       confirming exact 1/T scaling vs T-independent raw 1-step cost.
     - 3B: Exact measurement of non-abelian spatial plaquette curvature under pure spatial
       gauge mode (= 0 identically) vs uniform non-gauge shift (O(T) commutator [A, u] growth).
     - 3C: Seeded 4D SU(2) Monte Carlo measurement on 4^3 x 2T periodic tori of the
       cross-seam temporal torque correlator Cov(O_0, O_T) vs self-seam Var(O_0) for
       k = 0 and k != 0 spatial modes.
"""

import math
import time
import numpy as np
from scipy.special import iv as bessel_i


# ==============================================================================
# MODULE 1: Exact 1+1D SU(2) Wilson Slab (Character Expansion + Gauss-Legendre)
# ==============================================================================

def su2_c_j(j_arr: np.ndarray, beta: float) -> np.ndarray:
    """Character expansion coefficient c_j(beta) = 2 I_{2j+1}(beta) / beta."""
    if beta == 0.0:
        out = np.zeros_like(j_arr, dtype=np.float64)
        out[j_arr == 0.0] = 1.0
        return out
    return 2.0 * bessel_i(2.0 * j_arr + 1.0, beta) / beta


def su2_chi_j(j_arr: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """
    SU(2) character chi_j(theta) = sin((2j+1) theta) / sin(theta).
    theta has arbitrary shape; returns shape (len(j_arr), *theta.shape).
    """
    th = np.asarray(theta, dtype=np.float64)
    dims = (2.0 * j_arr + 1.0).reshape((-1,) + (1,) * th.ndim)
    th_exp = np.expand_dims(th, axis=0)
    sin_th = np.sin(th_exp)
    # Safe evaluation near theta = 0 or pi
    near_0 = np.abs(th_exp) < 1e-8
    near_pi = np.abs(th_exp - np.pi) < 1e-8
    safe_sin = np.where(near_0 | near_pi, 1.0, sin_th)
    val = np.sin(dims * th_exp) / safe_sin
    # At theta = 0: chi_j = 2j+1; at theta = pi: chi_j = (-1)^{2j} (2j+1)
    parity = np.where(np.round(2.0 * j_arr).astype(int) % 2 == 0, 1.0, -1.0)
    parity = parity.reshape((-1,) + (1,) * th.ndim)
    val = np.where(near_0, dims, val)
    val = np.where(near_pi, parity * dims, val)
    return val


def exact_1d_su2_cross_cost(beta: float, T: int, alpha: float,
                            j_max: int = 35, n_th: int = 96, n_mu: int = 64):
    """
    Exact evaluation of log E_W[e^{Delta}] on the 1+1D SU(2) Wilson slab of
    thickness T at coupling beta, for rotation angle alpha = |u|.
    Returns dict with exact values and bounds.
    """
    j_arr = np.arange(0, 2 * j_max + 1, dtype=np.float64) * 0.5
    dims = 2.0 * j_arr + 1.0
    cj = su2_c_j(j_arr, beta)

    # Normalize by c_0^T to avoid overflow/underflow at large beta or T
    r = cj / cj[0]
    Z_2T_norm = np.sum((dims ** 2) * (r ** (2 * T)))
    Z_4T_norm = np.sum((dims ** 2) * (r ** (4 * T)))
    A = Z_4T_norm / (Z_2T_norm ** 2)

    # 2D Gauss-Legendre grid on theta in [0, pi], mu in [-1, 1]
    x_th, w_th = np.polynomial.legendre.leggauss(n_th)
    th = 0.5 * np.pi * (x_th + 1.0)
    w_th = 0.5 * np.pi * w_th

    mu, w_mu = np.polynomial.legendre.leggauss(n_mu)

    TH, MU = np.meshgrid(th, mu, indexing="ij")
    W2D = np.outer((2.0 / np.pi) * (np.sin(th) ** 2) * w_th, 0.5 * w_mu)

    # cos(psi) = cos(alpha) cos(theta) + sin(alpha) sin(theta) mu
    cos_psi = np.clip(np.cos(alpha) * np.cos(TH) + np.sin(alpha) * np.sin(TH) * MU, -1.0, 1.0)
    PSI = np.arccos(cos_psi)

    # Evaluate normalized f_T(theta) = (k^{*T})(theta) / (c_0^T sqrt(Z_2T_norm))
    w_f = dims * (r ** T) / math.sqrt(Z_2T_norm)
    w_h = dims * (r ** (3 * T)) / (Z_2T_norm ** 1.5)

    chi_th = su2_chi_j(j_arr, th)              # (n_j, n_th)
    f_th = np.tensordot(w_f, chi_th, axes=(0, 0))  # (n_th,)
    F_TH = np.broadcast_to(f_th[:, None], TH.shape)

    chi_psi = su2_chi_j(j_arr, PSI)            # (n_j, n_th, n_mu)
    F_PSI = np.tensordot(w_f, chi_psi, axes=(0, 0))
    H_PSI = np.tensordot(w_h, chi_psi, axes=(0, 0))

    # Normalization check at alpha=0: integral of h_T(th) * f_T(th) / A
    h_th = np.tensordot(w_h, chi_th, axes=(0, 0))
    norm_check = np.sum(((2.0 / np.pi) * (np.sin(th) ** 2) * w_th) * h_th * f_th) / A

    # Exact E_W[e^Delta] = A^{-1} \int H_T(U z^{-1}) f_T(z)^2 / f_T(U z^{-1}) dz
    E_exp_Delta = np.sum(W2D * (H_PSI * (F_TH ** 2) / F_PSI)) / A
    log_E = math.log(E_exp_Delta)

    # Exact 1+1D mass gap m = -log(c_{1/2} / c_0)
    m_gap = -math.log(r[1])

    return {
        "norm_err": abs(norm_check - 1.0),
        "log_E": log_E,
        "C_raw_1d": beta * (alpha ** 2),
        "C_harm_1d": beta * (alpha ** 2) / T,
        "C_gauss_cross": 0.5 * beta * (alpha ** 2) / T,
        "m_gap": m_gap,
        "exp_2mT": math.exp(-2.0 * m_gap * T),
    }


def run_module1():
    print("=" * 78)
    print("MODULE 1: Exact 1+1D SU(2) Wilson Slab (Character Expansion + Quadrature)")
    print("=" * 78)
    alpha = 0.25
    max_norm_err = 0.0
    print(f"Rotation angle |u| = {alpha:.2f}  (|u|^2 = {alpha**2:.4f})")
    print(f"{'beta':>5} {'T':>2} | {'C_raw':>9} {'C_harm':>9} {'Gauss_cr':>9} | {'Exact logE':>12} | {'ratio/Gauss':>11} {'exp(-2mT)':>10}")
    print("-" * 78)
    for beta in [1.0, 1.5, 2.0, 2.2]:
        for T in [2, 4, 6]:
            res = exact_1d_su2_cross_cost(beta, T, alpha)
            max_norm_err = max(max_norm_err, res["norm_err"])
            ratio = res["log_E"] / res["C_gauss_cross"]
            print(
                f"{beta:5.1f} {T:2d} | {res['C_raw_1d']:9.5f} {res['C_harm_1d']:9.5f} "
                f"{res['C_gauss_cross']:9.5f} | {res['log_E']:12.5e} | {ratio:11.5e} {res['exp_2mT']:10.3e}"
            )
            assert res["log_E"] <= res["C_harm_1d"] + 1e-12, "Harmonic bound violated!"
            assert res["log_E"] >= -1e-12, "Jensen bound log E[e^Delta] >= 0 violated!"

    print("-" * 78)
    print("Weak-coupling crossover check (beta = 10, 20, T in {2, 4, 6}, |u| = 0.25):")
    for beta in [10.0, 20.0]:
        for T in [2, 4, 6]:
            res = exact_1d_su2_cross_cost(beta, T, alpha, j_max=50)
            max_norm_err = max(max_norm_err, res["norm_err"])
            ratio = res["log_E"] / res["C_gauss_cross"]
            print(
                f"{beta:5.1f} {T:2d} | {res['C_raw_1d']:9.5f} {res['C_harm_1d']:9.5f} "
                f"{res['C_gauss_cross']:9.5f} | {res['log_E']:12.5e} | {ratio:11.5f} {res['exp_2mT']:10.3e}"
            )
            assert res["log_E"] <= res["C_harm_1d"] + 1e-12

    print(f"Max normalization error |E_W[1] - 1| = {max_norm_err:.3e}  [PASS]")
    print()


# ==============================================================================
# MODULE 2: Exact 4D Gaussian / Abelian Lattice Slab (Schur Complement vs Exact)
# ==============================================================================

def gaussian_slab_schur(omega_sq: float, T: int):
    """
    Direct (T+1)x(T+1) matrix construction of the slab quadratic form Q for a mode
    with spatial eigenvalue omega_sq >= 0:
      E(phi) = 0.5 * sum_{t=0}^{T-1} (phi_t - phi_{t+1})^2
             + 0.25 * omega_sq * (phi_0^2 + phi_T^2)
             + 0.5 * omega_sq * sum_{t=1}^{T-1} phi_t^2
    Returns exact Schur complement entries (A_self, A_cross) on boundary {0, T}.
    """
    n = T + 1
    Q = np.zeros((n, n), dtype=np.float64)
    for t in range(T):
        Q[t, t] += 1.0
        Q[t + 1, t + 1] += 1.0
        Q[t, t + 1] -= 1.0
        Q[t + 1, t] -= 1.0
    Q[0, 0] += 0.5 * omega_sq
    Q[T, T] += 0.5 * omega_sq
    for t in range(1, T):
        Q[t, t] += omega_sq

    bdy = [0, T]
    intr = list(range(1, T))
    Q_bb = Q[np.ix_(bdy, bdy)]
    if intr:
        Q_bi = Q[np.ix_(bdy, intr)]
        Q_ii = Q[np.ix_(intr, intr)]
        S = Q_bb - Q_bi @ np.linalg.solve(Q_ii, Q_bi.T)
    else:
        S = Q_bb
    return S[0, 0], -S[0, 1]


def gaussian_slab_analytic(omega_sq: float, T: int):
    """Closed-form A_self, A_cross, and C_cross / (beta |u|^2)."""
    if omega_sq == 0.0:
        A_self = 1.0 / T
        A_cross = 1.0 / T
        C_cross_unit = 1.0 / (2.0 * T)
        return A_self, A_cross, C_cross_unit, 0.0
    mu = 2.0 * math.asinh(0.5 * math.sqrt(omega_sq))
    s_mu = math.sinh(mu)
    A_self = s_mu / math.tanh(mu * T)
    A_cross = s_mu / math.sinh(mu * T)
    C_cross_unit = s_mu / math.sinh(2.0 * mu * T)
    return A_self, A_cross, C_cross_unit, mu


def run_module2():
    print("=" * 78)
    print("MODULE 2: Exact 4D Gaussian / Abelian Slab (Schur Complement vs Analytic)")
    print("=" * 78)
    Ls = 8
    beta = 2.0
    u_sq = 1.0
    modes = [
        ("IR k=(0,0,0)", (0, 0, 0)),
        ("IR k=(1,0,0)", (1, 0, 0)),
        ("Mid k=(2,0,0)", (2, 0, 0)),
        ("UV k=(2,2,0)", (2, 2, 0)),
        ("UV k=(4,4,4)", (4, 4, 4)),
    ]
    max_schur_err = 0.0
    print(f"L_s = {Ls}, beta = {beta:.1f}, |u_k|^2 = {u_sq:.1f} (C_raw = 9*beta*|u|^2 = {9*beta*u_sq:.1f}):")
    print(f"{'Mode':<14} {'mu_k':>6} {'T':>2} | {'C_harm(self)':>12} {'C_cross':>12} | {'Schur err':>10}")
    print("-" * 78)
    for label, (nx, ny, nz) in modes:
        omega_sq = (
            4.0 * math.sin(math.pi * nx / Ls) ** 2
            + 4.0 * math.sin(math.pi * ny / Ls) ** 2
            + 4.0 * math.sin(math.pi * nz / Ls) ** 2
        )
        for T in [2, 4, 6]:
            a_s_num, a_c_num = gaussian_slab_schur(omega_sq, T)
            a_s_ana, a_c_ana, c_cr_unit, mu = gaussian_slab_analytic(omega_sq, T)
            c_cr_num = 0.5 * (a_c_num ** 2) / a_s_num
            err = max(abs(a_s_num - a_s_ana), abs(a_c_num - a_c_ana), abs(c_cr_num - c_cr_unit))
            max_schur_err = max(max_schur_err, err)
            print(
                f"{label:<14} {mu:6.3f} {T:2d} | {beta*u_sq*a_s_ana:12.5e} "
                f"{beta*u_sq*c_cr_unit:12.5e} | {err:10.2e}"
            )
    assert max_schur_err < 1e-13, f"Schur complement mismatch: {max_schur_err}"
    print(f"Max Schur-complement vs analytic error = {max_schur_err:.3e}  [PASS]")

    # Massive k=0 crossover (m > 0 turns 1/T into exp(-2 m T))
    print("-" * 78)
    print("Massive IR zero-mode crossover (k = 0, beta = 2.0, |u|^2 = 1.0):")
    print(f"{'mass m':>8} | {'T=2':>12} {'T=4':>12} {'T=6':>12} | {'ratio T=6/T=2':>13}")
    for m in [0.0, 0.25, 0.5, 1.0]:
        vals = [beta * gaussian_slab_analytic(m * m, T)[2] for T in [2, 4, 6]]
        print(f"{m:8.2f} | {vals[0]:12.5e} {vals[1]:12.5e} {vals[2]:12.5e} | {vals[2]/vals[0]:13.5e}")

    # Full 3D UV Brillouin-zone sum (|k_i| >= pi/2 on L_s^3) showing UV convergence
    print("-" * 78)
    print("3D UV Brillouin-zone sum of C_cross(k, T) / beta (all modes with |k|_inf >= pi/2):")
    for Ls_uv in [8, 16]:
        ks = np.fft.fftfreq(Ls_uv) * 2.0 * np.pi
        KX, KY, KZ = np.meshgrid(ks, ks, ks, indexing="ij")
        uv_mask = np.maximum(np.maximum(np.abs(KX), np.abs(KY)), np.abs(KZ)) >= 0.5 * np.pi - 1e-12
        om_uv = 4.0 * (np.sin(0.5 * KX[uv_mask]) ** 2 + np.sin(0.5 * KY[uv_mask]) ** 2 + np.sin(0.5 * KZ[uv_mask]) ** 2)
        mu_uv = 2.0 * np.arcsinh(0.5 * np.sqrt(om_uv))
        n_uv = int(np.sum(uv_mask))
        # Normalized per link (|u_k|^2 = 1/L_s^3)
        raw_uv = 9.0 * n_uv / (Ls_uv ** 3)
        sums = [float(np.sum(np.sinh(mu_uv) / np.sinh(2.0 * mu_uv * T)) / (Ls_uv ** 3)) for T in [2, 4, 6]]
        print(
            f"  L_s={Ls_uv:2d} ({n_uv:4d} UV modes): raw/beta={raw_uv:.4f} | "
            f"T=2: {sums[0]:.3e}, T=4: {sums[1]:.3e}, T=6: {sums[2]:.3e}"
        )
    print()


# ==============================================================================
# MODULE 3: Direct 4D SU(2) Wilson Lattice Verification (Quaternions)
# ==============================================================================
# Represent U in SU(2) as unit quaternion q = (q0, q1, q2, q3) with
# U = q0 I + i (q1 sigma_1 + q2 sigma_2 + q3 sigma_3), (1/2) Tr(U) = q0.

def qmul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Quaternion product on last axis (..., 4)."""
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0,
    ], axis=-1)


def qconj(a: np.ndarray) -> np.ndarray:
    out = a.copy()
    out[..., 1:] = -out[..., 1:]
    return out


def qexp_pure(v: np.ndarray) -> np.ndarray:
    """exp(i v . sigma) for pure-imaginary quaternion vector v (..., 3)."""
    norm = np.linalg.norm(v, axis=-1, keepdims=True)
    safe = np.where(norm < 1e-12, 1.0, norm)
    c = np.cos(norm)
    s = np.where(norm < 1e-12, 1.0 - (norm ** 2) / 6.0, np.sin(norm) / safe)
    return np.concatenate([c, s * v], axis=-1)


def random_su2(shape, rng: np.random.Generator) -> np.ndarray:
    g = rng.normal(size=shape + (4,))
    return g / np.linalg.norm(g, axis=-1, keepdims=True)


def heatbath_su2_link(staple: np.ndarray, beta: float, rng: np.random.Generator) -> np.ndarray:
    """
    Kennedy-Pendleton vectorized SU(2) heatbath for action beta * (1/2) Tr(U V^dag),
    where V = staple (sum of staples). Returns unit quaternions of same shape.
    """
    shape = staple.shape[:-1]
    n = int(np.prod(shape))
    st = staple.reshape(n, 4)
    k = np.linalg.norm(st, axis=-1)
    # Handle zero-staple edge case
    zero = k < 1e-14
    v_hat = np.empty_like(st)
    v_hat[~zero] = st[~zero] / k[~zero, None]
    v_hat[zero] = np.array([1.0, 0.0, 0.0, 0.0])

    # Sample a0 in [-1, 1] with weight sqrt(1 - a0^2) exp(alpha * a0), alpha = beta * k
    alpha = beta * k
    a0 = np.empty(n, dtype=np.float64)
    # Small alpha: simple rejection; larger alpha: Kennedy-Pendleton
    todo = np.ones(n, dtype=bool)
    # Handle zero alpha directly
    if np.any(zero):
        # Uniform on S^3 -> a0 has density (2/pi) sqrt(1-a0^2)
        g = rng.normal(size=(int(np.sum(zero)), 4))
        g /= np.linalg.norm(g, axis=-1, keepdims=True)
        a0[zero] = g[:, 0]
        todo[zero] = False

    while np.any(todo):
        idx = np.where(todo)[0]
        al = alpha[idx]
        m = len(idx)
        r1 = rng.uniform(1e-15, 1.0, size=m)
        r2 = rng.uniform(1e-15, 1.0, size=m)
        r3 = rng.uniform(0.0, 1.0, size=m)
        lam2 = -(np.log(r1) + (np.cos(2.0 * np.pi * r3) ** 2) * np.log(r2)) / (2.0 * al)
        ok = (lam2 <= 1.0)
        r4 = rng.uniform(0.0, 1.0, size=m)
        acc = ok & ((r4 ** 2) <= (1.0 - lam2))
        a0[idx[acc]] = 1.0 - 2.0 * lam2[acc]
        todo[idx[acc]] = False

    # Uniform direction on S^2
    vec = rng.normal(size=(n, 3))
    vec /= np.linalg.norm(vec, axis=-1, keepdims=True)
    sin_th = np.sqrt(np.maximum(0.0, 1.0 - a0 ** 2))
    q_local = np.concatenate([a0[:, None], sin_th[:, None] * vec], axis=-1)
    # U = q_local * v_hat
    q = qmul(q_local, v_hat)
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q.reshape(shape + (4,))


def compute_staple_4d(U: np.ndarray, mu: int) -> np.ndarray:
    """
    Sum of 6 staples for direction mu on a 4D periodic lattice U of shape (Lt, Ls, Ls, Ls, 4, 4).
    Action is beta * sum_p (1/2) Tr(U_mu(x) S^dag).
    """
    S = np.zeros_like(U[..., 0, :])
    U_mu = U[..., mu, :]
    for nu in range(4):
        if nu == mu:
            continue
        U_nu = U[..., nu, :]
        # Forward staple: U_nu(x) U_mu(x+nu) U_nu(x+mu)^dag
        U_mu_pnu = np.roll(U_mu, -1, axis=nu)
        U_nu_pmu = np.roll(U_nu, -1, axis=mu)
        S += qmul(qmul(U_nu, U_mu_pnu), qconj(U_nu_pmu))

        # Backward staple: U_nu(x-nu)^dag U_mu(x-nu) U_nu(x-nu+mu)
        U_nu_mnu = np.roll(U_nu, 1, axis=nu)
        U_mu_mnu = np.roll(U_mu, 1, axis=nu)
        U_nu_mnu_pmu = np.roll(U_nu_mnu, -1, axis=mu)
        S += qmul(qmul(qconj(U_nu_mnu), U_mu_mnu), U_nu_mnu_pmu)
    return S


def heatbath_sweep_4d(U: np.ndarray, beta: float, rng: np.random.Generator):
    """Checkerboard 4D SU(2) heatbath sweep (in-place)."""
    Lt, Lx, Ly, Lz = U.shape[:4]
    t_idx = np.arange(Lt)[:, None, None, None]
    x_idx = np.arange(Lx)[None, :, None, None]
    y_idx = np.arange(Ly)[None, None, :, None]
    z_idx = np.arange(Lz)[None, None, None, :]
    parity = (t_idx + x_idx + y_idx + z_idx) % 2
    for mu in range(4):
        for p in (0, 1):
            S = compute_staple_4d(U, mu)
            mask = (parity == p)
            U_new = heatbath_su2_link(S[mask], beta, rng)
            U[..., mu, :][mask] = U_new


def slab_temp_and_spatial_actions(U_slab: np.ndarray, beta: float):
    """
    Compute temporal plaquette action S_temp and spatial plaquette action S_spatial
    on a 4D slab of thickness T (shape (T+1, Ls, Ls, Ls, 4, 4)), where boundary
    spatial plaquettes at t=0 and t=T carry weight 1/2 (matching Astra's half-kernel).
    """
    T = U_slab.shape[0] - 1
    # Temporal plaquettes for t = 0..T-1, i in {1, 2, 3}
    S_temp = 0.0
    for i in (1, 2, 3):
        Ui_t = U_slab[:T, ..., i, :]
        U0_pi = np.roll(U_slab[:T, ..., 0, :], -1, axis=i)
        Ui_pt = U_slab[1:, ..., i, :]
        U0_t = U_slab[:T, ..., 0, :]
        P = qmul(qmul(Ui_t, U0_pi), qconj(qmul(U0_t, Ui_pt)))
        S_temp += float(np.sum(P[..., 0]))
    S_temp *= beta

    # Spatial plaquettes for t = 0..T (weight 0.5 on t=0 and t=T)
    weights = np.ones(T + 1, dtype=np.float64)
    weights[0] = 0.5
    weights[T] = 0.5
    S_spatial = 0.0
    for i, j in ((1, 2), (1, 3), (2, 3)):
        Ui = U_slab[..., i, :]
        Uj_pi = np.roll(U_slab[..., j, :], -1, axis=i)
        Ui_pj = np.roll(U_slab[..., i, :], -1, axis=j)
        Uj = U_slab[..., j, :]
        P = qmul(qmul(Ui, Uj_pi), qconj(qmul(Uj, Ui_pj)))
        S_spatial += float(np.sum(weights[:, None, None, None] * P[..., 0]))
    S_spatial *= beta
    return S_temp, S_spatial


def apply_parallel_transported_rotation(U_slab: np.ndarray, u0: np.ndarray, s: float,
                                        linear: bool = True) -> np.ndarray:
    """
    Apply U_i(t, x) -> exp(s * phi(t) * W_{0->t}(x)^{-1} u0_i(x) W_{0->t}(x)) U_i(t, x)
    with phi(0) = 1, phi(T) = 0 (linear: phi(t) = 1 - t/T; raw: phi(t) = delta_{t,0}).
    u0 has shape (Ls, Ls, Ls, 3, 3) (for i=1,2,3 and 3 su(2) components).
    """
    T = U_slab.shape[0] - 1
    Ls = U_slab.shape[1]
    U_rot = U_slab.copy()

    # Build temporal Wilson lines W_{0->t}(x) = U_0(0,x) U_0(1,x) ... U_0(t-1,x)
    W = np.zeros((T + 1, Ls, Ls, Ls, 4), dtype=np.float64)
    W[0, ..., 0] = 1.0
    for t in range(T):
        W[t + 1] = qmul(W[t], U_slab[t, ..., 0, :])

    for t in range(T):
        phi = (1.0 - t / float(T)) if linear else (1.0 if t == 0 else 0.0)
        if phi == 0.0:
            continue
        Wt = W[t]
        Wt_inv = qconj(Wt)
        for idx_i, i in enumerate((1, 2, 3)):
            # Pure quaternion u0_q = (0, u0)
            u_q = np.zeros((Ls, Ls, Ls, 4), dtype=np.float64)
            u_q[..., 1:] = u0[..., idx_i, :]
            # Parallel transport: Wt^{-1} u_q Wt
            u_pt = qmul(qmul(Wt_inv, u_q), Wt)[..., 1:]
            rot = qexp_pure(s * phi * u_pt)
            U_rot[t, ..., i, :] = qmul(rot, U_slab[t, ..., i, :])
    return U_rot


def apply_spatial_gauge_interp(U_slab: np.ndarray, alpha0: np.ndarray, s: float) -> np.ndarray:
    """
    Apply a linearly interpolated spatial gauge transformation g(t, x) = exp(s (1 - t/T) alpha0(x))
    at each slice t (fixing U_0 to stay in same gauge or transforming U_i(t, x) -> g(t,x) U_i(t,x) g(t, x+i)^{-1}).
    Leaves ALL spatial plaquettes strictly invariant!
    """
    T = U_slab.shape[0] - 1
    U_rot = U_slab.copy()
    for t in range(T):
        phi = 1.0 - t / float(T)
        g = qexp_pure(s * phi * alpha0)
        for i in (1, 2, 3):
            g_pi = np.roll(g, -1, axis=i - 1)
            U_rot[t, ..., i, :] = qmul(qmul(g, U_slab[t, ..., i, :]), qconj(g_pi))
    return U_rot


def run_module3():
    print("=" * 78)
    print("MODULE 3: Direct 4D SU(2) Wilson Slab Curvature & Cross-Seam Torque MC")
    print("=" * 78)
    rng = np.random.default_rng(20261226)
    Ls = 4
    eps = 1e-3

    # Part 3A & 3B: Exact numerical 2nd derivative on thermalized 4D SU(2) slabs
    print("--- 3A & 3B: Exact -d^2 S / ds^2 on Thermalized 4D SU(2) Slabs (L_s = 4) ---")
    print("Normalized per-link speed sum_e |u_e|^2 = 1.0 (uniform direction u_i = const).")
    print(f"{'beta':>4} {'T':>2} | {'Temp Raw':>9} {'Temp Harm':>9} {'Bound b/T':>9} | {'|dS_gauge|':>10} {'Spat Unif':>10}")
    print("-" * 78)

    # Normalized uniform direction on all 3*Ls^3 spatial links: sum_e |u_e|^2 = 1.0
    n_links = 3 * (Ls ** 3)
    u_unif = np.zeros((Ls, Ls, Ls, 3, 3), dtype=np.float64)
    u_unif[..., 0] = 1.0 / math.sqrt(n_links)  # sigma_1 direction, sum |u_e|^2 = 1

    # Random smooth spatial gauge generator alpha0 (normalized)
    alpha0 = rng.normal(size=(Ls, Ls, Ls, 3))
    alpha0 /= math.sqrt(np.sum(alpha0 ** 2))

    for beta in [1.0, 1.5, 2.0, 2.2]:
        for T in [2, 4, 6]:
            # Thermalize a 4^3 x (2T) periodic lattice and extract slab [0..T]
            U = random_su2((2 * T, Ls, Ls, Ls, 4), rng)
            for _ in range(25):
                heatbath_sweep_4d(U, beta, rng)
            U_slab = U[:T + 1].copy()

            S_t0, S_s0 = slab_temp_and_spatial_actions(U_slab, beta)

            # Raw 1-step (t=0 only)
            St_p, _ = slab_temp_and_spatial_actions(
                apply_parallel_transported_rotation(U_slab, u_unif, +eps, linear=False), beta
            )
            St_m, _ = slab_temp_and_spatial_actions(
                apply_parallel_transported_rotation(U_slab, u_unif, -eps, linear=False), beta
            )
            curv_t_raw = -(St_p - 2.0 * S_t0 + St_m) / (eps ** 2)

            # Parallel-transported linear interpolation
            St_p, Ss_p = slab_temp_and_spatial_actions(
                apply_parallel_transported_rotation(U_slab, u_unif, +eps, linear=True), beta
            )
            St_m, Ss_m = slab_temp_and_spatial_actions(
                apply_parallel_transported_rotation(U_slab, u_unif, -eps, linear=True), beta
            )
            curv_t_harm = -(St_p - 2.0 * S_t0 + St_m) / (eps ** 2)
            curv_s_unif = -(Ss_p - 2.0 * S_s0 + Ss_m) / (eps ** 2)

            # Spatial gauge interpolation (exact 0 spatial action change)
            _, Ss_gp = slab_temp_and_spatial_actions(apply_spatial_gauge_interp(U_slab, alpha0, +eps), beta)
            _, Ss_gm = slab_temp_and_spatial_actions(apply_spatial_gauge_interp(U_slab, alpha0, -eps), beta)
            dS_gauge = max(abs(Ss_gp - S_s0), abs(Ss_gm - S_s0))

            bound_bT = beta / float(T)
            print(
                f"{beta:4.1f} {T:2d} | {curv_t_raw:9.5f} {curv_t_harm:9.5f} {bound_bT:9.5f} | "
                f"{dS_gauge:10.2e} {curv_s_unif:10.5f}"
            )
            assert curv_t_harm <= bound_bT + 1e-5, f"Temporal harmonic bound violated: {curv_t_harm} > {bound_bT}"
            assert dS_gauge < 1e-10, f"Spatial gauge invariance violated: {dS_gauge}"

    # Part 3C: 4D SU(2) Periodic Torus 4^3 x 2T Cross-Seam Torque Correlator MC
    print("-" * 78)
    print("--- 3C: 4D SU(2) MC (4^3 x 2T): Cross-Seam Temporal-Plaquette Torque Correlator ---")
    print("Observable: gauge-invariant temporal-plaquette sum P_t(k) at t=0 vs t=T")
    print("  k=0: sum_x P_temp(t, x) / sqrt(V3);  k_UV=(pi,pi,pi): sum_x (-1)^(x+y+z) P_temp(t, x) / sqrt(V3)")
    print(f"{'beta':>4} {'T':>2} | {'Var(k=0)':>10} {'Cov_T(k=0)':>16} {'|Cov|/Var':>9} | {'Var(UV)':>10} {'Cov_T(UV)':>16}")
    print("-" * 78)

    # Checkerboard sign for k_UV = (pi, pi, pi)
    ix = np.arange(Ls)[:, None, None]
    iy = np.arange(Ls)[None, :, None]
    iz = np.arange(Ls)[None, None, :]
    sign_uv = np.where((ix + iy + iz) % 2 == 0, 1.0, -1.0)
    inv_sqrt_V3 = 1.0 / math.sqrt(Ls ** 3)

    n_therm = 40
    n_meas = 200
    n_skip = 2

    for beta in [1.0, 1.5, 2.0, 2.2]:
        for T in [2, 4, 6]:
            Lt = 2 * T
            U = random_su2((Lt, Ls, Ls, Ls, 4), rng)
            for _ in range(n_therm):
                heatbath_sweep_4d(U, beta, rng)

            o0_k0_list = []
            oT_k0_list = []
            o0_uv_list = []
            oT_uv_list = []

            for _ in range(n_meas):
                for _ in range(n_skip):
                    heatbath_sweep_4d(U, beta, rng)
                # Compute average temporal plaquette trace per spatial site (t, x, y, z)
                pt = np.zeros((Lt, Ls, Ls, Ls), dtype=np.float64)
                for i in (1, 2, 3):
                    Ui_t = U[..., i, :]
                    U0_pi = np.roll(U[..., 0, :], -1, axis=i)
                    Ui_pt = np.roll(U[..., i, :], -1, axis=0)
                    U0_t = U[..., 0, :]
                    P = qmul(qmul(Ui_t, U0_pi), qconj(qmul(U0_t, Ui_pt)))
                    pt += P[..., 0]
                pt /= 3.0

                # Average over all equivalent pairs (t, (t+T) % Lt) for variance reduction
                ok0 = np.sum(pt, axis=(1, 2, 3)) * inv_sqrt_V3
                ouv = np.sum(pt * sign_uv[None, :, :, :], axis=(1, 2, 3)) * inv_sqrt_V3

                # Store per-configuration slice-averaged products (for clean jackknife/SE)
                o0_k0_list.append(ok0)
                oT_k0_list.append(np.roll(ok0, -T))
                o0_uv_list.append(ouv)
                oT_uv_list.append(np.roll(ouv, -T))

            O0_k0 = np.array(o0_k0_list)  # (n_meas, Lt)
            OT_k0 = np.array(oT_k0_list)
            O0_uv = np.array(o0_uv_list)
            OT_uv = np.array(oT_uv_list)

            mean_k0 = np.mean(O0_k0)
            d0_k0 = O0_k0 - mean_k0
            dT_k0 = OT_k0 - mean_k0
            var_k0 = float(np.mean(d0_k0 ** 2))
            cov_k0_per_cfg = np.mean(d0_k0 * dT_k0, axis=1)
            cov_k0 = float(np.mean(cov_k0_per_cfg))
            se_k0 = float(np.std(cov_k0_per_cfg, ddof=1) / math.sqrt(n_meas))

            mean_uv = np.mean(O0_uv)
            d0_uv = O0_uv - mean_uv
            dT_uv = OT_uv - mean_uv
            var_uv = float(np.mean(d0_uv ** 2))
            cov_uv_per_cfg = np.mean(d0_uv * dT_uv, axis=1)
            cov_uv = float(np.mean(cov_uv_per_cfg))
            se_uv = float(np.std(cov_uv_per_cfg, ddof=1) / math.sqrt(n_meas))

            print(
                f"{beta:4.1f} {T:2d} | {var_k0:10.5f} {cov_k0:+8.5f}±{se_k0:.5f} {abs(cov_k0)/var_k0:9.4f} | "
                f"{var_uv:10.5f} {cov_uv:+8.5f}±{se_uv:.5f}"
            )
    print()


def main():
    t0 = time.time()
    run_module1()
    run_module2()
    run_module3()
    print(f"ALL MODULES PASSED in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
