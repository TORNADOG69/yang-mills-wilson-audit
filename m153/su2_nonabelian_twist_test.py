"""
Batch 9B: Non-Abelian SU(2) Electric-Flux Twist Mechanism beyond X68
-------------------------------------------------------------------
Tests on 4D lattices (3^3 x 2 and 4^4) at beta in {1.0, 1.5, 2.0, 2.5}:

1. 4D SU(2) vectorized checkerboard heat-bath MC:
   (a) Idealized (t,x)-only abelian spreading bound (X68 formula):
       F_ab = beta * V * <P> * (1 - cos(delta)),  delta = pi / (L_t * L_x).
   (b) Idealized (t,x)-only S^2-averaged non-abelian bound:
       F_S2 = F_ab - E_0[log(sinh(B ||W||) / (B ||W||))],  B = beta * sin(delta),
       W = sum_{p in (t,x)} vec(u_p), plus exact check E_0[||W||^2] = V (1 - <P^2>).
   (c) Idealized (t,x)-only 1D cosh bound (for +/- delta along e_3):
       F_cosh = F_ab - E_0[log(cosh(B W_3))].
   (d) EXACT (un-idealized) 4D SU(2) full action shift Delta S_full = S_m(Phi(U)) - S_0(U)
       under the Landau-gauge link shift:
         U_x(t,x,y,z) -> exp(i * pi * t / (L_t * L_x) * sigma_3) * U_x(t,x,y,z)
         U_t(L_t-1,x,y,z) -> exp(-i * pi * x / L_x * sigma_3) * U_t(L_t-1,x,y,z)
       decomposed into (t,x), (x,y)+(x,z), and (t,y)+(t,z) plaquettes,
       verifying the exact non-abelian obstruction formulas:
         E_0[Delta S_{(x,y)+(x,z)}] = 2 * beta * L_x * L_y * L_z * <P> * sum_t sin^2(pi t / (L_t L_x))
         E_0[Delta S_{(t,y)+(t,z)}] = beta * L_x * L_y * L_z * <P>.

2. 4D U(1) vectorized checkerboard Metropolis MC on the exact same lattices and betas:
   - Verifies Delta S_{(x,y)+(x,z)} = Delta S_{(t,y)+(t,z)} = 0 identically (exact in U(1)).
   - Measures exact abelian spreading bound and exact 1D cosh-improved bound:
       F_cosh^{U(1)} = F_ab^{U(1)} - E_0[log(cosh(B * sum_{p in (t,x)} sin(theta_p)))].
   - Demonstrates Stokes' theorem cancellation of W_3 = sum_{p in (t,x)} sin(theta_p) in U(1)
     at large beta, contrasted with SU(2)'s uncorrelated site-local vec(u_p).
"""

import time
import numpy as np


# =============================================================================
# Quaternion / SU(2) utilities (vectorized on last axis of size 4)
# =============================================================================

def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ], axis=-1)


def qc(a):
    r = a.copy()
    r[..., 1:] = -r[..., 1:]
    return r


def log_sinh_over_x(x):
    """Numerically stable log(sinh(x)/x) for x >= 0."""
    x = np.asarray(x, dtype=np.float64)
    out = np.empty_like(x)
    small = x < 1e-4
    xs = x[small]
    out[small] = (xs**2) / 6.0 - (xs**4) / 180.0
    xl = x[~small]
    # log(sinh(x)/x) = x + log((1 - exp(-2x)) / (2x))
    out[~small] = xl + np.log((1.0 - np.exp(-2.0 * xl)) / (2.0 * xl))
    return out


def log_cosh(x):
    """Numerically stable log(cosh(x))."""
    ax = np.abs(np.asarray(x, dtype=np.float64))
    return ax + np.log(0.5 * (1.0 + np.exp(-2.0 * ax)))


