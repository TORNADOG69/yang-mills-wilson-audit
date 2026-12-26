#!/usr/bin/env python3
"""
Batch 28 — 4D SU(2) 1-Step Gauge-Invariant 2^4 Block-Spin RG Contraction Test (Route 2A).

Simulates 4D SU(2) Wilson lattice gauge theory on a periodic 8^4 lattice across
beta in {1.0, 1.4, 1.8, 2.0, 2.2} (spanning strong coupling through the crossover
beta ~ 2.2), using exact vectorized Kennedy-Pendleton heat-bath in quaternion SU(2).

For each thermalized 8^4 configuration (40 therm sweeps, 200 measurements separated
by 2 sweeps), constructs gauge-invariant Swendsen / APE-type 2^4 block-spin links
V_mu(X) in SU(2) on the coarse 4^4 lattice for smearing weights:
  - alpha_smear = 0.0  (pure decimation: straight 2-link path)
  - alpha_smear = 0.25 (moderate 2-step staple smearing)
  - alpha_smear = 0.5  (standard Swendsen 2-step staple smearing)

Measures on BOTH the fine 8^4 lattice and the blocked 4^4 lattice:
  - Mean fundamental plaquette <P_fund> = <(1/2) Tr(U_p)>
  - Mean adjoint plaquette     <P_adj>  = <(1/3) (Tr(U_p)^2 - 1)>
  - Mean 2x1 rectangle         <R_2x1>  = <(1/2) Tr(W_{2x1})>
  - Mean 2x2 Wilson loop       <W_2x2>  = <(1/2) Tr(W_{2x2})>
  - Effective single-plaquette coupling beta_eff (inverting <P_fund(beta_eff)> on 4^4)
  - RG flow shift Delta_beta = beta_eff - beta
  - Non-plaquette residuals delta_P_adj, delta_R_2x1 relative to pure-Wilson 4^4 at beta_eff
  - Creutz ratios chi(1,1) = -ln <P_fund> and chi(2,2) = -ln(<W_2x2><P_fund>/<R_2x1>^2)
  - Estimated number of 2^4 RG steps from beta = 2.2 to beta_eff <= 1.0 and <= 0.73.

NOTE: Numerical Monte Carlo evidence only (label N); NOT a continuum proof.
"""

import math
import time
import numpy as np


# ==================== VECTORIZED QUATERNION SU(2) ====================
# q = (a0, a1, a2, a3) represents a0*I + i*(a1*s1 + a2*s2 + a3*s3), ||q|| = 1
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
    """Exact sampler for a0 in [-1, 1] with density ~ sqrt(1-a0^2) exp(alpha * a0).
    Uses Haar-proposal accept-reject for alpha <= 1.0 (acc > 41%, -> 100% as alpha->0)
    and Kennedy-Pendleton for alpha > 1.0 (acc > 50%, -> 100% as alpha->inf).
    """
    n = alpha.shape[0]
    a0 = np.empty(n, dtype=np.float64)

    # Branch 1: small/moderate alpha <= 1.0 (exact Haar proposal + exp(alpha*(a0-1)) accept)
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

    # Branch 2: large alpha > 1.0 (exact Kennedy-Pendleton)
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


def heatbath_from_staples(S, beta, rng):
    """Given staple sums S (shape (..., 4)), sample U ~ exp(beta * <U, S>)."""
    orig_shape = S.shape[:-1]
    Sf = S.reshape(-1, 4)
    norm = np.linalg.norm(Sf, axis=-1)
    alpha = beta * norm
    a0 = kp_sample_a0(alpha, rng)
    r_sin = np.sqrt(np.maximum(0.0, 1.0 - a0 * a0))
    v = rng.normal(size=(Sf.shape[0], 3))
    v /= np.linalg.norm(v, axis=-1, keepdims=True)
    W = np.concatenate([a0[:, None], r_sin[:, None] * v], axis=-1)
    V = np.zeros_like(Sf)
    V[:, 0] = 1.0
    nz = norm > 1e-12
    V[nz] = Sf[nz] / norm[nz, None]
    U = qmul(W, V)
    return U.reshape(orig_shape + (4,))


