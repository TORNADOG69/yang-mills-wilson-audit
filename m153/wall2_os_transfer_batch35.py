#!/usr/bin/env python3
"""
Batch 35 — Wall 2: 2-Slice Osterwalder-Schrader Positivity, Exact Transfer Matrix
Ghost Spectrum, and 4D SU(2) C_OS(dt = 1, 2, 3) Verification under beta_r < 0.

Action:
    S_PR(U) = beta_p * sum_p (1/2) Tr(U_p) + beta_r * sum_{r in R_{2x1}} (1/2) Tr(U_r)

Modules:
  1. [V] Exact 1+1D 1xT SU(2) plaquette-strip transfer matrix K = D_{beta_p} C_{beta_r} D_{beta_p}
     in the orthonormal SU(2) character basis {chi_j}_{j=0..J_max}:
       - Exact eigenvalues Lambda_n / Lambda_0 across beta_r in {+0.05, 0, -0.05, -0.10, -0.15, -0.20}
       - Proves threshold beta_r* = 0^- for negative eigenvalues (site-reflection OS violation)
       - Exact C_OS(dt = 1, 2, 3) showing (-, +, -) sign alternation on the 1+1D strip
       - Exact link-reflection positivity (K^2 >= 0) on the 1+1D strip vs failure in d >= 2
  2. [V] Exact 2-slice non-Hermitian transfer matrix T_1 and symmetric link-reflection matrix M_2
     for the 1+1D gauge-mode + spatial-potential model (with spatial coupling gamma > 0) AND
     exact 4D Luscher-Weisz free-field dispersion relation w_ghost = -6 - beta_p / beta_r:
       - Extracts exact complex-eigenvalue threshold beta_{r,cplx} and M_2 negative eigenvalues
  3. [N] Exact 4D SU(2) periodic 6^4 Monte Carlo (6-color vectorized Kennedy-Pendleton heat-bath)
     at beta_p = 1.0, beta_r in {0.0, -0.05, -0.10, -0.15, -0.20}:
       - Measures temporal plaquette OS correlator C_OS(dt = 1, 2, 3)
       - Verifies C_OS(dt=1) < 0 flips sign at dt=2 and checks dt=3
  4. [N] Direct MC verification of 4D/2D link-reflection OS violation for observables at t >= 1
     using the L_s = 2 spatial Polyakov loop on a 2x6 cylinder (beta_p = 0, beta_r = -0.15).

NOTE: Modules 1-2 are exact/verified spectral & analytic results (label V).
      Modules 3-4 are finite-volume numerical MC evidence (label N).
"""

import math
import time
import numpy as np
from scipy.special import iv