def sample_su2_batch(V, beta, rng):
    """Kennedy-Pendleton heat-bath for SU(2) with weight exp(beta * Re tr(U V^dag)/2) = exp(beta * u.v)."""
    orig_shape = V.shape[:-1]
    Vf = V.reshape(-1, 4)
    M = Vf.shape[0]
    vnorm = np.linalg.norm(Vf, axis=-1)
    k = beta * vnorm
    Vh = np.where(
        vnorm[:, None] > 1e-12,
        Vf / np.maximum(vnorm[:, None], 1e-12),
        np.array([1.0, 0.0, 0.0, 0.0]),
    )
    t = np.zeros(M)
    done = k < 1e-12
    n0 = None
    if np.any(done):
        n0 = rng.normal(size=(np.sum(done), 4))
        n0 /= np.linalg.norm(n0, axis=-1, keepdims=True)
    todo = np.where(~done)[0]
    while len(todo) > 0:
        r1 = np.maximum(rng.random(len(todo)), 1e-15)
        r2 = np.maximum(rng.random(len(todo)), 1e-15)
        r3 = rng.random(len(todo))
        lam2 = -(np.log(r1) + np.log(r2) * np.cos(2.0 * np.pi * r3)**2) / (2.0 * k[todo])
        ok = (lam2 <= 1.0) & (rng.random(len(todo))**2 <= np.maximum(0.0, 1.0 - lam2))
        acc = todo[ok]
        t[acc] = 1.0 - 2.0 * lam2[ok]
        todo = todo[~ok]
    n = rng.normal(size=(M, 3))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    s = np.sqrt(np.maximum(0.0, 1.0 - t * t))
    w = np.concatenate([t[:, None], s[:, None] * n], axis=-1)
    out = qmul(Vh, w)
    if np.any(done):
        out[done] = n0
    return out.reshape(orig_shape + (4,))


# =============================================================================
# 4D SU(2) Lattice Heat-Bath & Observables
# Axes: (M, Lt, Lx, Ly, Lz, 4_mu, 4_quat), with mu = 0(t), 1(x), 2(y), 3(z)
# =============================================================================

def su2_staple(U, mu):
    """
    Compute staple sum V such that S_link = -beta * (U_mu . V).
    Plaquette in (mu, nu) starting at x:
      U_mu(x) U_nu(x+mu) U_mu(x+nu)^dag U_nu(x)^dag
    So forward staple is U_nu(x) U_mu(x+nu) U_nu(x+mu)^dag.
    Backward staple is U_nu(x-nu)^dag U_mu(x-nu) U_nu(x+mu-nu).
    """
    # spatial axes in U are (1, 2, 3, 4) corresponding to mu = 0, 1, 2, 3
    ax_mu = mu + 1
    V = np.zeros_like(U[..., 0, :])
    for nu in range(4):
        if nu == mu:
            continue
        ax_nu = nu + 1
        U_mu = U[..., mu, :]
        U_nu = U[..., nu, :]
        # Forward staple: U_nu(x) * U_mu(x+nu) * U_nu(x+mu)^dag
        fwd = qmul(qmul(U_nu, np.roll(U_mu, -1, axis=ax_nu)), qc(np.roll(U_nu, -1, axis=ax_mu)))
        # Backward staple: U_nu(x-nu)^dag * U_mu(x-nu) * U_nu(x+mu-nu)
        U_nu_mnu = np.roll(U_nu, 1, axis=ax_nu)
        U_mu_mnu = np.roll(U_mu, 1, axis=ax_nu)
        U_nu_pmu_mnu = np.roll(U_nu_mnu, -1, axis=ax_mu)
        bwd = qmul(qmul(qc(U_nu_mnu), U_mu_mnu), U_nu_pmu_mnu)
        V += fwd + bwd
    return V


def su2_plaquette(U, mu, nu):
    """Plaquette U_{mu,nu}(x) = U_mu(x) U_nu(x+mu) U_mu(x+nu)^dag U_nu(x)^dag."""
    ax_mu = mu + 1
    ax_nu = nu + 1
    U_mu = U[..., mu, :]
    U_nu = U[..., nu, :]
    return qmul(
        qmul(U_mu, np.roll(U_nu, -1, axis=ax_mu)),
        qmul(qc(np.roll(U_mu, -1, axis=ax_nu)), qc(U_nu)),
    )


