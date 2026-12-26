r"""
Batch 48 — Hostile Independent Red Team Audit of Astra's Continuum Interface Proofs & Checkers
(fork/research/astra-continuum-interface, commits 7aa70fa, a3f44da, 25c36ae).

Division 5 (Adversarial Red Team) — 6-Division Autonomous Yang-Mills Research Organization.
Run with: py D:\yang-mills-wilson-audit\m153\redteam_audit_astra_batch48.py
"""
from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction as Q
import numpy as np
from scipy.stats import poisson


def banner(title: str) -> None:
    print(f"\n{'=' * 78}\n{title}\n{'=' * 78}")


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    print(f"  [PASS] {msg}")


# =============================================================================
# Quaternion & SU(2) helpers
# =============================================================================
def q_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Multiply two quaternions (w, x, y, z)."""
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ], dtype=float)


def q_conj(a: np.ndarray) -> np.ndarray:
    return np.array([a[0], -a[1], -a[2], -a[3]], dtype=float)


def q_exp_imag(u: np.ndarray) -> np.ndarray:
    """exp(u) for pure imaginary quaternion u = (u1, u2, u3) -> unit quaternion."""
    nrm = float(np.linalg.norm(u))
    if nrm == 0.0:
        return np.array([1.0, 0.0, 0.0, 0.0])
    s = math.sin(nrm) / nrm
    return np.array([math.cos(nrm), u[0] * s, u[1] * s, u[2] * s], dtype=float)


def random_unit_quaternions(rng: np.random.Generator, count: int) -> np.ndarray:
    v = rng.normal(size=(count, 4))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v


def purity_and_alpha(p: np.ndarray) -> tuple[float, float, float]:
    """Given joint probability matrix p (sum p = 1, p >= 0), return (A(p), z(p), alpha(p))."""
    assert np.all(p >= -1e-15), f"Negative probability entry: {p.min()}"
    p = np.maximum(p, 0.0)
    p = p / p.sum()
    M = np.sqrt(p)
    G = M.T @ M
    A = float(np.sum(G * G))
    A = min(max(A, 1e-300), 1.0)
    z = -math.log(A)
    alpha = math.acos(min(1.0, A ** 0.25))
    return A, z, alpha


# =============================================================================
# VECTOR 1: FiniteCuts.md — 5-Coordinate Simplex Seam Expansion
# =============================================================================
def audit_vector_1(rng: np.random.Generator) -> None:
    banner("VECTOR 1: FiniteCuts.md — 5-Coordinate Simplex Seam Expansion")

    # 1.1 Construct regular 4-simplex vertices in R^4 from sqrt(5/4)*(e_i - 1/5) in 1^\perp \subset R^5
    E5 = np.eye(5) - 0.2 * np.ones((5, 5))
    # Orthonormal basis for 1^\perp in R^5 via QR of Helmert vectors
    H = np.zeros((5, 4))
    for k in range(4):
        H[:k + 1, k] = 1.0
        H[k + 1, k] = -(k + 1)
        H[:, k] /= np.linalg.norm(H[:, k])
    V = math.sqrt(5.0 / 4.0) * (E5 @ H)  # shape (5, 4)

    norms = np.linalg.norm(V, axis=1)
    gram = V @ V.T
    expected_gram = np.full((5, 5), -0.25)
    np.fill_diagonal(expected_gram, 1.0)
    check(np.allclose(norms, 1.0, atol=1e-14), "Simplex vertices are unit vectors in R^4")
    check(np.allclose(V.sum(axis=0), 0.0, atol=1e-14), "Simplex vertices sum to 0")
    check(np.allclose(gram, expected_gram, atol=1e-14), "v_i . v_j = -1/4 for i != j")
    check(np.allclose(V.T @ V, 1.25 * np.eye(4), atol=1e-14), "sum_i v_i v_i^T = (5/4) I_4")

    # 1.2 Test 10,000 random & adversarial pairs (x, y) on S^3
    X = random_unit_quaternions(rng, 9900)
    Y = random_unit_quaternions(rng, 9900)
    # Append adversarial pairs: identical, antipodal, simplex vertices & antipodes
    adv_x = np.vstack([V, -V, V, -V, random_unit_quaternions(rng, 80)])
    adv_y = np.vstack([V, V, -V, -V, adv_x[20:]])  # includes x=y and x=-y
    X = np.vstack([X, adv_x])
    Y = np.vstack([Y, adv_y])

    vx = X @ V.T  # (N, 5)
    vy = Y @ V.T  # (N, 5)
    check(float((1.0 + vx).min()) >= -1e-15 and float((1.0 + vy).min()) >= -1e-15,
          "1 + v_i . x >= 0 everywhere on S^3 (nonnegativity verified on 10,000 pairs)")

    lhs = 4.0 + np.sum(X * Y, axis=1)
    rhs = 0.8 * np.sum((1.0 + vx) * (1.0 + vy), axis=1)
    max_err = float(np.max(np.abs(lhs - rhs)))
    check(max_err < 1e-13, f"4 + x.y = (4/5) sum_i (1+v_i.x)(1+v_i.y) exact (max err {max_err:.2e})")

    # 1.3 Direct feature sum sum_{|r|<=D} b_r(x) b_r(y) vs rotation-invariant truncated kernel
    beta = 2.3
    D = 4
    multi_idx = []
    for r in itertools.product(range(D + 1), repeat=5):
        if sum(r) <= D:
            multi_idx.append(r)
    check(len(multi_idx) == math.comb(D + 5, 5),
          f"Per-link alphabet size = C(D+5, 5) = {len(multi_idx)} for D={D}")

    def eval_b(pts: np.ndarray, beta_val: float) -> np.ndarray:
        # returns shape (len(pts), len(multi_idx))
        factors = np.maximum(0.0, 1.0 + pts @ V.T)
        out = np.empty((len(pts), len(multi_idx)), dtype=float)
        c0 = math.exp(-2.0 * beta_val)
        for j, r in enumerate(multi_idx):
            deg = sum(r)
            denom = math.sqrt(math.prod(math.factorial(ri) for ri in r))
            pref = c0 * ((0.8 * beta_val) ** (0.5 * deg)) / denom
            col = np.ones(len(pts), dtype=float)
            for coord, power in enumerate(r):
                if power:
                    col *= factors[:, coord] ** power
            out[:, j] = pref * col
        return out

    sub_X = X[-120:]
    sub_Y = Y[-120:]
    Bx = eval_b(sub_X, beta)
    By = eval_b(sub_Y, beta)
    check(float(Bx.min()) >= 0.0 and float(By.min()) >= 0.0, "Feature entries b_r(x) >= 0 everywhere")
    K_feat = Bx @ By.T
    dots = sub_X @ sub_Y.T
    K_trunc = math.exp(-4.0 * beta) * sum(
        ((beta * (4.0 + dots)) ** k) / math.factorial(k) for k in range(D + 1)
    )
    check(float(np.max(np.abs(K_feat - K_trunc))) < 1e-12,
          "sum_{|r|<=D} b_r(x) b_r(y) == exp(-4*beta) sum_{k=0}^D [beta(4+x.y)]^k / k! exact")

    # 1.4 Verify exact Poisson parameter is 5*beta (NOT 4*beta or 2*beta!)
    for beta_test in [0.5, 2.0, 6.0, 15.0]:
        D_test = int(math.ceil(6.0 * beta_test))
        # At x = y, x.y = 1 => lambda = 5*beta
        ratio_xy1 = poisson.cdf(D_test, 5.0 * beta_test)
        eps_5 = poisson.sf(D_test, 5.0 * beta_test)
        eps_4 = poisson.sf(D_test, 4.0 * beta_test)
        check(abs(ratio_xy1 - (1.0 - eps_5)) < 1e-15,
              f"beta={beta_test}: at x=y, K_D/K_inf = Pr(Pois(5*beta)<=D) = {ratio_xy1:.12f}")
        check(eps_5 > eps_4,
              f"beta={beta_test}: 5*beta tail ({eps_5:.3e}) strictly exceeds 4*beta tail ({eps_4:.3e}); 4*beta would be UNSOUND")

    # 1.5 Verify Chernoff tail bound, error bound -4m log(1-eps) <= eta, and logarithmic scaling
    for a_inv in [10, 100, 1000, 10000]:
        beta_log = 2.0 * math.log(a_inv) + 1.0  # logarithmic tuning beta ~ c log(1/a)
        L_phys = 1.0
        n_lat = 2 * math.ceil(L_phys * a_inv / 2.0)
        m_links = 3 * (2 * n_lat) ** 3
        eta = 1e-3
        d = max(math.ceil(10.0 * math.e * beta_log), math.ceil(math.log2(8.0 * m_links / eta)))
        D_req = d - 1
        eps_exact = float(poisson.sf(D_req, 5.0 * beta_log))
        eps_chernoff = (5.0 * math.e * beta_log / d) ** d
        eps_pow2 = 2.0 ** (-d)
        bound_4m = -4.0 * m_links * math.log1p(-eps_exact) if eps_exact > 0 else 0.0
        check(eps_exact <= eps_chernoff <= eps_pow2 + 1e-18 and bound_4m <= eta,
              f"1/a={a_inv:5d}, beta={beta_log:5.2f}, D={D_req:3d}: eps={eps_exact:.2e} <= 2^-d={eps_pow2:.2e}, -4m log(1-eps)={bound_4m:.2e} <= eta={eta}")

    # 1.6 Multi-link SU(2) discretized transfer matrix T = P M K^{\otimes m} M P seam truncation test
    # Use a discrete subgroup / finite set of SU(2) states + gauge orbit averaging
    S_pts = random_unit_quaternions(rng, 6)
    gauge_grp = np.array([
        [1, 0, 0, 0],
        [-1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ], dtype=float)
    # 2 links per slice (m=2), 6^2 = 36 configurations
    configs = [(i, j) for i in range(len(S_pts)) for j in range(len(S_pts))]
    N_cfg = len(configs)
    beta_su2 = 1.2
    D_su2 = 6
    # Single-link exact & truncated kernels on S_pts
    dots_S = S_pts @ S_pts.T
    K_inf_1 = np.exp(beta_su2 * dots_S)
    K_D_1 = math.exp(-4.0 * beta_su2) * sum(
        ((beta_su2 * (4.0 + dots_S)) ** k) / math.factorial(k) for k in range(D_su2 + 1)
    )
    # Spatial multiplier M(x_1, x_2) = exp((beta/2) * Re(x_1 * conj(x_2)))
    M_diag = np.array([math.exp(0.5 * beta_su2 * float(np.dot(S_pts[i], S_pts[j]))) for i, j in configs])
    # Exact product kernel K^{\otimes 2} and truncated K_D^{\otimes 2}
    K_inf_2 = np.kron(K_inf_1, K_inf_1)
    K_D_2 = np.kron(K_D_1, K_D_1)
    # Positive stochastic gauge-like averaging projector P (symmetric positive matrix)
    P_raw = np.eye(N_cfg)
    for idx_a, (i1, i2) in enumerate(configs):
        for idx_b, (j1, j2) in enumerate(configs):
            if i1 == j1 or i2 == j2:
                P_raw[idx_a, idx_b] += 0.1
    P_proj = P_raw / P_raw.sum(axis=1, keepdims=True)
    P_proj = 0.5 * (P_proj + P_proj.T)

    T_exact = P_proj @ (M_diag[:, None] * K_inf_2 * M_diag[None, :]) @ P_proj
    T_trunc = P_proj @ (M_diag[:, None] * K_D_2 * M_diag[None, :]) @ P_proj
    eps_su2 = float(poisson.sf(D_su2, 5.0 * beta_su2))
    gamma_su2 = (1.0 - eps_su2) ** 2
    min_ratio = float(np.min(T_trunc / T_exact))
    max_ratio = float(np.max(T_trunc / T_exact))
    check(min_ratio >= gamma_su2 - 1e-12 and max_ratio <= 1.0 + 1e-12,
          f"2-link SU(2) T_D/T in [{min_ratio:.6f}, {max_ratio:.6f}] vs [gamma={gamma_su2:.6f}, 1]")

    for l_half in [1, 2, 3]:
        Tl_1 = np.linalg.matrix_power(T_exact, l_half - 1)
        L_pow_2 = np.trace(np.linalg.matrix_power(T_trunc @ Tl_1, 2))
        L_pow_4 = np.trace(np.linalg.matrix_power(T_trunc @ Tl_1, 4))
        T_pow_2 = np.trace(np.linalg.matrix_power(T_exact, 2 * l_half))
        T_pow_4 = np.trace(np.linalg.matrix_power(T_exact, 4 * l_half))
        z_exact = -math.log(T_pow_4 / (T_pow_2 ** 2))
        z_trunc = -math.log(L_pow_4 / (L_pow_2 ** 2))
        bound_z = -4.0 * math.log(gamma_su2)
        check(abs(z_exact - z_trunc) <= bound_z + 1e-12,
              f"l={l_half}: |z - z_D| = {abs(z_exact - z_trunc):.6e} <= -4m log(1-eps) = {bound_z:.6e}")


# =============================================================================
# VECTOR 2: WilsonRotation.md — Collective Rotation Bit Bound
# =============================================================================
def audit_vector_2(rng: np.random.Generator) -> None:
    banner("VECTOR 2: WilsonRotation.md — Collective Rotation Bit Bound")

    # 2.1 Adversarial SU(2) plaquette second derivative test
    max_ratio_sq = 0.0
    for _ in range(2000):
        xs = random_unit_quaternions(rng, 4)
        us = rng.normal(size=(4, 3))
        if _ < 200:
            # Adversarial: align all speeds along same axis and make plaquette = identity
            axis = np.array([1.0, 0.0, 0.0])
            us = np.abs(rng.normal(size=(4, 1))) * axis[None, :]
            xs[0] = xs[1] = xs[2] = xs[3] = np.array([1.0, 0.0, 0.0, 0.0])
        h = 1e-5
        def plaq_re(t: float) -> float:
            q1 = q_mul(q_exp_imag(t * us[0]), xs[0])
            q2 = q_mul(q_exp_imag(t * us[1]), xs[1])
            q3 = q_conj(q_mul(q_exp_imag(t * us[2]), xs[2]))
            q4 = q_conj(q_mul(q_exp_imag(t * us[3]), xs[3]))
            return q_mul(q_mul(q1, q2), q_mul(q3, q4))[0]
        d2 = (plaq_re(h) - 2.0 * plaq_re(0.0) + plaq_re(-h)) / (h * h)
        bound_sum_sq = (sum(float(np.linalg.norm(u)) for u in us)) ** 2
        bound_4 = 4.0 * sum(float(np.dot(u, u)) for u in us)
        if bound_sum_sq > 1e-12:
            max_ratio_sq = max(max_ratio_sq, abs(d2) / bound_sum_sq)
        assert abs(d2) <= bound_sum_sq + 1e-6, f"Plaquette d2={d2} > (sum|u|)^2={bound_sum_sq}"
        assert abs(d2) <= bound_4 + 1e-6
    check(max_ratio_sq <= 1.0 + 1e-5,
          f"2000 SU(2) plaquettes: |d^2 Re(U_p)/dt^2| <= (sum|u_k|)^2 <= 4 sum|u_k|^2 (max saturation {max_ratio_sq:.6f})")

    # 2.2 Adversarial finite kernels with extreme dynamic range (cyclic shift U)
    worst_bit_ratio = 0.0
    for trial in range(300):
        N, M = 10, 8
        if trial < 100:
            # Extreme contrast log-normal kernels
            K = np.exp(rng.normal(scale=4.0, size=(N, M)))
        elif trial < 200:
            # Near-rank-1 + adversarial spike
            u = np.exp(rng.normal(scale=2.0, size=(N, 1)))
            v = np.exp(rng.normal(scale=2.0, size=(1, M)))
            K = u @ v + 1e-3 * np.exp(rng.normal(scale=3.0, size=(N, M)))
        else:
            # Block-structured sharp steps
            K = np.full((N, M), 1e-3)
            for i in range(N):
                K[i, i % M] = 10.0
                K[i, (i + 1) % M] = 2.0
        K /= np.linalg.norm(K)
        KU = np.roll(K, -1, axis=0)
        KU_inv = np.roll(K, 1, axis=0)
        # Exact worst-case e^C = max K(x,z)^2 / (K(Ux,z) K(U^-1 x,z))
        eC = float(np.max((K * K) / (KU * KU_inv)))
        g = K.T @ K
        A = float(np.sum(g * g))
        # Exact MGF E_W[e^{\pm Delta}]
        # E_W[e^\Delta] = A^-1 sum_{x,y,z} KU(x,y) (K(x,z)^2 / KU(x,z)) g(y,z)
        ratio_mat = (K * K) / KU
        mgf_plus = float(np.sum((KU.T @ ratio_mat) * g)) / A
        mgf_minus = float(np.sum((ratio_mat.T @ KU) * g)) / A
        assert 1.0 - 1e-11 <= mgf_plus <= eC * (1.0 + 1e-11), f"mgf_plus={mgf_plus}, eC={eC}"
        assert 1.0 - 1e-11 <= mgf_minus <= eC * (1.0 + 1e-11), f"mgf_minus={mgf_minus}, eC={eC}"
        # Random rotation bit deletion: K' = sqrt((K^2 + KU^2)/2)
        K_prime = np.sqrt(0.5 * (K * K + KU * KU))
        g_prime = K_prime.T @ K_prime
        A_prime = float(np.sum(g_prime * g_prime))
        bound_A = 0.5 * (1.0 + eC)
        assert 1.0 - 1e-11 <= A_prime / A <= bound_A * (1.0 + 1e-11), \
            f"A'/A={A_prime/A} violates [1, {bound_A}]"
        if bound_A > 1.0 + 1e-9:
            worst_bit_ratio = max(worst_bit_ratio, (A_prime / A - 1.0) / (bound_A - 1.0))
    check(True, f"300 extreme-contrast adversarial kernels satisfy 1 <= A'/A <= (1+e^C)/2 (max excess ratio {worst_bit_ratio:.4f})")

    # 2.3 Continuous SU(2) cut kernel with spatial half-action + temporal link + iterated rotations
    # Single spatial link x in S^3, discretized on a cyclic subgroup of rotations exp(k * theta * n)
    # so U_t is an EXACT Haar-preserving translation on the discrete group!
    G_size = 24
    axis1 = np.array([1.0, 0.0, 0.0])
    angles = np.linspace(0.0, 2.0 * math.pi, G_size, endpoint=False)
    # Build 2-link slice (x1, x2) where x1, x2 live in U(1) subgroup of SU(2) (exact discrete Haar!)
    # Spatial half-action: (beta/2) * Re(x1 * conj(x2)), temporal: beta * Re(x1 * conj(y1)) + beta * Re(x2 * conj(y2))
    beta_rot = 1.5
    # Index (i1, i2) -> angle (theta1, theta2)
    def build_K_2link() -> np.ndarray:
        N2 = G_size * G_size
        K = np.zeros((N2, N2))
        for i1 in range(G_size):
            for i2 in range(G_size):
                row = i1 * G_size + i2
                s_x = 0.5 * beta_rot * math.cos(angles[i1] - angles[i2])
                for j1 in range(G_size):
                    for j2 in range(G_size):
                        col = j1 * G_size + j2
                        s_y = 0.5 * beta_rot * math.cos(angles[j1] - angles[j2])
                        t_xy = beta_rot * (math.cos(angles[i1] - angles[j1]) + math.cos(angles[i2] - angles[j2]))
                        K[row, col] = math.exp(s_x + s_y + t_xy)
        K /= np.linalg.norm(K)
        return K

    K0 = build_K_2link()
    # Collective rotation U: shift link 1 by d1=1 step, link 2 by d2=2 steps
    # Speeds: |u1| = 2*pi/G_size, |u2| = 4*pi/G_size
    # In this 2-link model: 1 spatial plaquette (weight beta/2, both links moving) => (beta/2)*(|u1|+|u2|)^2
    # + 2 temporal plaquettes (weight beta each, 1 link moving) => beta*(|u1|^2 + |u2|^2)
    u1 = 2.0 * math.pi / G_size
    u2 = 4.0 * math.pi / G_size
    C_model = 0.5 * beta_rot * ((u1 + u2) ** 2) + beta_rot * (u1 ** 2 + u2 ** 2)

    def shift_2link(Kmat: np.ndarray, d1: int, d2: int) -> np.ndarray:
        K4 = Kmat.reshape(G_size, G_size, G_size * G_size)
        K4 = np.roll(np.roll(K4, -d1, axis=0), -d2, axis=1)
        return K4.reshape(G_size * G_size, G_size * G_size)

    K_plus = shift_2link(K0, 1, 2)
    K_minus = shift_2link(K0, -1, -2)
    emp_eC = float(np.max((K0 * K0) / (K_plus * K_minus)))
    check(emp_eC <= math.exp(C_model) + 1e-12,
          f"2-link SU(2) cut: empirical max K^2/(KU*KU^-1)={emp_eC:.6f} <= exp(C)={math.exp(C_model):.6f}")

    # Test 2-step iterated random rotation bits (log-sum-exp preservation of lower log curvature!)
    K1 = np.sqrt(0.5 * (K0 * K0 + K_plus * K_plus))
    K1_p = shift_2link(K1, 1, -1)
    K1_m = shift_2link(K1, -1, 1)
    u1_b = 2.0 * math.pi / G_size
    u2_b = 2.0 * math.pi / G_size
    C_step2 = 0.5 * beta_rot * ((u1_b + u2_b) ** 2) + beta_rot * (u1_b ** 2 + u2_b ** 2)
    emp_eC2 = float(np.max((K1 * K1) / (K1_p * K1_m)))
    check(emp_eC2 <= math.exp(C_step2) + 1e-12,
          f"Iterated log-sum-exp curvature preserved: emp={emp_eC2:.6f} <= exp(C_2)={math.exp(C_step2):.6f}")

    K2 = np.sqrt(0.5 * (K1 * K1 + K1_p * K1_p))
    A0 = float(np.sum((K0.T @ K0) ** 2))
    A1 = float(np.sum((K1.T @ K1) ** 2))
    A2 = float(np.sum((K2.T @ K2) ** 2))
    z_loss = math.log(A2 / A0)
    z_bound = math.log(0.5 * (1.0 + math.exp(C_model))) + math.log(0.5 * (1.0 + math.exp(C_step2)))
    check(0.0 <= z_loss <= z_bound + 1e-12,
          f"2-step iterated rotation bit loss: z0-z2={z_loss:.6f} <= sum log((1+e^Cj)/2)={z_bound:.6f}")

    # 2.4 Shear rotation: shift link 2 by a function of unrotated link 1!
    K_sh_p = np.zeros_like(K0)
    K_sh_m = np.zeros_like(K0)
    K0_4 = K0.reshape(G_size, G_size, G_size * G_size)
    Ksp_4 = K_sh_p.reshape(G_size, G_size, G_size * G_size)
    Ksm_4 = K_sh_m.reshape(G_size, G_size, G_size * G_size)
    for i1 in range(G_size):
        d2_shear = 1 if (i1 % 2 == 0) else -2  # depends measurably on unrotated link 1 only
        Ksp_4[i1] = np.roll(K0_4[i1], -d2_shear, axis=0)
        Ksm_4[i1] = np.roll(K0_4[i1], d2_shear, axis=0)
    # Max speed on link 2 is 2 * (2*pi/G_size); link 1 speed = 0
    u2_max = 4.0 * math.pi / G_size
    C_shear = 0.5 * beta_rot * (u2_max ** 2) + beta_rot * (u2_max ** 2)
    emp_eC_sh = float(np.max((K0 * K0) / (K_sh_p * K_sh_m)))
    K_sh_prime = np.sqrt(0.5 * (K0 * K0 + K_sh_p * K_sh_p))
    A_sh = float(np.sum((K_sh_prime.T @ K_sh_prime) ** 2))
    check(emp_eC_sh <= math.exp(C_shear) + 1e-12 and 1.0 <= A_sh / A0 <= 0.5 * (1.0 + math.exp(C_shear)) + 1e-12,
          f"Shear rotation (u2=f(x1)): emp_eC={emp_eC_sh:.4f}<=e^C={math.exp(C_shear):.4f}, A'/A={A_sh/A0:.6f}<={(1+math.exp(C_shear))/2:.6f}")


# =============================================================================
# VECTOR 3: SpatialCompression.md — Whole-Cut Compression & Row Selection
# =============================================================================
def audit_vector_3(rng: np.random.Generator) -> None:
    banner("VECTOR 3: SpatialCompression.md — Whole-Cut Compression & Row Selection")

    def make_kernel(kind: str, n: int) -> np.ndarray:
        if kind == "full_rank":
            F = np.abs(rng.normal(size=(n, n))) + 0.1
            K = F @ F.T
        elif kind == "rank_deficient":
            F = np.abs(rng.normal(size=(n, 3))) + 0.05
            K = F @ F.T
        elif kind == "near_singular":
            F = np.abs(rng.normal(size=(n, n))) + 0.1
            # Scale columns exponentially to create ill-conditioning while keeping K entrywise nonnegative & PSD
            scales = np.array([10.0 ** (-0.8 * j) for j in range(n)])
            F = F * scales[None, :]
            K = F @ F.T
        elif kind == "high_entropy":
            # Close to diagonal => large S = Tr(K) / ||K||_F
            K = np.eye(n) + 0.05 * np.abs(rng.normal(size=(n, n)))
            K = K @ K.T
        elif kind == "repeated_rows":
            F = np.abs(rng.normal(size=(n // 2, 4))) + 0.1
            F = np.vstack([F, F])  # exact duplicate rows
            K = F @ F.T
        else:
            raise ValueError(kind)
        K /= np.linalg.norm(K)  # so Tr(K^2) = 1
        return K

    for kind in ["full_rank", "rank_deficient", "near_singular", "high_entropy", "repeated_rows"]:
        n = 12
        K = make_kernel(kind, n)
        # Note: p(x,y) = K(x,y)^2, marginal m(x) = sum_y K(x,y)^2, w(x) = K(x,.) / sqrt(m(x))
        m = np.sum(K * K, axis=1)
        W = K / np.sqrt(m)[:, None]  # rows are w(x)
        S = float(np.trace(K))
        S2 = S * S
        evals = np.linalg.eigvalsh(K)[::-1]
        evals = np.maximum(evals, 0.0)

        # 3.1 Verify spectral tail bound e <= S^2 / (4R)
        for R in [1, 2, 4, 6]:
            e_spec = float(np.sum(evals[R:] ** 2))
            assert e_spec <= S2 / (4.0 * R) + 1e-12, f"{kind} R={R}: e_spec={e_spec} > S^2/(4R)={S2/(4*R)}"

        # 3.2 Verify exact step identity & multi-step constructive row selection E[e_R] <= S^2 / (R + S^2)
        # Run 400 independent Monte Carlo trajectories of the constructive algorithm
        R_max = 6
        e_trajs = np.zeros((400, R_max + 1))
        for trial in range(400):
            # Maintain orthonormal basis Q of selected row span
            Q_basis = np.zeros((0, n))
            e_trajs[trial, 0] = 1.0
            for step in range(1, R_max + 1):
                if Q_basis.shape[0] > 0:
                    V_rem = W - (W @ Q_basis.T) @ Q_basis
                else:
                    V_rem = W.copy()
                v_sq = np.sum(V_rem * V_rem, axis=1)
                e_curr = float(np.dot(m, v_sq))
                if e_curr <= 1e-13:
                    e_trajs[trial, step:] = 0.0
                    break
                # On first trial of each kernel, verify exact single-step expected decrease = Tr(D^2)/e >= e^2/S^2
                if trial == 0:
                    D_mat = (V_rem.T * m[None, :]) @ V_rem
                    tr_D2 = float(np.sum(D_mat * D_mat))
                    probs = (m * v_sq) / e_curr
                    exp_gain = 0.0
                    for idx in range(n):
                        if probs[idx] > 1e-15:
                            u = V_rem[idx] / math.sqrt(v_sq[idx])
                            V_next = V_rem - np.outer(V_rem @ u, u)
                            e_next = float(np.dot(m, np.sum(V_next * V_next, axis=1)))
                            exp_gain += probs[idx] * (e_curr - e_next)
                    assert abs(exp_gain - tr_D2 / e_curr) < 1e-11, f"Exact gain mismatch: {exp_gain} vs {tr_D2/e_curr}"
                    assert tr_D2 / e_curr >= (e_curr ** 2) / S2 - 1e-11, \
                        f"Holder bound failed: {tr_D2/e_curr} < {e_curr**2 / S2}"
                probs = np.maximum(0.0, m * v_sq)
                probs /= probs.sum()
                pick = int(rng.choice(n, p=probs))
                u = V_rem[pick]
                u_norm = float(np.linalg.norm(u))
                if u_norm > 1e-14:
                    u = u / u_norm
                    Q_basis = np.vstack([Q_basis, u[None, :]])
                V_after = W - (W @ Q_basis.T) @ Q_basis
                e_trajs[trial, step] = float(np.dot(m, np.sum(V_after * V_after, axis=1)))

        emp_means = e_trajs.mean(axis=0)
        for R in range(1, R_max + 1):
            bound_R = S2 / (R + S2)
            # Allow 3-sigma Monte Carlo margin (standard error ~ std/sqrt(400))
            se = float(e_trajs[:, R].std(ddof=1) / math.sqrt(400))
            assert emp_means[R] <= bound_R + 3.5 * se + 1e-9, \
                f"{kind} R={R}: emp E[e_R]={emp_means[R]:.5f} > S^2/(R+S^2)={bound_R:.5f}"
        check(True, f"Kernel '{kind}' (S^2={S2:.3f}): spectral bound, exact Tr(D^2)/e>=e^2/S^2, and E[e_R]<=S^2/(R+S^2) PASS")

        # 3.3 Moore-Penrose Gram formula with repeated / linearly dependent rows
        chosen = [0, 0, 1, 2, 1]  # deliberate repetitions!
        W_sel = W[chosen]  # (k, n)
        G_sel = W_sel @ W_sel.T
        H_mat = W @ W_sel.T  # (n, k), row x is h(x)^T
        # Note: eigenvalues of G_sel = W_sel W_sel^T are sigma_i(W_sel)^2, so rcond=1e-12 on G_sel
        # corresponds to sigma_i > sqrt(1e-12) * sigma_max on W_sel.
        rcond_G = 1e-12
        G_pinv = np.linalg.pinv(G_sel, rcond=rcond_G)
        proj_sq = np.sum((H_mat @ G_pinv) * H_mat, axis=1)
        e_gram = 1.0 - float(np.dot(m, proj_sq))
        # Compare against matched-threshold SVD orthonormal basis of W_sel
        _, svals, Vt = np.linalg.svd(W_sel, full_matrices=False)
        rk = int(np.sum(svals > math.sqrt(rcond_G) * svals[0]))
        Q_svd = Vt[:rk]
        V_orth = W - (W @ Q_svd.T) @ Q_svd
        e_svd = float(np.dot(m, np.sum(V_orth * V_orth, axis=1)))
        # Forming G = W W^T squares the condition number, so float64 error scales as O(eps_mach * (s_0/s_{rk-1})^2)
        cond_G_eff = float((svals[0] / svals[rk - 1]) ** 2) if rk > 0 else 1.0
        tol_gram = max(1e-10, 1e-13 * cond_G_eff)
        check(abs(e_gram - e_svd) < tol_gram,
              f"Kernel '{kind}': Moore-Penrose matches SVD (diff={abs(e_gram - e_svd):.2e}, cond_eff(G)={cond_G_eff:.2e}, tol={tol_gram:.2e})")
        # Also verify ridge-regularized (G + lam I)^{-1} <= G^+ gives a sound conservative upper bound on true e_R
        rk_full = int(np.sum(svals > 1e-14 * svals[0]))
        Q_full = Vt[:rk_full]
        V_full = W - (W @ Q_full.T) @ Q_full
        e_true = float(np.dot(m, np.sum(V_full * V_full, axis=1)))
        G_ridge_inv = np.linalg.inv(G_sel + 1e-8 * np.eye(len(chosen)))
        e_ridge = 1.0 - float(np.dot(m, np.sum((H_mat @ G_ridge_inv) * H_mat, axis=1)))
        check(e_ridge >= e_true - 1e-12,
              f"Kernel '{kind}': ridge upper bound e_ridge={e_ridge:.6e} >= e_true={e_true:.6e} (safe against cond(G)=cond(W)^2)")

    # 3.4 End-to-end radius-delta net compression test: 0 <= alpha(p) - alpha(p_c) <= arccos(max(0, 1-2(e+delta^2)))
    for kind in ["full_rank", "near_singular", "high_entropy"]:
        n = 16
        K = make_kernel(kind, n)
        p = K * K
        m = np.sum(p, axis=1)
        W = K / np.sqrt(m)[:, None]
        evals, evecs = np.linalg.eigh(K)
        order = np.argsort(evals)[::-1]
        R = 3
        U_R = evecs[:, order[:R]]  # (n, R)
        # Projected coordinates c(x) = U_R^T w(x) in unit ball of R^R
        coords = W @ U_R  # (n, R)
        e_proj = float(np.dot(m, np.sum((W - coords @ U_R.T) ** 2, axis=1)))

        for delta in [0.15, 0.35]:
            # Greedy delta-net on the projected points (valid subset of unit ball net)
            centers = []
            for pt in coords:
                if not centers or min(float(np.linalg.norm(pt - c)) for c in centers) > delta:
                    centers.append(pt)
            centers_arr = np.array(centers)
            # Assign each x to nearest center
            dists = np.linalg.norm(coords[:, None, :] - centers_arr[None, :, :], axis=2)
            labels = np.argmin(dists, axis=1)
            assert float(np.min(dists, axis=1).max()) <= delta + 1e-12
            # Build compressed table p_c
            num_lbl = len(centers)
            p_c = np.zeros((num_lbl, num_lbl))
            for i in range(n):
                for j in range(n):
                    p_c[labels[i], labels[j]] += p[i, j]
            _, _, alpha_p = purity_and_alpha(p)
            _, _, alpha_pc = purity_and_alpha(p_c)
            loss = alpha_p - alpha_pc
            rhs = math.acos(max(0.0, 1.0 - 2.0 * (e_proj + delta * delta)))
            check(-1e-12 <= loss <= rhs + 1e-12,
                  f"Net compression ({kind}, R={R}, delta={delta}, |net|={num_lbl}): 0 <= {loss:.5f} <= {rhs:.5f}")

    # 3.5 Adversarial floating-point stress test on near-collinear rows in G^+
    # Show that while the mathematical identity is exact, naive float64 pinv with default rcond=1e-15
    # can lose precision if rows differ by ~1e-8 (diagnostic note, not a theorem flaw).
    W_base = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
    w_near = np.array([1.0, 1e-9, 0.0])
    w_near /= np.linalg.norm(w_near)
    W_ill = np.vstack([W_base[0], w_near])
    G_ill = W_ill @ W_ill.T
    cond_G = float(np.linalg.cond(G_ill))
    check(cond_G > 1e15, f"Near-collinear diagnostic: cond(G)={cond_G:.2e} (>1e15; exact rational/SVD safe, float64 pinv needs rcond discipline)")


# =============================================================================
# VECTOR 4: CutComparison.md, ThermalChannel.md & Audit.md
# =============================================================================
def audit_vector_4(rng: np.random.Generator) -> None:
    banner("VECTOR 4: CutComparison.md, ThermalChannel.md & Audit.md")

    # 4.1 Odd-period Gaussian lift: E_g[G(x,g) G(x',g)] = exp(beta * x.x')
    # Verify exact 1D/4D Gauss-Hermite quadrature on 20 random pairs (x, x')
    gh_x, gh_w = np.polynomial.hermite.hermgauss(24)
    # Standard normal: integral f(g) (2pi)^-1/2 e^{-g^2/2} dg = sum (gh_w / sqrt(pi)) f(sqrt(2)*gh_x)
    nodes = math.sqrt(2.0) * gh_x
    weights = gh_w / math.sqrt(math.pi)
    beta_g = 1.4
    max_g_err = 0.0
    for _ in range(20):
        x, y = random_unit_quaternions(rng, 2)
        # Factorizes across the 4 coordinates!
        prod_int = 1.0
        for coord in range(4):
            val = float(np.sum(weights * np.exp(math.sqrt(beta_g) * (x[coord] + y[coord]) * nodes)))
            prod_int *= val
        lhs_g = math.exp(-beta_g) * prod_int
        rhs_g = math.exp(beta_g * float(np.dot(x, y)))
        max_g_err = max(max_g_err, abs(lhs_g - rhs_g) / rhs_g)
    check(max_g_err < 1e-13, f"Odd-period Gaussian lift integral exact (max rel err {max_g_err:.2e})")

    # Odd period purity check A(p_odd) = Z_{2n} / Z_n^2 for n=3,5,7
    F = np.abs(rng.normal(size=(6, 10))) + 0.1
    T = F @ F.T
    for n_odd in [3, 5, 7]:
        k = (n_odd - 1) // 2
        B = np.linalg.matrix_power(T, k) @ F
        p_odd = (B * B) / np.sum(B * B)
        A_odd, _, _ = purity_and_alpha(p_odd)
        Z_n = float(np.trace(np.linalg.matrix_power(T, n_odd)))
        Z_2n = float(np.trace(np.linalg.matrix_power(T, 2 * n_odd)))
        check(abs(A_odd - Z_2n / (Z_n ** 2)) < 1e-13,
              f"Odd n={n_odd}: A(B^2/Z_n) = Z_{2*n_odd}/Z_{n_odd}^2 exact")

    # 4.2 Convexity of F(w) = s * atanh(s), s = sqrt(1-w^2), and exact F''(w)
    ws = np.linspace(0.02, 0.98, 500)
    h = 1e-5
    def F_func(w: float) -> float:
        s = math.sqrt(max(0.0, 1.0 - w * w))
        return s * math.atanh(s) if s > 0 else 0.0
    max_d2_err = 0.0
    min_d2 = float("inf")
    for w in ws:
        d2_num = (F_func(w + h) - 2.0 * F_func(w) + F_func(w - h)) / (h * h)
        s = math.sqrt(1.0 - w * w)
        d2_exact = (s / (1.0 - s * s) - math.atanh(s)) / (s ** 3)
        rel_err = abs(d2_num - d2_exact) / max(1.0, abs(d2_exact))
        max_d2_err = max(max_d2_err, rel_err)
        min_d2 = min(min_d2, d2_exact)
    check(min_d2 > 0.0 and max_d2_err < 1e-4,
          f"F(w)=s*atanh(s) strictly convex (min F''={min_d2:.4f} > 0, exact formula matches FD within {max_d2_err:.2e})")

    # 4.3 Mixed log comparison bound: alpha(p) <= alpha(r) + arcsin(tanh(E/2)) and c >= sech(E/2)
    def optimal_E(P: np.ndarray, R: np.ndarray, nu: np.ndarray) -> tuple[float, float]:
        """Compute exact inf_{f,g} ||log(P/R) - f(i) - g(j)||_{L^2(m)} and affinity c."""
        m_w = 0.5 * (P + R) * nu
        c_aff = float(np.sum(np.sqrt(P * R) * nu))
        L = np.log(P / R)
        # Solve weighted least squares for f_i + g_j minimizing sum_{i,j} m_{ij} (L_{ij} - f_i - g_j)^2
        # Gauge fix g_0 = 0
        nx, ny = P.shape
        n_vars = nx + ny - 1
        A_ls = np.zeros((nx * ny, n_vars))
        b_ls = np.zeros(nx * ny)
        w_sqrt = np.sqrt(m_w.ravel())
        idx = 0
        for i in range(nx):
            for j in range(ny):
                A_ls[idx, i] = w_sqrt[idx]
                if j > 0:
                    A_ls[idx, nx + j - 1] = w_sqrt[idx]
                b_ls[idx] = w_sqrt[idx] * L[i, j]
                idx += 1
        sol, _, _, _ = np.linalg.lstsq(A_ls, b_ls, rcond=None)
        resid = b_ls - A_ls @ sol
        E_val = float(np.linalg.norm(resid))
        return E_val, c_aff

    worst_gap = float("inf")
    for trial in range(250):
        nx, ny = 4, 4
        if trial < 100:
            p = np.exp(rng.normal(scale=1.5, size=(nx, ny)))
            r = np.exp(rng.normal(scale=1.5, size=(nx, ny)))
        elif trial < 200:
            # Extreme contrast
            p = np.exp(rng.normal(scale=4.0, size=(nx, ny)))
            r = p * np.exp(rng.normal(scale=0.8, size=(nx, ny)))
        else:
            # Binary sharpness family p_{ij} = (1 + eps*i*j)/4
            eps_b = rng.uniform(1e-4, 0.95)
            p = np.array([[1 + eps_b, 1 - eps_b], [1 - eps_b, 1 + eps_b]]) / 4.0
            r = np.full((2, 2), 0.25)
        p /= p.sum()
        r /= r.sum()
        # Use independent coupling pi_X = p_X x r_U, pi_Y = p_Y x r_V
        # Wait: for identical state space we can also test diagonal coupling when marginals match,
        # and general product coupling (nx*nx, ny*ny) when marginals differ!
        pX, pY = p.sum(axis=1), p.sum(axis=0)
        rU, rV = r.sum(axis=1), r.sum(axis=0)
        P_radon = p / np.outer(pX, pY)
        R_radon = r / np.outer(rU, rV)
        if np.allclose(pX, rU) and np.allclose(pY, rV):
            # Identity coupling on marginals
            nu = np.outer(pX, pY)
            E_val, c_aff = optimal_E(P_radon, R_radon, nu)
        else:
            # Independent coupling on marginals: (x,u) x (y,v)
            pi_X = np.outer(pX, rU).ravel()
            pi_Y = np.outer(pY, rV).ravel()
            nu = np.outer(pi_X, pi_Y)
            P_lift = np.zeros((p.shape[0] * r.shape[0], p.shape[1] * r.shape[1]))
            R_lift = np.zeros_like(P_lift)
            for x in range(p.shape[0]):
                for u in range(r.shape[0]):
                    for y in range(p.shape[1]):
                        for v in range(r.shape[1]):
                            P_lift[x * r.shape[0] + u, y * r.shape[1] + v] = P_radon[x, y]
                            R_lift[x * r.shape[0] + u, y * r.shape[1] + v] = R_radon[u, v]
            E_val, c_aff = optimal_E(P_lift, R_lift, nu)
        sech_E2 = 1.0 / math.cosh(E_val / 2.0)
        assert c_aff >= sech_E2 - 1e-11, f"Affinity bound failed: c={c_aff} < sech(E/2)={sech_E2}"
        _, _, alpha_p = purity_and_alpha(p)
        _, _, alpha_r = purity_and_alpha(r)
        rhs_alpha = alpha_r + math.asin(math.tanh(E_val / 2.0))
        assert alpha_p <= rhs_alpha + 1e-11, f"Alpha bound failed: {alpha_p} > {rhs_alpha}"
        worst_gap = min(worst_gap, rhs_alpha - alpha_p)
    check(True, f"250 adversarial pairs satisfy c>=sech(E/2) and alpha(p)<=alpha(r)+arcsin(tanh(E/2)) (min slack {worst_gap:.2e})")

    # 4.4 Discarded-mode bound: A_new / A_old >= (1 - d_bar)^2
    for _ in range(100):
        nx, nX, ny = 4, 3, 5
        p_xy = np.exp(rng.normal(size=(nx, ny)))
        p_xy /= p_xy.sum()
        q = np.exp(rng.normal(size=(nx, ny, nX)))
        q /= q.sum(axis=2, keepdims=True)
        p_new = (p_xy[:, :, None] * q).transpose(0, 2, 1).reshape(nx * nX, ny)
        A_old, _, _ = purity_and_alpha(p_xy)
        A_new, _, _ = purity_and_alpha(p_new)
        M_old = np.sqrt(p_xy)
        g_old = M_old.T @ M_old
        d_mat = np.zeros((ny, ny))
        for y1 in range(ny):
            for y2 in range(ny):
                num = 0.0
                for x in range(nx):
                    aff_q = float(np.sum(np.sqrt(q[x, y1] * q[x, y2])))
                    num += math.sqrt(p_xy[x, y1] * p_xy[x, y2]) * (1.0 - aff_q)
                d_mat[y1, y2] = num / g_old[y1, y2]
        d_bar = float(np.sum((g_old * g_old / A_old) * d_mat))
        # Exact identity g_new = g_old * (1 - d)
        M_new = np.sqrt(p_new)
        g_new = M_new.T @ M_new
        assert np.allclose(g_new, g_old * (1.0 - d_mat), atol=1e-13)
        assert A_new / A_old >= (1.0 - d_bar) ** 2 - 1e-12
    check(True, "100 discarded-mode tests satisfy exact g_new=g(1-d) and A_new/A_old >= (1 - d_bar)^2")

    # 4.5 ThermalChannel.md: stochasticity, ||M||^2 = Z_{n+2k}/Z_n, truncated good-good, convexity chain
    for mode in ["even_k", "odd_k_trunc"]:
        dim = 8
        # Build symmetric entrywise positive PSD transfer matrix T = B0 @ B0^T, normalized by top eigenvalue
        B0 = np.abs(rng.normal(size=(dim, dim + 2))) + 0.2
        T_raw = B0 @ B0.T
        evals, evecs = np.linalg.eigh(T_raw)
        lam1 = float(evals[-1])
        T = T_raw / lam1
        B_feat = B0 / math.sqrt(lam1)  # so B_feat @ B_feat.T == T
        psi = np.abs(evecs[:, -1])
        psi /= np.linalg.norm(psi)
        assert np.allclose(T @ psi, psi, atol=1e-12)

        n_even = 4
        if mode == "even_k":
            k = 2
            B = np.linalg.matrix_power(T, k // 2)
        else:
            k = 3
            B = np.linalg.matrix_power(T, (k - 1) // 2) @ B_feat
        chi = B.T @ psi
        Q_chan = (B * chi[None, :]) / psi[:, None]  # Q(g | x)
        check(np.allclose(Q_chan.sum(axis=1), 1.0, atol=1e-12) and float(Q_chan.min()) >= 0.0,
              f"ThermalChannel ({mode}): Q(g|x) is strictly stochastic")
        # Output marginal under psi^2(x) Q(g|x) is chi^2(g)
        out_marg = (psi * psi) @ Q_chan
        check(np.allclose(out_marg, chi * chi, atol=1e-12),
              f"ThermalChannel ({mode}): output marginal == chi^2(g)")

        # Apply Q independently to both cuts of p(x,y) = T^{n/2}(x,y)^2 / Z_n
        T_half = np.linalg.matrix_power(T, n_even // 2)
        Z_n = float(np.trace(np.linalg.matrix_power(T, n_even)))
        Z_n2 = float(np.trace(np.linalg.matrix_power(T, n_even // 2)))
        Z_n2k = float(np.trace(np.linalg.matrix_power(T, n_even + 2 * k)))
        p = (T_half * T_half) / Z_n
        p_Q = Q_chan.T @ p @ Q_chan

        # Compute ||M||^2 explicitly from base measure
        M_mid = (B.T @ T_half @ B) / (math.sqrt(Z_n) * np.outer(chi, chi))
        M_norm_sq = float(np.sum((M_mid ** 2) * np.outer(chi * chi, chi * chi)))
        check(abs(M_norm_sq - Z_n2k / Z_n) < 1e-12,
              f"ThermalChannel ({mode}): ||M||^2 = {M_norm_sq:.8f} == Z_{{n+2k}}/Z_n = {Z_n2k/Z_n:.8f}")

        _, _, alpha_p = purity_and_alpha(p)
        _, _, alpha_pQ = purity_and_alpha(p_Q)
        check(-1e-12 <= alpha_p - alpha_pQ <= math.acos(min(1.0, Z_n2k / Z_n)) + 1e-12,
              f"ThermalChannel ({mode}): 0 <= alpha(p)-alpha(p_Q)={alpha_p-alpha_pQ:.6f} <= arccos(Z_{{n+2k}}/Z_n)={math.acos(min(1.0, Z_n2k/Z_n)):.6f}")

        # Convexity chain: 0 <= log(Z_n/Z_{n+2k}) <= (4k/n)(l_{n/2} - l_n) = (2k/n)(b - l_n) <= 2kb/n
        l_n2 = math.log(Z_n2)
        l_n = math.log(Z_n)
        l_n2k = math.log(Z_n2k)
        b_imp = 2.0 * l_n2 - l_n
        c1 = l_n - l_n2k
        c2 = (4.0 * k / n_even) * (l_n2 - l_n)
        c3 = (2.0 * k / n_even) * (b_imp - l_n)
        c4 = (2.0 * k * b_imp) / n_even
        check(-1e-12 <= c1 <= c2 + 1e-12 and abs(c2 - c3) < 1e-12 and c3 <= c4 + 1e-12,
              f"ThermalChannel ({mode}): convexity chain 0 <= {c1:.6f} <= {c2:.6f} == {c3:.6f} <= {c4:.6f}")

        if mode == "odd_k_trunc":
            # Retain only first dim columns of B_feat (good columns)
            B_D_feat = B_feat[:, :dim]
            T_D = B_D_feat @ B_D_feat.T
            gamma_val = float(np.min(T_D / T))
            B_D = np.linalg.matrix_power(T, (k - 1) // 2) @ B_D_feat
            M_good_sq = float(np.sum((B_D.T @ T_half @ B_D) ** 2)) / Z_n
            check(M_good_sq >= (gamma_val ** 2) * (Z_n2k / Z_n) - 1e-12,
                  f"ThermalChannel truncated good-good: ||M_good||^2={M_good_sq:.6f} >= gamma^2 Z_{{n+2k}}/Z_n={(gamma_val**2)*Z_n2k/Z_n:.6f}")

    # 4.6 Audit.md: 2-state spin counterexample z(n) -> 16c & M106 Step 6 literal failure
    c_spin = 0.25
    n_big = 200
    r_spin = (c_spin / (n_big ** 3)) ** (1.0 / n_big)
    z_spin = 8.0 * (n_big ** 3) * (2.0 * math.log1p(r_spin ** n_big) - math.log1p(r_spin ** (2 * n_big)))
    check(abs(z_spin - 16.0 * c_spin) < 1e-5,
          f"Audit.md spin counterexample: z(n={n_big}) = {z_spin:.8f} -> 16c = {16*c_spin:.8f}")

    # Independent high-precision check of M106 Step 6 H4(0.022)
    u, h = 0.022, 0.0
    for _ in range(4):
        y = ((math.exp(u) - 1.0) ** 2) / 2.0
        b_step = -math.log1p(-y)
        h, u = 2.0 * h + b_step, 2.0 * u + b_step
    check(0.0353399 < h < 0.0353400 < 74.0 * (0.022 ** 2),
          f"Audit.md M106 Step 6: H4(0.022)={h:.12f} > 0.0353399 (confirms literal bound fails, 74*e^2 survives)")


def main() -> int:
    rng = np.random.default_rng(20261226)
    audit_vector_1(rng)
    audit_vector_2(rng)
    audit_vector_3(rng)
    audit_vector_4(rng)
    banner("BATCH 48 ADVERSARIAL RED TEAM AUDIT: ALL INDEPENDENT CHECKS PASSED (0 THEOREM BUGS FOUND)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