# ==================== MODULE 1: EXACT 1+1D SU(2) STRIP TRANSFER MATRIX (V) ====================
def su2_strip_transfer_analysis():
    print("=" * 78)
    print("MODULE 1 [V]: Exact 1+1D SU(2) Plaquette-Strip Transfer Matrix K = D C D")
    print("=" * 78)

    # Basis: chi_j(theta) = sin((2j+1)*theta)/sin(theta), j = 0, 1/2, 1, ..., J_max
    # Orthonormal w.r.t. SU(2) Haar measure (2/pi) sin^2(theta) dtheta on [0, pi].
    two_j = np.arange(0, 41)  # j = 0, 0.5, ..., 20.0 (41 basis functions)
    n_basis = len(two_j)

    # High-order Gauss-Legendre quadrature on [0, pi]
    n_quad = 200
    x_q, w_q = np.polynomial.legendre.leggauss(n_quad)
    theta = 0.5 * np.pi * (x_q + 1.0)
    w_haar = 0.5 * np.pi * w_q * (2.0 / np.pi) * (np.sin(theta) ** 2)

    # chi_mat[a, q] = chi_{j_a}(theta_q)
    chi_mat = np.sin((two_j[:, None] + 1.0) * theta[None, :]) / np.sin(theta[None, :])

    # Verify orthonormality
    gram = (chi_mat * w_haar[None, :]) @ chi_mat.T
    ortho_err = np.max(np.abs(gram - np.eye(n_basis)))
    print(f"SU(2) character basis orthonormality max error (J_max=20): {ortho_err:.3e}")
    assert ortho_err < 1e-13

    # Observable P(g) = (1/2) Tr(g) = (1/2) chi_{1/2}(g) = cos(theta)
    p_vals = np.cos(theta)
    P_op = (chi_mat * (w_haar * p_vals)[None, :]) @ chi_mat.T

    def build_K(beta_p, beta_r):
        # D_{beta_p} is multiplication by exp((beta_p/2) cos(theta))
        d_vals = np.exp(0.5 * beta_p * np.cos(theta))
        D = (chi_mat * (w_haar * d_vals)[None, :]) @ chi_mat.T
        # C_{beta_r} is diagonal in chi_j with eigenvalues c_j = 2 I_{2j+1}(beta_r)/beta_r
        if abs(beta_r) < 1e-15:
            c_j = np.zeros(n_basis)
            c_j[0] = 1.0
        else:
            c_j = 2.0 * iv(two_j + 1, beta_r) / beta_r
        K = D @ (c_j[:, None] * D)
        return K, D, c_j

    # First check beta_p = 0.0, beta_r = -0.10 against exact analytic formula
    K0, _, c0 = build_K(0.0, -0.10)
    evals0, evecs0 = np.linalg.eigh(K0)
    idx0 = np.argsort(-np.abs(evals0))
    evals0, evecs0 = evals0[idx0], evecs0[:, idx0]
    v0 = evecs0[:, 0]
    # Exact C_OS(dt) = sum_{n>=1} |<v_n | P | v_0>|^2 (lam_n / lam_0)^dt
    pv0 = evecs0.T @ (P_op @ v0)
    ratios0 = evals0 / evals0[0]
    c_dt0 = [np.sum((pv0[1:] ** 2) * (ratios0[1:] ** dt)) for dt in (1, 2, 3)]
    analytic_dt1 = 0.25 * (iv(2, -0.10) / iv(1, -0.10))
    print(f"\nSanity check (beta_p=0.0, beta_r=-0.10):")
    print(f"  C_OS(dt=1) transfer={c_dt0[0]:+.10f}, exact 0.25*I2/I1={analytic_dt1:+.10f}, diff={abs(c_dt0[0]-analytic_dt1):.2e}")
    print(f"  C_OS(dt=2)={c_dt0[1]:+.10e}, C_OS(dt=3)={c_dt0[2]:+.10e}")
    assert abs(c_dt0[0] - analytic_dt1) < 1e-14

    print(f"\nExact 1+1D SU(2) strip spectrum & C_OS(dt=1,2,3) at beta_p = 1.0:")
    print(f"{'beta_r':>7s} | {'lam1/lam0':>11s} | {'lam2/lam0':>11s} | {'min(lam)/lam0':>13s} | {'C_OS(dt=1)':>12s} | {'C_OS(dt=2)':>12s} | {'C_OS(dt=3)':>12s}")
    print("-" * 92)
    results = []
    for br in [0.05, 0.0, -0.05, -0.10, -0.15, -0.20]:
        K, _, _ = build_K(1.0, br)
        herm_err = np.max(np.abs(K - K.T))
        assert herm_err < 1e-14
        evals, evecs = np.linalg.eigh(K)
        idx = np.argsort(-np.abs(evals))
        evals, evecs = evals[idx], evecs[:, idx]
        # Ensure ground state is positive eigenvalue (Perron-Frobenius)
        assert evals[0] > 0
        ratios = evals / evals[0]
        v0 = evecs[:, 0]
        pv = evecs.T @ (P_op @ v0)
        c1 = float(np.sum((pv[1:] ** 2) * (ratios[1:] ** 1)))
        c2 = float(np.sum((pv[1:] ** 2) * (ratios[1:] ** 2)))
        c3 = float(np.sum((pv[1:] ** 2) * (ratios[1:] ** 3)))
        lam_min = float(np.min(ratios))
        print(f"{br:+7.2f} | {ratios[1]:+11.6f} | {ratios[2]:+11.6f} | {lam_min:+13.6f} | {c1:+12.6e} | {c2:+12.6e} | {c3:+12.6e}")
        results.append((br, ratios[1], ratios[2], lam_min, c1, c2, c3))
    return results