def su2_sweep(U, beta, rng, mask_even, mask_odd):
    """One checkerboard heat-bath sweep over all 4 directions."""
    for mu in range(4):
        for mask in (mask_even, mask_odd):
            V = su2_staple(U, mu)
            # Update only masked sites across all M chains
            Vm = V[:, mask, :]
            U[:, mask, mu, :] = sample_su2_batch(Vm, beta, rng)


def apply_landau_twist_su2(U, n_hat=(0.0, 0.0, 1.0)):
    """
    Apply the Landau-gauge continuous twist shift in SU(2):
      U_x(t,x,y,z) -> exp(i * pi * t / (Lt * Lx) * n_hat.sigma) * U_x(t,x,y,z)
      U_t(Lt-1,x,y,z) -> exp(-i * pi * x / Lx * n_hat.sigma) * U_t(Lt-1,x,y,z)
    Returns U_new (copy).
    """
    _, Lt, Lx, Ly, Lz, _, _ = U.shape
    nh = np.asarray(n_hat, dtype=np.float64)
    nh = nh / np.linalg.norm(nh)
    U_new = U.copy()

    # Shift x-links (mu=1)
    t_idx = np.arange(Lt, dtype=np.float64)
    ang_x = np.pi * t_idx / (Lt * Lx)  # shape (Lt,)
    gx = np.zeros((Lt, 4))
    gx[:, 0] = np.cos(ang_x)
    gx[:, 1:] = np.sin(ang_x)[:, None] * nh[None, :]
    U_new[..., 1, :] = qmul(gx[None, :, None, None, None, :], U_new[..., 1, :])

    # Shift t-links (mu=0) at t = Lt - 1
    x_idx = np.arange(Lx, dtype=np.float64)
    ang_t = -np.pi * x_idx / Lx  # shape (Lx,)
    gt = np.zeros((Lx, 4))
    gt[:, 0] = np.cos(ang_t)
    gt[:, 1:] = np.sin(ang_t)[:, None] * nh[None, :]
    U_new[:, Lt - 1, :, :, :, 0, :] = qmul(
        gt[None, :, None, None, :], U_new[:, Lt - 1, :, :, :, 0, :]
    )
    return U_new