# ==================== PERIODIC 4D LATTICE HEAT-BATH ====================
def build_periodic_plan(L):
    """Precompute checkerboard (mu, parity) and all shifted neighbor indices for periodic L^4."""
    c = np.indices((L, L, L, L))
    par = (c[0] + c[1] + c[2] + c[3]) % 2
    plan = []
    for mu in range(4):
        for p in (0, 1):
            pts = np.argwhere(par == p)
            base = tuple(pts[:, d] for d in range(4))
            p_mu = list(base)
            p_mu[mu] = (p_mu[mu] + 1) % L
            p_mu = tuple(p_mu)
            staples = []
            for nu in range(4):
                if nu == mu:
                    continue
                p_nu = list(base); p_nu[nu] = (p_nu[nu] + 1) % L
                p_mnu = list(base); p_mnu[nu] = (p_mnu[nu] - 1) % L
                p_mnu_mu = list(p_mnu); p_mnu_mu[mu] = (p_mnu_mu[mu] + 1) % L
                staples.append((nu, tuple(p_nu), tuple(p_mnu), tuple(p_mnu_mu)))
            plan.append((mu, base, p_mu, staples))
    return plan


def sweep_periodic_heatbath(U, L, plan, beta, rng):
    """One full vectorized Kennedy-Pendleton heat-bath sweep on a periodic L^4 lattice."""
    for mu, base, p_mu, staples in plan:
        S = np.zeros((len(base[0]), 4), dtype=np.float64)
        for nu, p_nu, p_mnu, p_mnu_mu in staples:
            # Forward staple: U(x, nu) U(x+nu, mu) U(x+mu, nu)^dag
            u1 = U[base[0], base[1], base[2], base[3], nu]
            u2 = U[p_nu[0], p_nu[1], p_nu[2], p_nu[3], mu]
            u3 = qconj(U[p_mu[0], p_mu[1], p_mu[2], p_mu[3], nu])
            S += qmul(qmul(u1, u2), u3)

            # Backward staple: U(x-nu, nu)^dag U(x-nu, mu) U(x-nu+mu, nu)
            v1 = qconj(U[p_mnu[0], p_mnu[1], p_mnu[2], p_mnu[3], nu])
            v2 = U[p_mnu[0], p_mnu[1], p_mnu[2], p_mnu[3], mu]
            v3 = U[p_mnu_mu[0], p_mnu_mu[1], p_mnu_mu[2], p_mnu_mu[3], nu]
            S += qmul(qmul(v1, v2), v3)

        U[base[0], base[1], base[2], base[3], mu] = heatbath_from_staples(S, beta, rng)


# ==================== GAUGE-INVARIANT 2^4 BLOCK-SPIN LINK ====================
def block_spin_2to1(U, alpha_smear):
    """
    Construct gauge-invariant Swendsen / APE-type 2^4 block-spin links V_mu(X) in SU(2)
    on the coarse (L/2)^4 lattice from periodic fine L^4 links U.

    For coarse site X (fine site x = 2X):
      P0_mu(X)      = U_mu(2X) U_mu(2X + mu)
      S^+_{mu,nu}(X)= U_nu(2X) U_mu(2X + nu) U_mu(2X + nu + mu) U_nu(2X + 2mu)^dag
      S^-_{mu,nu}(X)= U_nu(2X - nu)^dag U_mu(2X - nu) U_mu(2X - nu + mu) U_nu(2X - nu + 2mu)
      W_mu(X)       = P0_mu(X) + alpha_smear * sum_{nu != mu} (S^+_{mu,nu}(X) + S^-_{mu,nu}(X))
      V_mu(X)       = W_mu(X) / ||W_mu(X)||   (exact SU(2) quaternion projection)
    """
    L = U.shape[0]
    assert L % 2 == 0
    Lc = L // 2
    V = np.empty((Lc, Lc, Lc, Lc, 4, 4), dtype=np.float64)

    # Even-site slice tuple
    ev = (slice(0, L, 2), slice(0, L, 2), slice(0, L, 2), slice(0, L, 2))

    for mu in range(4):
        U_mu = U[..., mu, :]  # (L, L, L, L, 4)
        U_mu_p1 = np.roll(U_mu, -1, axis=mu)  # U_mu(x + mu)
        P2_all = qmul(U_mu, U_mu_p1)          # 2-link straight path starting at every x
        P0 = P2_all[ev]

        if alpha_smear == 0.0:
            V[..., mu, :] = P0
            continue

        W = P0.copy()
        for nu in range(4):
            if nu == mu:
                continue
            U_nu = U[..., nu, :]
            # Forward staple: U_nu(x) * P2(x + nu) * U_nu(x + 2mu)^dag
            p2_pnu = np.roll(P2_all, -1, axis=nu)[ev]
            u_nu_x = U_nu[ev]
            u_nu_2mu = np.roll(U_nu, -2, axis=mu)[ev]
            S_plus = qmul(qmul(u_nu_x, p2_pnu), qconj(u_nu_2mu))

            # Backward staple: U_nu(x - nu)^dag * P2(x - nu) * U_nu(x - nu + 2mu)
            u_nu_mnu = np.roll(U_nu, 1, axis=nu)
            p2_mnu = np.roll(P2_all, 1, axis=nu)[ev]
            u_nu_mnu_2mu = np.roll(u_nu_mnu, -2, axis=mu)[ev]
            S_minus = qmul(qmul(qconj(u_nu_mnu[ev]), p2_mnu), u_nu_mnu_2mu)

            W += alpha_smear * (S_plus + S_minus)

        norm = np.linalg.norm(W, axis=-1, keepdims=True)
        # Fallback to P0 if exact cancellation ever occurs (measure zero)
        safe = norm > 1e-12
        V[..., mu, :] = np.where(safe, W / np.where(safe, norm, 1.0), P0)

    return V