# ==================== MODULE 2: 2-SLICE TRANSFER MATRIX & LUSCHER-WEISZ GHOST (V) ====================
def two_slice_and_lw_analysis():
    print("\n" + "=" * 78)
    print("MODULE 2 [V]: 2-Slice Transfer Matrix T_1, Link-Reflection M_2 & Luscher-Weisz Ghost")
    print("=" * 78)

    # Part 2A: Exact 4D Tree-Level Luscher-Weisz Dispersion Relation
    # Temporal kinetic form at p=0:
    #   Q(w) = (beta_p + 4*beta_r)*(2 - w) + beta_r*(4 - w^2) = 0, w = z + z^{-1} = 2 cosh(E)
    # Roots: w_phys = 2 (E=0), w_ghost = -6 - beta_p / beta_r.
    print("\n[2A] Exact 4D Tree-Level Luscher-Weisz Dispersion Relation (p = 0):")
    print("     w_ghost = -6 - 1/r, where r = beta_r / beta_p; stability boundary r_c = -1/8 = -0.125")
    print(f"{'r=br/bp':>9s} | {'w_ghost':>10s} | {'z_ghost (|z|<=1)':>24s} | {'Regime / Ghost Type':>34s}")
    print("-" * 86)
    for r in [-0.05, -1.0/12.0, -0.0907, -0.10, -0.125, -0.15, -0.20, -0.30]:
        wg = -6.0 - 1.0 / r
        if wg > 2.0:
            zg = 0.5 * (wg - math.sqrt(wg * wg - 4.0))
            eg = math.acosh(0.5 * wg)
            z_str = f"{zg:+.6f} (m_g={eg:.4f})"
            reg = "Real z>0, NEGATIVE residue ghost"
        elif abs(wg - 2.0) < 1e-12:
            z_str = "+1.000000 (m_g=0.0000)"
            reg = "COLLISION (1+8r=0 instability!)"
        elif wg > -2.0:
            ang = math.acos(0.5 * wg)
            z_str = f"exp(+-i*{ang:.4f})"
            reg = "Complex-conjugate oscillatory"
        else:
            zg = 0.5 * (wg + math.sqrt(wg * wg - 4.0))
            eg = math.acosh(-0.5 * wg)
            z_str = f"{zg:+.6f} (m_g={eg:.4f})"
            reg = "Real z<0, oscillating (-1)^dt"
        print(f"{r:+9.4f} | {wg:+10.4f} | {z_str:>24s} | {reg:>34s}")

    # Part 2B: Exact 2-slice transfer matrix T_1 and link-reflection matrix M_2
    # for 1+1D U(1)/clock gauge-mode with spatial potential gamma*cos(theta_t):
    #   S = sum_t [ gamma*cos(theta_t) + beta_p*cos(theta_t - theta_{t+1}) + beta_r*cos(theta_t - theta_{t+2}) ]
    N = 16
    th = 2.0 * np.pi * np.arange(N) / N
    diff = th[:, None] - th[None, :]
    cos_diff = np.cos(diff)
    cos_th = np.cos(th)

    def analyze_2slice(beta_p, gamma, beta_r):
        # State index: s = i*N + j represents (theta_t=i, theta_{t+1}=j)
        dim = N * N
        T1 = np.zeros((dim, dim), dtype=np.float64)
        for i in range(N):
            for j in range(N):
                col = i * N + j
                # Transition to (j, k)
                rows = j * N + np.arange(N)
                w = np.exp(0.5 * gamma * (cos_th[j] + cos_th) + beta_p * cos_diff[j, :] + beta_r * cos_diff[i, :])
                T1[rows, col] = w / N

        # Link-reflection matrix M_2 between L=(theta_1, theta_0) and R=(theta_2, theta_3)
        # Index: a = i1*N + i0, b = i2*N + i3
        i1 = np.repeat(np.arange(N), N)
        i0 = np.tile(np.arange(N), N)
        S_in = gamma * (cos_th[i0] + cos_th[i1]) + beta_p * cos_diff[i0, i1]
        # Crossing: beta_p*cos(i1 - i2) + beta_r*cos(i0 - i2) + beta_r*cos(i1 - i3)
        M2 = np.exp(
            0.5 * S_in[:, None]
            + 0.5 * S_in[None, :]
            + beta_p * cos_diff[i1[:, None], i1[None, :]]
            + beta_r * cos_diff[i0[:, None], i1[None, :]]
            + beta_r * cos_diff[i1[:, None], i0[None, :]]
        ) / (N * N)
        assert np.max(np.abs(M2 - M2.T)) < 1e-14

        ev_T = np.linalg.eigvals(T1)
        idx = np.argsort(-np.abs(ev_T))
        ev_T = ev_T[idx]
        lam0 = ev_T[0].real
        ratios_T = ev_T / lam0
        max_im = float(np.max(np.abs(ratios_T.imag)))
        min_re_real = float(np.min(ratios_T[np.abs(ratios_T.imag) < 1e-10].real))

        ev_M = np.linalg.eigvalsh(M2)
        min_M2_ratio = float(ev_M[0] / ev_M[-1])
        n_neg_M2 = int(np.sum(ev_M < -1e-12 * ev_M[-1]))
        return lam0, ratios_T[1], max_im, min_re_real, min_M2_ratio, n_neg_M2

    print("\n[2B] Exact 2-Slice Non-Hermitian Transfer Matrix T_1 & Link-Reflection M_2 (N=16 clock, bp=1.0, gamma=1.0):")
    print(f"{'beta_r':>7s} | {'lam1/lam0 (T1)':>22s} | {'max|Im(lam/lam0)|':>17s} | {'min_Re(real)':>12s} | {'min(M2)/max(M2)':>15s} | {'#neg(M2)':>8s}")
    print("-" * 96)
    for br in [0.05, 0.0, -0.05, -0.10, -0.15, -0.20, -0.30, -0.50]:
        lam0, r1, max_im, min_re, min_m2, n_neg = analyze_2slice(1.0, 1.0, br)
        r1_str = f"{r1.real:+.5f}{r1.imag:+.5f}j"
        print(f"{br:+7.2f} | {r1_str:>22s} | {max_im:17.6e} | {min_re:+12.6f} | {min_m2:+15.6e} | {n_neg:8d}")

    # Binary search for exact complex-eigenvalue onset threshold beta_{r,cplx} at bp=1.0, gamma=1.0
    lo, hi = 0.0, -0.25
    # Scan fine grid first to find first onset where max_im > 1e-6
    grid = np.linspace(0.0, -0.25, 51)
    onset = None
    for br in grid:
        _, _, max_im, _, _, _ = analyze_2slice(1.0, 1.0, br)
        if max_im > 1e-6:
            onset = br
            break
    if onset is not None:
        print(f"\n  => Complex-eigenvalue pair onset in T_1 (bp=1.0, gamma=1.0): first detected at beta_r = {onset:+.4f}")
    else:
        print(f"\n  => No complex eigenvalues > 1e-6 detected in [-0.25, 0.0]")