def run_su2_point(dims, beta, M=120, n_therm=40, n_meas=20, sep=2, seed=42):
    """Run vectorized 4D SU(2) MC and measure all twist observables."""
    Lt, Lx, Ly, Lz = dims
    V = Lt * Lx * Ly * Lz
    delta = np.pi / (Lt * Lx)
    B = beta * np.sin(delta)

    rng = np.random.default_rng(seed)
    # Cold start + heat-bath thermalization
    U = np.zeros((M, Lt, Lx, Ly, Lz, 4, 4), dtype=np.float64)
    U[..., 0] = 1.0

    # Checkerboard parity masks on (Lt, Lx, Ly, Lz)
    t, x, y, z = np.meshgrid(
        np.arange(Lt), np.arange(Lx), np.arange(Ly), np.arange(Lz), indexing="ij"
    )
    parity = (t + x + y + z) % 2
    mask_even = parity == 0
    mask_odd = parity == 1

    for _ in range(n_therm):
        su2_sweep(U, beta, rng, mask_even, mask_odd)

    # Accumulate per-chain means over n_meas measurements for rigorous 1-sigma SE across M chains
    P_chain = np.zeros(M)
    P2_chain = np.zeros(M)
    W2_chain = np.zeros(M)
    bonus_S2_chain = np.zeros(M)
    bonus_cosh_chain = np.zeros(M)
    dS_tx_chain = np.zeros(M)
    dS_xy_xz_chain = np.zeros(M)
    dS_ty_tz_chain = np.zeros(M)

    for im in range(n_meas):
        if im > 0:
            for _ in range(sep):
                su2_sweep(U, beta, rng, mask_even, mask_odd)

        # Untwisted plaquettes
        P_tx = su2_plaquette(U, 0, 1)  # (M, Lt, Lx, Ly, Lz, 4)
        P_ty = su2_plaquette(U, 0, 2)
        P_tz = su2_plaquette(U, 0, 3)
        P_xy = su2_plaquette(U, 1, 2)
        P_xz = su2_plaquette(U, 1, 3)
        P_yz = su2_plaquette(U, 2, 3)

        p0_all = np.stack([
            P_tx[..., 0], P_ty[..., 0], P_tz[..., 0],
            P_xy[..., 0], P_xz[..., 0], P_yz[..., 0],
        ], axis=-1)
        P_chain += p0_all.mean(axis=(1, 2, 3, 4, 5))
        P2_chain += (p0_all**2).mean(axis=(1, 2, 3, 4, 5))

        # Idealized (t,x)-only W = sum_{p in (t,x)} vec(u_p)
        W = P_tx[..., 1:].sum(axis=(1, 2, 3, 4))  # (M, 3)
        Wnorm = np.linalg.norm(W, axis=-1)
        W2_chain += Wnorm**2
        bonus_S2_chain += log_sinh_over_x(B * Wnorm)
        bonus_cosh_chain += log_cosh(B * W[:, 2])

        # EXACT full Landau-gauge shift Delta S = S_m(Phi(U)) - S_0(U)
        # In S_m, the (t,x) plaquette at (Lt-1, Lx-1, y, z) has sign flipped (-u'_{p,0})
        U_tw = apply_landau_twist_su2(U)
        P_tx_tw = su2_plaquette(U_tw, 0, 1)[..., 0].copy()
        P_tx_tw[:, Lt - 1, Lx - 1, :, :] *= -1.0  # Z_2 twist in S_m

        P_ty_tw = su2_plaquette(U_tw, 0, 2)[..., 0]
        P_tz_tw = su2_plaquette(U_tw, 0, 3)[..., 0]
        P_xy_tw = su2_plaquette(U_tw, 1, 2)[..., 0]
        P_xz_tw = su2_plaquette(U_tw, 1, 3)[..., 0]

        # Delta S = beta * sum (u_{p,0} - eps_p * u'_{p,0})
        dS_tx_chain += beta * (P_tx[..., 0] - P_tx_tw).sum(axis=(1, 2, 3, 4))
        dS_xy_xz_chain += beta * (
            (P_xy[..., 0] - P_xy_tw) + (P_xz[..., 0] - P_xz_tw)
        ).sum(axis=(1, 2, 3, 4))
        dS_ty_tz_chain += beta * (
            (P_ty[..., 0] - P_ty_tw) + (P_tz[..., 0] - P_tz_tw)
        ).sum(axis=(1, 2, 3, 4))

    P_chain /= n_meas
    P2_chain /= n_meas
    W2_chain /= n_meas
    bonus_S2_chain /= n_meas
    bonus_cosh_chain /= n_meas
    dS_tx_chain /= n_meas
    dS_xy_xz_chain /= n_meas
    dS_ty_tz_chain /= n_meas

    def ms(arr):
        return float(arr.mean()), float(arr.std(ddof=1) / np.sqrt(len(arr)))

    P_m, P_se = ms(P_chain)
    P2_m, _ = ms(P2_chain)
    W2_m, W2_se = ms(W2_chain)
    bS2_m, bS2_se = ms(bonus_S2_chain)
    bC_m, bC_se = ms(bonus_cosh_chain)
    dtx_m, dtx_se = ms(dS_tx_chain)
    dxy_m, dxy_se = ms(dS_xy_xz_chain)
    dty_m, dty_se = ms(dS_ty_tz_chain)

    F_ab = beta * V * P_m * (1.0 - np.cos(delta))
    F_S2 = F_ab - bS2_m
    F_cosh = F_ab - bC_m
    F_full = dtx_m + dxy_m + dty_m
    F_z2_jensen = 2.0 * beta * Ly * Lz * P_m

    # Exact analytic predictions for the non-abelian transverse obstruction
    sin2_sum_t = np.sum(np.sin(np.pi * np.arange(Lt) / (Lt * Lx))**2)
    pred_dxy = 2.0 * beta * Lx * Ly * Lz * P_m * sin2_sum_t
    pred_dty = beta * Lx * Ly * Lz * P_m  # exact for Lx >= 2 since sum_{x=0}^{Lx-1} sin^2(pi x / Lx) = Lx / 2

    return {
        "P": P_m, "P_se": P_se, "P2": P2_m,
        "W2": W2_m, "W2_se": W2_se, "W2_exact": V * (1.0 - P2_m),
        "F_ab": F_ab, "LB_ab": np.exp(-F_ab),
        "bonus_S2": bS2_m, "bonus_S2_se": bS2_se, "F_S2": F_S2, "LB_S2": np.exp(-F_S2),
        "bonus_cosh": bC_m, "bonus_cosh_se": bC_se, "F_cosh": F_cosh, "LB_cosh": np.exp(-F_cosh),
        "dS_tx": dtx_m, "dS_tx_se": dtx_se,
        "dS_xy_xz": dxy_m, "dS_xy_xz_se": dxy_se, "pred_dxy": pred_dxy,
        "dS_ty_tz": dty_m, "dS_ty_tz_se": dty_se, "pred_dty": pred_dty,
        "F_full": F_full, "F_z2_jensen": F_z2_jensen,
    }