# ==================== GAUGE-INVARIANT OBSERVABLES ====================
def measure_observables(U):
    """
    Measure spatial/Euclidean-averaged gauge-invariant observables on periodic L^4 lattice U:
      - P_fund: <(1/2) Tr(U_p)>          (6 planes per site)
      - P_adj:  <(1/3) (Tr(U_p)^2 - 1)>  (6 planes per site)
      - R_2x1:  <(1/2) Tr(W_{2x1})>      (12 oriented rectangles per site)
      - W_2x2:  <(1/2) Tr(W_{2x2})>      (6 planes per site)
    """
    p_fund_acc = 0.0
    p_adj_acc = 0.0
    w22_acc = 0.0
    r21_acc = 0.0

    # Precompute 2-link straight segments in each direction
    P2 = [qmul(U[..., d, :], np.roll(U[..., d, :], -1, axis=d)) for d in range(4)]

    for mu in range(4):
        U_mu = U[..., mu, :]
        P2_mu = P2[mu]
        for nu in range(mu + 1, 4):
            U_nu = U[..., nu, :]
            P2_nu = P2[nu]

            # 1x1 Plaquette: U_mu(x) U_nu(x+mu) U_mu(x+nu)^dag U_nu(x)^dag
            plaq = qmul(
                qmul(U_mu, np.roll(U_nu, -1, axis=mu)),
                qmul(qconj(np.roll(U_mu, -1, axis=nu)), qconj(U_nu)),
            )
            a0 = plaq[..., 0]
            p_fund_acc += float(np.mean(a0))
            p_adj_acc += float(np.mean((4.0 * a0 * a0 - 1.0) / 3.0))

            # 2x1 Rectangle (long along mu, short along nu):
            # P2_mu(x) U_nu(x+2mu) P2_mu(x+nu)^dag U_nu(x)^dag
            rect_mn = qmul(
                qmul(P2_mu, np.roll(U_nu, -2, axis=mu)),
                qmul(qconj(np.roll(P2_mu, -1, axis=nu)), qconj(U_nu)),
            )
            r21_acc += float(np.mean(rect_mn[..., 0]))

            # 1x2 Rectangle (short along mu, long along nu):
            # U_mu(x) P2_nu(x+mu) U_mu(x+2nu)^dag P2_nu(x)^dag
            rect_nm = qmul(
                qmul(U_mu, np.roll(P2_nu, -1, axis=mu)),
                qmul(qconj(np.roll(U_mu, -2, axis=nu)), qconj(P2_nu)),
            )
            r21_acc += float(np.mean(rect_nm[..., 0]))

            # 2x2 Wilson loop: P2_mu(x) P2_nu(x+2mu) P2_mu(x+2nu)^dag P2_nu(x)^dag
            w22 = qmul(
                qmul(P2_mu, np.roll(P2_nu, -2, axis=mu)),
                qmul(qconj(np.roll(P2_mu, -2, axis=nu)), qconj(P2_nu)),
            )
            w22_acc += float(np.mean(w22[..., 0]))

    return p_fund_acc / 6.0, p_adj_acc / 6.0, r21_acc / 12.0, w22_acc / 6.0