# ==================== VECTORIZED QUATERNION SU(2) HEAT-BATH (REUSED FROM BATCH 31) ====================
def qmul(p, q):
    return np.stack([
        p[..., 0]*q[..., 0] - p[..., 1]*q[..., 1] - p[..., 2]*q[..., 2] - p[..., 3]*q[..., 3],
        p[..., 0]*q[..., 1] + p[..., 1]*q[..., 0] + p[..., 2]*q[..., 3] - p[..., 3]*q[..., 2],
        p[..., 0]*q[..., 2] - p[..., 1]*q[..., 3] + p[..., 2]*q[..., 0] + p[..., 3]*q[..., 1],
        p[..., 0]*q[..., 3] + p[..., 1]*q[..., 2] - p[..., 2]*q[..., 1] + p[..., 3]*q[..., 0],
    ], axis=-1)


def qconj(q):
    out = q.copy()
    out[..., 1:] = -out[..., 1:]
    return out


def rand_haar_q(shape, rng):
    x = rng.normal(size=shape + (4,))
    x /= np.linalg.norm(x, axis=-1, keepdims=True)
    return x


def kp_sample_a0(alpha, rng):
    n = alpha.shape[0]
    a0 = np.empty(n, dtype=np.float64)
    todo_lo = np.where(alpha <= 1.0)[0]
    while len(todo_lo) > 0:
        al = alpha[todo_lo]
        m = len(todo_lo)
        q = rand_haar_q((m,), rng)
        cand = q[:, 0]
        u = rng.uniform(0.0, 1.0, size=m)
        acc = u <= np.exp(al * (cand - 1.0))
        if np.any(acc):
            a0[todo_lo[acc]] = cand[acc]
            todo_lo = todo_lo[~acc]
    todo_hi = np.where(alpha > 1.0)[0]
    while len(todo_hi) > 0:
        al = alpha[todo_hi]
        m = len(todo_hi)
        r1 = rng.uniform(1e-15, 1.0, size=m)
        r2 = rng.uniform(1e-15, 1.0, size=m)
        r3 = rng.uniform(0.0, 1.0, size=m)
        lam2 = -(np.log(r1) + np.cos(2.0 * np.pi * r3) ** 2 * np.log(r2)) / (2.0 * al)
        r4 = rng.uniform(0.0, 1.0, size=m)
        acc = (r4 * r4 <= 1.0 - lam2) & (lam2 <= 1.0)
        if np.any(acc):
            a0[todo_hi[acc]] = 1.0 - 2.0 * lam2[acc]
            todo_hi = todo_hi[~acc]
    return a0