# =============================================================================
# 4D U(1) Lattice Metropolis & Exact Spreading Comparison
# Axes: (M, Lt, Lx, Ly, Lz, 4_mu), angle theta in [-pi, pi)
# =============================================================================

def u1_staple_cos_sin(th, mu):
    """Compute Re/Im of staple sum V = sum exp(i * staple_angle) so Re(e^{i th_mu} V^*) = cos(th_mu)*ReV + sin(th_mu)*ImV."""
    ax_mu = mu + 1
    reV = np.zeros_like(th[..., 0])
    imV = np.zeros_like(th[..., 0])
    th_mu = th[..., mu]
    for nu in range(4):
        if nu == mu:
            continue
        ax_nu = nu + 1
        th_nu = th[..., nu]
        # Forward staple angle: th_nu(x) + th_mu(x+nu) - th_nu(x+mu)
        ang_f = th_nu + np.roll(th_mu, -1, axis=ax_nu) - np.roll(th_nu, -1, axis=ax_mu)
        reV += np.cos(ang_f)
        imV += np.sin(ang_f)
        # Backward staple angle: -th_nu(x-nu) + th_mu(x-nu) + th_nu(x+mu-nu)
        th_nu_mnu = np.roll(th_nu, 1, axis=ax_nu)
        th_mu_mnu = np.roll(th_mu, 1, axis=ax_nu)
        th_nu_pmu_mnu = np.roll(th_nu_mnu, -1, axis=ax_mu)
        ang_b = -th_nu_mnu + th_mu_mnu + th_nu_pmu_mnu
        reV += np.cos(ang_b)
        imV += np.sin(ang_b)
    return reV, imV


def u1_plaquette_angle(th, mu, nu):
    ax_mu = mu + 1
    ax_nu = nu + 1
    t_mu = th[..., mu]
    t_nu = th[..., nu]
    return t_mu + np.roll(t_nu, -1, axis=ax_mu) - np.roll(t_mu, -1, axis=ax_nu) - t_nu


def u1_sweep(th, beta, rng, mask_even, mask_odd, n_hits=4):
    """Checkerboard Metropolis sweep for 4D U(1) Wilson action S = -beta * sum cos(theta_p)."""
    step = min(np.pi, 2.2 / np.sqrt(max(beta, 0.5)))
    for mu in range(4):
        for mask in (mask_even, mask_odd):
            reV, imV = u1_staple_cos_sin(th, mu)
            reVm = reV[:, mask]
            imVm = imV[:, mask]
            cur = th[:, mask, mu]
            cur_act = beta * (np.cos(cur) * reVm + np.sin(cur) * imVm)
            for _ in range(n_hits):
                prop = cur + rng.uniform(-step, step, size=cur.shape)
                prop_act = beta * (np.cos(prop) * reVm + np.sin(prop) * imVm)
                dE = prop_act - cur_act
                acc = (dE >= 0.0) | (rng.random(cur.shape) < np.exp(np.minimum(dE, 0.0)))
                cur = np.where(acc, prop, cur)
                cur_act = np.where(acc, prop_act, cur_act)
            th[:, mask, mu] = (cur + np.pi) % (2.0 * np.pi) - np.pi