def verify_gauge_invariance(rng):
    """Exact unit test: verify block_spin_2to1 and all observables are strictly gauge-invariant."""
    L = 4
    U = rand_haar_q((L, L, L, L, 4), rng)
    g = rand_haar_q((L, L, L, L), rng)
    Ug = np.empty_like(U)
    for mu in range(4):
        Ug[..., mu, :] = qmul(qmul(g, U[..., mu, :]), qconj(np.roll(g, -1, axis=mu)))

    for alpha in (0.0, 0.25, 0.5):
        V1 = block_spin_2to1(U, alpha)
        V2 = block_spin_2to1(Ug, alpha)
        obs1 = np.array(measure_observables(V1))
        obs2 = np.array(measure_observables(V2))
        err = float(np.max(np.abs(obs1 - obs2)))
        assert err < 1e-13, f"Gauge invariance failed for alpha={alpha}: max_err={err}"
    return True


# ==================== JACKKNIFE & INTERPOLATION HELPERS ====================
def mean_se(arr):
    arr = np.asarray(arr, dtype=np.float64)
    return float(np.mean(arr)), float(np.std(arr, ddof=1) / np.sqrt(len(arr)))


def jackknife_func(arrays, fn):
    """Leave-one-out jackknife estimate and SE for fn(mean(a0), mean(a1), ...)."""
    n = len(arrays[0])
    sums = [float(np.sum(a)) for a in arrays]
    full = fn(*[s / n for s in sums])
    vals = []
    for i in range(n):
        v = fn(*[(s - arrays[k][i]) / (n - 1) for k, s in enumerate(sums)])
        if math.isnan(v) or math.isinf(v):
            return float("nan"), float("nan")
        vals.append(v)
    vals = np.array(vals, dtype=np.float64)
    mean_j = float(np.mean(vals))
    se = float(np.sqrt((n - 1) / n * np.sum((vals - mean_j) ** 2)))
    return full, se


def invert_monotone_curve(x_grid, y_grid, y_val):
    """Linearly invert monotone increasing calibration curve (x_grid, y_grid) at y_val."""
    if y_val <= y_grid[0]:
        return x_grid[0]
    if y_val >= y_grid[-1]:
        return x_grid[-1]
    idx = int(np.searchsorted(y_grid, y_val)) - 1
    idx = max(0, min(idx, len(x_grid) - 2))
    y0, y1 = y_grid[idx], y_grid[idx + 1]
    t = (y_val - y0) / (y1 - y0) if y1 > y0 else 0.0
    return float(x_grid[idx] + t * (x_grid[idx + 1] - x_grid[idx]))


def eval_curve(x_grid, y_grid, x_val):
    return float(np.interp(x_val, x_grid, y_grid))


def safe_chi11(pf):
    return -math.log(pf) if pf > 1e-12 else float("nan")


def safe_chi22(pf, r21, w22):
    if pf > 1e-12 and r21 > 1e-12 and w22 > 1e-12:
        return -math.log((w22 * pf) / (r21 * r21))
    return float("nan")