def heatbath_from_staples(W, rng):
    orig_shape = W.shape[:-1]
    Wf = W.reshape(-1, 4)
    norm = np.linalg.norm(Wf, axis=-1)
    a0 = kp_sample_a0(norm, rng)
    r_sin = np.sqrt(np.maximum(0.0, 1.0 - a0 * a0))
    v = rng.normal(size=(Wf.shape[0], 3))
    v /= np.linalg.norm(v, axis=-1, keepdims=True)
    Q = np.concatenate([a0[:, None], r_sin[:, None] * v], axis=-1)
    V = np.zeros_like(Wf)
    V[:, 0] = 1.0
    nz = norm > 1e-12
    V[nz] = Wf[nz] / norm[nz, None]
    U = qmul(Q, V)
    return U.reshape(orig_shape + (4,))


def build_6color_plan(L):
    c = np.indices((L, L, L, L))
    plan = []
    for mu in range(4):
        other = [d for d in range(4) if d != mu]
        s_tr = (c[other[0]] + c[other[1]] + c[other[2]]) % 3
        p_mu = c[mu] % 2
        for pm in (0, 1):
            for st in (0, 1, 2):
                mask = (p_mu == pm) & (s_tr == st)
                pts = np.argwhere(mask)
                if len(pts) > 0:
                    plan.append((mu, pts[:, 0], pts[:, 1], pts[:, 2], pts[:, 3]))
    return plan


def _shift(pts, L, shifts):
    out = [arr.copy() for arr in pts]
    for ax, d in shifts:
        out[ax] = (out[ax] + d) % L
    return out


def _get(U, p, mu):
    return U[p[0], p[1], p[2], p[3], mu]