def run_u1_point(dims, beta, M=120, n_therm=50, n_meas=20, sep=2, seed=1042):
    """Run vectorized 4D U(1) MC and verify exact Landau-gauge spreading + cosh bound."""
    Lt, Lx, Ly, Lz = dims
    V = Lt * Lx * Ly * Lz
    delta = np.pi / (Lt * Lx)
    B = beta * np.sin(delta)

    rng = np.random.default_rng(seed)
    th = np.zeros((M, Lt, Lx, Ly, Lz, 4), dtype=np.float64)

    t, x, y, z = np.meshgrid(
        np.arange(Lt), np.arange(Lx), np.arange(Ly), np.arange(Lz), indexing="ij"
    )
    parity = (t + x + y + z) % 2
    mask_even = parity == 0
    mask_odd = parity == 1

    for _ in range(n_therm):
        u1_sweep(th, beta, rng, mask_even, mask_odd)

    P_chain = np.zeros(M)
    W3_sq_chain = np.zeros(M)
    bonus_cosh_chain = np.zeros(M)
    max_transverse_err = 0.0
    max_tx_identity_err = 0.0

    # Precompute Landau-gauge shifts
    ang_x = np.pi * np.arange(Lt, dtype=np.float64) / (Lt * Lx)
    ang_t = -np.pi * np.arange(Lx, dtype=np.float64) / Lx

    for im in range(n_meas):
        if im > 0:
            for _ in range(sep):
                u1_sweep(th, beta, rng, mask_even, mask_odd)

        ptx = u1_plaquette_angle(th, 0, 1)
        pty = u1_plaquette_angle(th, 0, 2)
        ptz = u1_plaquette_angle(th, 0, 3)
        pxy = u1_plaquette_angle(th, 1, 2)
        pxz = u1_plaquette_angle(th, 1, 3)
        pyz = u1_plaquette_angle(th, 2, 3)

        c_all = np.stack([
            np.cos(ptx), np.cos(pty), np.cos(ptz),
            np.cos(pxy), np.cos(pxz), np.cos(pyz),
        ], axis=-1)
        P_chain += c_all.mean(axis=(1, 2, 3, 4, 5))

        W3 = np.sin(ptx).sum(axis=(1, 2, 3, 4))
        W3_sq_chain += W3**2
        bonus_cosh_chain += log_cosh(B * W3)

        # Verify exact Landau-gauge identity on the first measurement
        if im == 0:
            th_tw = th.copy()
            th_tw[..., 1] += ang_x[None, :, None, None, None]
            th_tw[:, Lt - 1, :, :, :, 0] += ang_t[None, :, None, None]
            # Check transverse invariance
            for (mu, nu, p_orig) in [(0, 2, pty), (0, 3, ptz), (1, 2, pxy), (1, 3, pxz)]:
                p_new = u1_plaquette_angle(th_tw, mu, nu)
                err = np.max(np.abs(np.cos(p_new) - np.cos(p_orig)))
                max_transverse_err = max(max_transverse_err, float(err))
            # Check (t,x) exact shift by +delta (with -1 twist at (Lt-1, Lx-1))
            ptx_tw = u1_plaquette_angle(th_tw, 0, 1)
            cos_tw = np.cos(ptx_tw)
            cos_tw[:, Lt - 1, Lx - 1, :, :] *= -1.0
            cos_expected = np.cos(ptx + delta)
            max_tx_identity_err = float(np.max(np.abs(cos_tw - cos_expected)))

    P_chain /= n_meas
    W3_sq_chain /= n_meas
    bonus_cosh_chain /= n_meas

    P_m = float(P_chain.mean())
    W3_sq_m = float(W3_sq_chain.mean())
    bC_m = float(bonus_cosh_chain.mean())
    bC_se = float(bonus_cosh_chain.std(ddof=1) / np.sqrt(M))
    F_ab = beta * V * P_m * (1.0 - np.cos(delta))
    F_cosh = F_ab - bC_m

    return {
        "P": P_m,
        "W3_sq": W3_sq_m,
        "F_ab": F_ab, "LB_ab": np.exp(-F_ab),
        "bonus_cosh": bC_m, "bonus_cosh_se": bC_se,
        "F_cosh": F_cosh, "LB_cosh": np.exp(-F_cosh),
        "max_transverse_err": max_transverse_err,
        "max_tx_identity_err": max_tx_identity_err,
    }