# ==================== MAIN SIMULATION ====================
def main():
    t0 = time.time()
    rng = np.random.default_rng(20261228)

    # 0. Verify exact gauge invariance of the 2^4 block-spin transformation
    assert verify_gauge_invariance(rng)
    print("[PASS] Exact gauge invariance of 2^4 block-spin link V_mu(X) verified (< 1e-13).\n")

    # 1. Build 4^4 pure-Wilson calibration table for beta_eff inversion and non-plaquette residuals
    cal_betas = np.array([
        0.00, 0.05, 0.10, 0.20, 0.35, 0.50, 0.62, 0.73, 0.85,
        1.00, 1.20, 1.40, 1.60, 1.80, 2.00, 2.20, 2.40
    ], dtype=np.float64)
    plan4 = build_periodic_plan(4)
    cal_pf = np.zeros_like(cal_betas)
    cal_pa = np.zeros_like(cal_betas)
    cal_r21 = np.zeros_like(cal_betas)
    cal_pf_se = np.zeros_like(cal_betas)

    print("=== STEP 1: 4^4 PURE-WILSON CALIBRATION CURVE (30 therm, 200 meas, skip=2) ===")
    for ib, b in enumerate(cal_betas):
        if b == 0.0:
            cal_pf[ib], cal_pa[ib], cal_r21[ib], cal_pf_se[ib] = 0.0, 0.0, 0.0, 0.0
            continue
        U4 = np.zeros((4, 4, 4, 4, 4, 4), dtype=np.float64)
        U4[..., 0] = 1.0
        for _ in range(30):
            sweep_periodic_heatbath(U4, 4, plan4, float(b), rng)
        pfs, pas, r21s = [], [], []
        for _ in range(200):
            for _ in range(2):
                sweep_periodic_heatbath(U4, 4, plan4, float(b), rng)
            pf, pa, r21, _ = measure_observables(U4)
            pfs.append(pf); pas.append(pa); r21s.append(r21)
        cal_pf[ib], cal_pf_se[ib] = mean_se(pfs)
        cal_pa[ib], _ = mean_se(pas)
        cal_r21[ib], _ = mean_se(r21s)
        print(f"  4^4 beta={b:4.2f} | <P_fund>={cal_pf[ib]:.5f} +/- {cal_pf_se[ib]:.5f} | "
              f"<P_adj>={cal_pa[ib]:.5f} | <R_2x1>={cal_r21[ib]:.5f}")

    # Enforce strict monotonicity of calibration curve (already monotone, guard against tiny noise)
    assert np.all(np.diff(cal_pf) > 0), "Calibration <P_fund>(beta) must be strictly increasing!"
    t_cal = time.time() - t0
    print(f"Calibration completed in {t_cal:.1f}s.\n")

    # 2. Main 8^4 -> 4^4 RG Blocking Simulation
    betas = [1.0, 1.4, 1.8, 2.0, 2.2]
    alphas = [0.0, 0.25, 0.5]
    n_therm = 40
    n_meas = 200
    n_skip = 2
    plan8 = build_periodic_plan(8)

    results = {}
    print(f"=== STEP 2: 8^4 -> 4^4 BLOCK-SPIN RG ({n_therm} therm, {n_meas} meas, skip={n_skip}) ===")

    for beta in betas:
        tb = time.time()
        U8 = np.zeros((8, 8, 8, 8, 4, 4), dtype=np.float64)
        U8[..., 0] = 1.0
        for _ in range(n_therm):
            sweep_periodic_heatbath(U8, 8, plan8, beta, rng)

        fine_pf = np.empty(n_meas)
        fine_pa = np.empty(n_meas)
        fine_r21 = np.empty(n_meas)
        fine_w22 = np.empty(n_meas)

        blk = {
            a: {
                "pf": np.empty(n_meas),
                "pa": np.empty(n_meas),
                "r21": np.empty(n_meas),
                "w22": np.empty(n_meas),
            }
            for a in alphas
        }

        for i in range(n_meas):
            for _ in range(n_skip):
                sweep_periodic_heatbath(U8, 8, plan8, beta, rng)
            fine_pf[i], fine_pa[i], fine_r21[i], fine_w22[i] = measure_observables(U8)
            for a in alphas:
                V4 = block_spin_2to1(U8, a)
                pf, pa, r21, w22 = measure_observables(V4)
                blk[a]["pf"][i] = pf
                blk[a]["pa"][i] = pa
                blk[a]["r21"][i] = r21
                blk[a]["w22"][i] = w22

        # Fine summary
        f_pf, f_pf_se = mean_se(fine_pf)
        f_pa, f_pa_se = mean_se(fine_pa)
        f_r21, f_r21_se = mean_se(fine_r21)
        f_w22, f_w22_se = mean_se(fine_w22)
        f_chi11, f_chi11_se = jackknife_func([fine_pf], safe_chi11)
        f_chi22, f_chi22_se = jackknife_func([fine_pf, fine_r21, fine_w22], safe_chi22)

        print(f"\n--- beta = {beta:.1f} (elapsed {time.time() - tb:.1f}s) ---")
        print(f"  FINE 8^4       | P_fund={f_pf:.5f}+/-{f_pf_se:.5f} | P_adj={f_pa:.5f}+/-{f_pa_se:.5f} | "
              f"R_2x1={f_r21:.5f}+/-{f_r21_se:.5f} | W_2x2={f_w22:.5f}+/-{f_w22_se:.5f} | "
              f"chi(1,1)={f_chi11:.4f}+/-{f_chi11_se:.4f} | chi(2,2)={f_chi22:.4f}+/-{f_chi22_se:.4f}")

        beta_res = {
            "fine": {
                "pf": (f_pf, f_pf_se),
                "pa": (f_pa, f_pa_se),
                "r21": (f_r21, f_r21_se),
                "w22": (f_w22, f_w22_se),
                "chi11": (f_chi11, f_chi11_se),
                "chi22": (f_chi22, f_chi22_se),
            },
            "blk": {},
        }

        for a in alphas:
            d = blk[a]
            b_pf, b_pf_se = mean_se(d["pf"])
            b_pa, b_pa_se = mean_se(d["pa"])
            b_r21, b_r21_se = mean_se(d["r21"])
            b_w22, b_w22_se = mean_se(d["w22"])

            beff, beff_se = jackknife_func(
                [d["pf"]], lambda x: invert_monotone_curve(cal_betas, cal_pf, x)
            )
            dbeta = beff - beta

            # Expected pure-Wilson 4^4 values at beta_eff
            pa_wil = eval_curve(cal_betas, cal_pa, beff)
            r21_wil = eval_curve(cal_betas, cal_r21, beff)
            d_pa = b_pa - pa_wil
            d_r21 = b_r21 - r21_wil

            b_chi11, b_chi11_se = jackknife_func([d["pf"]], safe_chi11)
            chi_ratio = b_chi11 / f_chi11 if (not math.isnan(b_chi11) and f_chi11 > 0) else float("nan")

            beta_res["blk"][a] = {
                "pf": (b_pf, b_pf_se),
                "pa": (b_pa, b_pa_se),
                "r21": (b_r21, b_r21_se),
                "w22": (b_w22, b_w22_se),
                "beff": (beff, beff_se),
                "dbeta": dbeta,
                "pa_wil": pa_wil,
                "r21_wil": r21_wil,
                "d_pa": d_pa,
                "d_r21": d_r21,
                "chi11": (b_chi11, b_chi11_se),
                "chi_ratio": chi_ratio,
            }

            print(f"  BLK a={a:4.2f}     | P_fund={b_pf:.5f}+/-{b_pf_se:.5f} | P_adj={b_pa:.5f}+/-{b_pa_se:.5f} "
                  f"(dW={d_pa:+.5f}) | R_2x1={b_r21:.5f}+/-{b_r21_se:.5f} (dW={d_r21:+.5f})")
            print(f"                 | beta_eff={beff:.4f}+/-{beff_se:.4f} | Delta_beta={dbeta:+.4f} "
                  f"(ratio={beff/beta:.3f}) | chi_blk(1,1)={b_chi11:.4f}+/-{b_chi11_se:.4f} "
                  f"(chi_blk/chi_fine={chi_ratio:.2f}x)")

        results[beta] = beta_res

    # 3. Multi-step RG flow trajectory from beta = 2.2 via iterated 1-step map beta -> beta_eff(beta)
    print("\n=== STEP 3: ITERATED 2^4 RG FLOW FROM CROSSOVER beta = 2.2 ===")
    beta_arr = np.array([0.0] + betas, dtype=np.float64)
    for a in alphas:
        beff_arr = np.array([0.0] + [results[b]["blk"][a]["beff"][0] for b in betas], dtype=np.float64)
        traj = [2.2]
        cur = 2.2
        for step in range(1, 6):
            cur = eval_curve(beta_arr, beff_arr, cur)
            traj.append(cur)
        n_to_10 = next((k for k, v in enumerate(traj) if v <= 1.0), None)
        n_to_073 = next((k for k, v in enumerate(traj) if v <= 0.73), None)
        traj_str = " -> ".join(f"{v:.4f}" for v in traj)
        print(f"  alpha={a:4.2f}: {traj_str}")
        print(f"             Steps to beta_eff <= 1.00: {n_to_10} | Steps to beta_eff <= 0.73: {n_to_073}")

    print(f"\nTOTAL RUNTIME: {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