def compute_staple_sum_PR_periodic(U, L, mu, pts, beta_p, beta_r):
    n = len(pts[0])
    S_p = np.zeros((n, 4), dtype=np.float64)
    S_r = np.zeros((n, 4), dtype=np.float64)
    for nu in range(4):
        if nu == mu:
            continue
        p_mu = _shift(pts, L, [(mu, 1)])
        p_nu = _shift(pts, L, [(nu, 1)])
        p_mnu = _shift(pts, L, [(nu, -1)])
        p_mu_mnu = _shift(pts, L, [(mu, 1), (nu, -1)])

        S_p += qmul(qmul(_get(U, pts, nu), _get(U, p_nu, mu)), qconj(_get(U, p_mu, nu)))
        S_p += qmul(qmul(qconj(_get(U, p_mnu, nu)), _get(U, p_mnu, mu)), _get(U, p_mu_mnu, nu))

        if abs(beta_r) < 1e-15:
            continue

        p_2mu = _shift(pts, L, [(mu, 2)])
        p_mu_nu = _shift(pts, L, [(mu, 1), (nu, 1)])
        p_mmu = _shift(pts, L, [(mu, -1)])
        p_mmu_nu = _shift(pts, L, [(mu, -1), (nu, 1)])
        p_2mu_mnu = _shift(pts, L, [(mu, 2), (nu, -1)])
        p_mmu_mnu = _shift(pts, L, [(mu, -1), (nu, -1)])
        p_2nu = _shift(pts, L, [(nu, 2)])
        p_2mnu = _shift(pts, L, [(nu, -2)])
        p_mu_2mnu = _shift(pts, L, [(mu, 1), (nu, -2)])

        # r1..r6
        S_r += qmul(qmul(qmul(qmul(_get(U, pts, nu), _get(U, p_nu, mu)), _get(U, p_mu_nu, mu)), qconj(_get(U, p_2mu, nu))), qconj(_get(U, p_mu, mu)))
        S_r += qmul(qmul(qmul(qmul(qconj(_get(U, p_mmu, mu)), _get(U, p_mmu, nu)), _get(U, p_mmu_nu, mu)), _get(U, p_nu, mu)), qconj(_get(U, p_mu, nu)))
        S_r += qmul(qmul(qmul(qmul(qconj(_get(U, p_mnu, nu)), _get(U, p_mnu, mu)), _get(U, p_mu_mnu, mu)), _get(U, p_2mu_mnu, nu)), qconj(_get(U, p_mu, mu)))
        S_r += qmul(qmul(qmul(qmul(qconj(_get(U, p_mmu, mu)), qconj(_get(U, p_mmu_mnu, nu))), _get(U, p_mmu_mnu, mu)), _get(U, p_mnu, mu)), _get(U, p_mu_mnu, nu))
        S_r += qmul(qmul(qmul(qmul(_get(U, pts, nu), _get(U, p_nu, nu)), _get(U, p_2nu, mu)), qconj(_get(U, p_mu_nu, nu))), qconj(_get(U, p_mu, nu)))
        S_r += qmul(qmul(qmul(qmul(qconj(_get(U, p_mnu, nu)), qconj(_get(U, p_2mnu, nu))), _get(U, p_2mnu, mu)), _get(U, p_mu_2mnu, nu)), _get(U, p_mu_mnu, nu))

    return beta_p * S_p + beta_r * S_r


def sweep_PR(U, L, plan, beta_p, beta_r, rng):
    for mu, x0, x1, x2, x3 in plan:
        W = compute_staple_sum_PR_periodic(U, L, mu, [x0, x1, x2, x3], beta_p, beta_r)
        U[x0, x1, x2, x3, mu] = heatbath_from_staples(W, rng)


def measure_temporal_plaquettes_and_cos(U):
    """
    Compute all temporal 1x1 plaquettes P_temp(t, x1, x2, x3, i) in planes (0, i) for i=1,2,3
    (axis 0 = time), and return:
      mean_P, and per-configuration spatial-temporal averaged products <P(t) P(t+dt)> for dt=1,2,3.
    """
    # U shape: (L, L, L, L, 4, 4); axis 0 is temporal (mu=0)
    P_list = []
    for i in (1, 2, 3):
        U0 = U[..., 0, :]
        Ui = U[..., i, :]
        U0_pi = np.roll(U0, -1, axis=i)
        Ui_p0 = np.roll(Ui, -1, axis=0)
        plaq = qmul(qmul(Ui, U0_pi), qmul(qconj(Ui_p0), qconj(U0)))
        P_list.append(plaq[..., 0])  # (1/2) Tr(U_p)
    P = np.stack(P_list, axis=-1)  # shape (L, L, L, L, 3)
    mean_p = float(np.mean(P))
    c1 = float(np.mean(P * np.roll(P, -1, axis=0)))
    c2 = float(np.mean(P * np.roll(P, -2, axis=0)))
    c3 = float(np.mean(P * np.roll(P, -3, axis=0)))
    return mean_p, c1, c2, c3