def main():
    t0 = time.time()
    betas = [1.0, 1.5, 2.0, 2.5]
    configs = [
        ("3^3 x 2", (2, 3, 3, 3), 120, 40, 20),
        ("4^4",     (4, 4, 4, 4), 60,  40, 15),
    ]

    for label, dims, M, n_therm, n_meas in configs:
        Lt, Lx, Ly, Lz = dims
        V = Lt * Lx * Ly * Lz
        delta = np.pi / (Lt * Lx)
        print("=" * 108)
        print(f"LATTICE: {label} (Lt={Lt}, Lx={Lx}, Ly={Ly}, Lz={Lz}, V={V}, delta=pi/{Lt*Lx}={delta:.4f})")
        print("=" * 108)

        print("\n--- 4D SU(2): Idealized (t,x)-only bounds vs Exact Non-Abelian Full Shift ---")
        print(
            f"{'beta':>5} | {'<P>':>7} | {'F_ab':>7} {'LB_ab':>7} | "
            f"{'b_S2':>7} {'LB_S2':>7} | {'b_cosh':>7} {'LB_c':>7} | "
            f"{'W2/W2ex':>7} | {'dS_tx':>7} {'dS_xyxz':>8} ({'pred':>7}) {'dS_tytz':>8} ({'pred':>7}) | {'F_full':>8} {'F_Z2':>7}"
        )
        for beta in betas:
            r = run_su2_point(dims, beta, M=M, n_therm=n_therm, n_meas=n_meas, seed=42 + int(10 * beta))
            print(
                f"{beta:5.1f} | {r['P']:7.4f} | {r['F_ab']:7.4f} {r['LB_ab']:7.4f} | "
                f"{r['bonus_S2']:7.4f} {r['LB_S2']:7.4f} | {r['bonus_cosh']:7.4f} {r['LB_cosh']:7.4f} | "
                f"{r['W2']/r['W2_exact']:7.4f} | "
                f"{r['dS_tx']:7.2f} {r['dS_xy_xz']:8.2f} ({r['pred_dxy']:7.2f}) "
                f"{r['dS_ty_tz']:8.2f} ({r['pred_dty']:7.2f}) | {r['F_full']:8.2f} {r['F_z2_jensen']:7.2f}"
            )

        print("\n--- 4D U(1): Exact Landau-Gauge Spreading & 1D Cosh Bound ---")
        print(
            f"{'beta':>5} | {'<P>':>7} | {'F_ab':>7} {'LB_ab':>7} | "
            f"{'b_cosh':>7} {'+-se':>6} {'LB_c':>7} | {'<W3^2>':>8} | {'tr_err':>8} {'tx_err':>8}"
        )
        for beta in betas:
            ru = run_u1_point(dims, beta, M=M, n_therm=n_therm + 10, n_meas=n_meas, seed=1042 + int(10 * beta))
            print(
                f"{beta:5.1f} | {ru['P']:7.4f} | {ru['F_ab']:7.4f} {ru['LB_ab']:7.4f} | "
                f"{ru['bonus_cosh']:7.4f} {ru['bonus_cosh_se']:6.4f} {ru['LB_cosh']:7.4f} | "
                f"{ru['W3_sq']:8.3f} | {ru['max_transverse_err']:8.1e} {ru['max_tx_identity_err']:8.1e}"
            )
        print()

    print(f"Total elapsed: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