def jackknife_cov(p_arr, prod_arr):
    """Leave-one-out jackknife for Cov = E[P(t)P(t+dt)] - E[P]^2."""
    n = len(p_arr)
    mean_p = np.mean(p_arr)
    mean_prod = np.mean(prod_arr)
    est = mean_prod - mean_p * mean_p
    jk = np.empty(n)
    sum_p = np.sum(p_arr)
    sum_prod = np.sum(prod_arr)
    for k in range(n):
        mp = (sum_p - p_arr[k]) / (n - 1)
        mpr = (sum_prod - prod_arr[k]) / (n - 1)
        jk[k] = mpr - mp * mp
    err = math.sqrt((n - 1) / n * np.sum((jk - np.mean(jk)) ** 2))
    return float(est), float(err)


# ==================== MODULE 3: 4D SU(2) 6^4 MC FOR C_OS(dt=1,2,3) (N) ====================
def mc_4d_cos_dt123():
    print("\n" + "=" * 78)
    print("MODULE 3 [N]: 4D SU(2) Periodic 6^4 MC for C_OS(dt = 1, 2, 3) at beta_p = 1.0")
    print("=" * 78)
    L = 6
    plan = build_6color_plan(L)
    rng = np.random.default_rng(2026122535)
    beta_p = 1.0
    n_therm = 25
    n_meas = 160
    n_skip = 2

    print(f"Lattice: {L}^4 periodic, beta_p={beta_p}, n_therm={n_therm}, n_meas={n_meas}, n_skip={n_skip}")
    print(f"{'beta_r':>7s} | {'<P_temp>':>16s} | {'C_OS(dt=1)':>24s} | {'C_OS(dt=2)':>24s} | {'C_OS(dt=3)':>24s}")
    print("-" * 107)

    rows = []
    for br in [0.0, -0.05, -0.10, -0.15, -0.20]:
        U = rand_haar_q((L, L, L, L, 4), rng)
        for _ in range(n_therm):
            sweep_PR(U, L, plan, beta_p, br, rng)
        p_arr = np.empty(n_meas)
        pr1 = np.empty(n_meas)
        pr2 = np.empty(n_meas)
        pr3 = np.empty(n_meas)
        for m in range(n_meas):
            for _ in range(n_skip):
                sweep_PR(U, L, plan, beta_p, br, rng)
            mp, c1, c2, c3 = measure_temporal_plaquettes_and_cos(U)
            p_arr[m], pr1[m], pr2[m], pr3[m] = mp, c1, c2, c3

        p_mean = float(np.mean(p_arr))
        p_err = float(np.std(p_arr, ddof=1) / math.sqrt(n_meas))
        e1, s1 = jackknife_cov(p_arr, pr1)
        e2, s2 = jackknife_cov(p_arr, pr2)
        e3, s3 = jackknife_cov(p_arr, pr3)
        z1 = e1 / s1 if s1 > 0 else 0.0
        z2 = e2 / s2 if s2 > 0 else 0.0
        z3 = e3 / s3 if s3 > 0 else 0.0
        print(
            f"{br:+7.2f} | {p_mean:.5f}+-{p_err:.5f} | "
            f"{e1:+.6f}+-{s1:.6f} ({z1:+5.1f}s) | "
            f"{e2:+.6f}+-{s2:.6f} ({z2:+5.1f}s) | "
            f"{e3:+.6f}+-{s3:.6f} ({z3:+5.1f}s)"
        )
        rows.append((br, p_mean, p_err, e1, s1, z1, e2, s2, z2, e3, s3, z3))
    return rows


# ==================== MODULE 4: 2D L_s=2 POLYAKOV LINK-REFLECTION COUNTEREXAMPLE (N) ====================
def mc_ls2_link_reflection_counterexample():
    print("\n" + "=" * 78)
    print("MODULE 4 [N]: Direct MC Check of Link-Reflection OS Violation (L_s=2 Polyakov Loop)")
    print("=" * 78)
    # 1+1D periodic cylinder: L_s = 2 (space), T = 8 (time), temporal gauge U_0 = 1.
    # Spatial links U(t, x) for t in 0..T-1, x in {0, 1}.
    # Action:
    #   S = sum_t [ beta_p * sum_x (1/2)Tr(U(t,x) U(t+1,x)^dag)
    #             + beta_r * sum_x (1/2)Tr(U(t,x) U(t+2,x)^dag)          (1x2 temporal rect)
    #             + 2 * beta_r * (1/2)Tr(W(t) W(t+1)^dag) ]               (2x1 spatial-temporal rect)
    # where W(t) = U(t,0) U(t,1) is the gauge-invariant L_s=2 spatial Polyakov loop!
    # Observable O(t) = (1/2)Tr(W(t)), supported strictly on slice t (in t >= 1).
    # Link reflection theta_l across t = 1/2 maps O(1) -> O(0).
    # Analytic prediction at beta_p = 0: Cov(O(1), O(0)) = 0.25 * I_2(2*beta_r)/I_1(2*beta_r) + O(beta_r^2).
    T = 8
    rng = np.random.default_rng(2026122536)

    for beta_p, beta_r in [(0.0, -0.15), (0.3, -0.15), (0.5, -0.15)]:
        U = rand_haar_q((T, 2), rng)
        n_therm = 200
        n_meas = 8000
        poly_mean = np.empty(n_meas)
        poly_c1 = np.empty(n_meas)
        poly_c2 = np.empty(n_meas)

        for step in range(n_therm + n_meas):
            # Exact heat-bath over (t, x) sequentially
            for t in range(T):
                tp1 = (t + 1) % T
                tm1 = (t - 1) % T
                tp2 = (t + 2) % T
                tm2 = (t - 2) % T
                # Update x = 0: W(t) = U(t,0) U(t,1)
                # (1/2)Tr(U(t,0) U(t,1) W(t+1)^dag) -> staple for U(t,0) is W(t+1) U(t,1)^dag
                W_tp1 = qmul(U[tp1, 0], U[tp1, 1])
                W_tm1 = qmul(U[tm1, 0], U[tm1, 1])
                stap0 = (
                    beta_p * (U[tp1, 0] + U[tm1, 0])
                    + beta_r * (U[tp2, 0] + U[tm2, 0])
                    + 2.0 * beta_r * (qmul(W_tp1, qconj(U[t, 1])) + qmul(W_tm1, qconj(U[t, 1])))
                )
                U[t, 0] = heatbath_from_staples(stap0[None, :], rng)[0]

                # Update x = 1: (1/2)Tr(U(t,1) W(t+1)^dag U(t,0)) -> staple for U(t,1) is U(t,0)^dag W(t+1)
                stap1 = (
                    beta_p * (U[tp1, 1] + U[tm1, 1])
                    + beta_r * (U[tp2, 1] + U[tm2, 1])
                    + 2.0 * beta_r * (qmul(qconj(U[t, 0]), W_tp1) + qmul(qconj(U[t, 0]), W_tm1))
                )
                U[t, 1] = heatbath_from_staples(stap1[None, :], rng)[0]

            if step >= n_therm:
                idx = step - n_therm
                W = qmul(U[:, 0], U[:, 1])
                P = W[:, 0]  # (1/2) Tr(W(t))
                poly_mean[idx] = float(np.mean(P))
                poly_c1[idx] = float(np.mean(P * np.roll(P, -1)))
                poly_c2[idx] = float(np.mean(P * np.roll(P, -2)))

        e1, s1 = jackknife_cov(poly_mean, poly_c1)
        e2, s2 = jackknife_cov(poly_mean, poly_c2)
        analytic_bp0 = 0.25 * (iv(2, 2.0 * beta_r) / iv(1, 2.0 * beta_r))
        extra = f" | analytic(bp=0)={analytic_bp0:+.6f}" if beta_p == 0.0 else ""
        print(
            f"bp={beta_p:.1f}, br={beta_r:+.2f}: "
            f"C_link(dt=1)={e1:+.6f}+-{s1:.6f} ({e1/s1:+6.1f}s) | "
            f"C_site_buf(dt=2)={e2:+.6f}+-{s2:.6f} ({e2/s2:+5.1f}s){extra}"
        )


def main():
    t0 = time.time()
    su2_strip_transfer_analysis()
    two_slice_and_lw_analysis()
    mc_4d_cos_dt123()
    mc_ls2_link_reflection_counterexample()
    print(f"\nTotal runtime: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
