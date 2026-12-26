#!/usr/bin/env python3
"""
Batch 14 — Numerical Test of Claude's M155 Gluing Lemma (GL) in 4D SU(2) at beta = 1.0.

Tests:
  1. Direct (GI-SM) on inner box Lambda_1 = {0..5}^4 (6^4) with core Delta = {2,3}^4
     (depth >= 2 from shell dLambda_1) across 5 extreme boundary classes:
       - cold (I)
       - Z2-frustrated (checkerboard -I on shell)
       - non-central tilted (exp(i pi/3 sigma_3) — nonzero first-order response per M153)
       - Haar random shell
       - non-abelian twisted (exp(i pi/3 sigma_mu) by direction mu — non-commuting holonomies!)
  2. Embedded gluing test (GL) on Lambda_1 = {1..6}^4 inside Lambda_2 = {0..7}^4 (8^4)
     with live fluctuating Wilson annulus Lambda_2 \ Lambda_1 under the same 5 outer boundaries
     on dLambda_2, measuring core Delta = {3,4}^4 (depth >= 2 from dLambda_1, >= 3 from dLambda_2).
  3. Quenched random-annulus conditional test: draw K = 16 independent inner-shell configurations
     eta_k on dLambda_1 from the embedded Lambda_2 measure (and 16 pure Haar-random shells),
     freeze eta_k, and measure the spread of E_{Lambda_1}^{eta_k}[F] across eta_k!

Observables on core Delta (gauge-invariant, depth >= 2):
  - P_core: mean of all 24 plaquettes inside the 2^4 core cube
  - L6_core: mean of 16 bent 6-link (chair) Wilson loops inside the 2^4 core cube
  - TV_hist & W1: empirical 20-bin TV distance and 1D Wasserstein-1 distance of the single
    central plaquette trace x = (1/2) Tr(U_p) in [-1, 1] (with jackknife/bootstrap SE).

Uses exact vectorized 4D SU(2) Kennedy-Pendleton heat-bath in quaternion representation.
"""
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
    """Exact Kennedy-Pendleton sampler for a0 in [-1, 1] with density ~ sqrt(1-a0^2) exp(alpha * a0)."""
    # Vectorized rejection sampler; for alpha = beta*||S|| <= 6, acceptance > 70%
    n = alpha.shape[0]
    a0 = np.empty(n, dtype=np.float64)
    todo = np.arange(n)
    # Handle tiny alpha (< 1e-8) directly via uniform SU(2)
    tiny = alpha < 1e-8
    if np.any(tiny):
        idx = np.where(tiny)[0]
        q = rand_haar_q((len(idx),), rng)
        a0[idx] = q[:, 0]
        todo = np.where(~tiny)[0]
    while len(todo) > 0:
        al = alpha[todo]
        m = len(todo)
        r1 = rng.uniform(1e-15, 1.0, size=m)
        r2 = rng.uniform(1e-15, 1.0, size=m)
        r3 = rng.uniform(0.0, 1.0, size=m)
        lam2 = -(np.log(r1) + np.cos(2.0 * np.pi * r3) ** 2 * np.log(r2)) / (2.0 * al)
        r4 = rng.uniform(0.0, 1.0, size=m)
        acc = (r4 * r4 <= 1.0 - lam2) & (lam2 <= 1.0)
        if np.any(acc):
            a0[todo[acc]] = 1.0 - 2.0 * lam2[acc]
            todo = todo[~acc]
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
    # V = S / norm (identity where norm == 0)
    V = np.zeros_like(Sf)
    V[:, 0] = 1.0
    nz = norm > 1e-12
    V[nz] = Sf[nz] / norm[nz, None]
    U = qmul(W, V)
    return U.reshape(orig_shape + (4,))


# ==================== 4D BOX LATTICE WITH FROZEN SHELL ====================
def make_boundary_mask(L):
    """
    Boolean mask free[x,y,z,t,mu] = True iff link (x,mu) is a FREE link in box {0..L-1}^4.
    A link (x, mu) has endpoints x and x+e_mu (only valid when x[mu] < L-1).
    It is a SHELL link iff BOTH endpoints lie on the boundary of {0..L-1}^4
    (i.e. both endpoints have some coord in {0, L-1}, specifically a shared boundary face,
    or conservatively: any link whose both endpoints are shell sites is frozen!).
    """
    coords = np.indices((L, L, L, L))
    on_bdy = np.any((coords == 0) | (coords == L - 1), axis=0)  # shape (L,L,L,L)
    free = np.zeros((L, L, L, L, 4), dtype=bool)
    for mu in range(4):
        sl0 = [slice(None)] * 4
        sl1 = [slice(None)] * 4
        sl0[mu] = slice(0, L - 1)
        sl1[mu] = slice(1, L)
        # Valid link in box: free iff at least one endpoint is an interior site
        free[tuple(sl0) + (mu,)] = (~on_bdy[tuple(sl0)]) | (~on_bdy[tuple(sl1)])
    return free, on_bdy


def init_box(L, bdy_class, rng):
    """Initialize U[L, L, L, L, 4, 4] with given boundary class on shell links and identity inside."""
    U = np.zeros((L, L, L, L, 4, 4), dtype=np.float64)
    U[..., 0] = 1.0
    free, _ = make_boundary_mask(L)
    # Set shell links (not free, and valid in-box links)
    shell = np.zeros((L, L, L, L, 4), dtype=bool)
    for mu in range(4):
        sl = [slice(None)] * 4
        sl[mu] = slice(0, L - 1)
        shell[tuple(sl) + (mu,)] = ~free[tuple(sl) + (mu,)]

    if bdy_class == "cold":
        pass
    elif bdy_class == "z2_frustrated":
        # Checkerboard -I on half the shell links -> maximizes plaquette frustration on shell
        c = np.indices((L, L, L, L))
        for mu in range(4):
            # Flip sign on links where sum of transverse coords is odd (gives -1 on every shell plaquette!)
            parity = (c[(mu + 1) % 4] + c[(mu + 2) % 4]) % 2 == 1
            mask = shell[..., mu] & parity
            U[mask, mu, 0] = -1.0
    elif bdy_class == "tilted_noncentral":
        # Non-central U = exp(i * (pi/3) * sigma_3) = (0.5, 0, 0, sqrt(3)/2) on alternating shell links
        c = np.indices((L, L, L, L))
        for mu in range(4):
            mask = shell[..., mu] & ((c[(mu + 1) % 4] % 2) == 0)
            U[mask, mu, 0] = 0.5
            U[mask, mu, 3] = np.sqrt(3.0) / 2.0
    elif bdy_class == "haar_random":
        n_sh = int(np.sum(shell))
        U[shell] = rand_haar_q((n_sh,), rng)
    elif bdy_class == "nonabelian_twist":
        # Non-commuting SU(2) holonomies: mu=0 -> sigma_1, mu=1 -> sigma_2, mu=2 -> sigma_3, mu=3 -> (s1+s2+s3)/sqrt(3)
        axes = [
            np.array([1.0, 0.0, 0.0]),
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
            np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0),
        ]
        c = np.indices((L, L, L, L))
        for mu in range(4):
            # Vary angle by coordinate so every shell plaquette has non-abelian commutator!
            mask = shell[..., mu]
            ang = (np.pi / 3.0) * (1.0 + 0.5 * ((c[(mu + 1) % 4][mask] % 2)))
            U[mask, mu, 0] = np.cos(ang)
            U[mask, mu, 1:] = np.sin(ang)[:, None] * axes[mu][None, :]
    else:
        raise ValueError(bdy_class)
    return U, free


def build_sweep_indices(L, free):
    """Precompute checkerboard (mu, parity) index arrays for fast vectorized heat-bath."""
    c = np.indices((L, L, L, L))
    par = (c[0] + c[1] + c[2] + c[3]) % 2
    plan = []
    for mu in range(4):
        for p in (0, 1):
            mask = free[..., mu] & (par == p)
            pts = np.argwhere(mask)
            plan.append((mu, pts[:, 0], pts[:, 1], pts[:, 2], pts[:, 3]))
    return plan


def sweep_heatbath(U, L, plan, beta, rng):
    """One full vectorized Kennedy-Pendleton heat-bath sweep over all free links in {0..L-1}^4."""
    for mu, x0, x1, x2, x3 in plan:
        if len(x0) == 0:
            continue
        pts = [x0, x1, x2, x3]
        S = np.zeros((len(x0), 4), dtype=np.float64)
        for nu in range(4):
            if nu == mu:
                continue
            # Forward staple: U(x, nu) U(x+nu, mu) U(x+mu, nu)^dag (exists if pts[nu] < L-1)
            ok_f = pts[nu] < L - 1
            if np.any(ok_f):
                p = [arr[ok_f] for arr in pts]
                p_nu = [arr.copy() for arr in p]; p_nu[nu] += 1
                p_mu = [arr.copy() for arr in p]; p_mu[mu] += 1
                u1 = U[p[0], p[1], p[2], p[3], nu]
                u2 = U[p_nu[0], p_nu[1], p_nu[2], p_nu[3], mu]
                u3 = qconj(U[p_mu[0], p_mu[1], p_mu[2], p_mu[3], nu])
                # Note: plaquette is U(x,mu) U(x+mu,nu) U(x+nu,mu)^dag U(x,nu)^dag
                # so Re Tr(U(x,mu) * staple^dag) => staple = U(x,nu) U(x+nu,mu) U(x+mu,nu)^dag
                S[ok_f] += qmul(qmul(u1, u2), u3)
            # Backward staple: U(x-nu, nu)^dag U(x-nu, mu) U(x-nu+mu, nu) (exists if pts[nu] > 0)
            ok_b = pts[nu] > 0
            if np.any(ok_b):
                p = [arr[ok_b] for arr in pts]
                p_mnu = [arr.copy() for arr in p]; p_mnu[nu] -= 1
                p_mnu_mu = [arr.copy() for arr in p_mnu]; p_mnu_mu[mu] += 1
                u1 = qconj(U[p_mnu[0], p_mnu[1], p_mnu[2], p_mnu[3], nu])
                u2 = U[p_mnu[0], p_mnu[1], p_mnu[2], p_mnu[3], mu]
                u3 = U[p_mnu_mu[0], p_mnu_mu[1], p_mnu_mu[2], p_mnu_mu[3], nu]
                S[ok_b] += qmul(qmul(u1, u2), u3)
        U[x0, x1, x2, x3, mu] = heatbath_from_staples(S, beta, rng)


def measure_core(U, c0):
    """
    Measure gauge-invariant observables on the 2^4 core cube {c0, c0+1}^4:
      1. P_core: mean of all 24 plaquettes inside {c0, c0+1}^4
      2. L6_core: mean of 12 bent 6-link (chair) loops inside {c0, c0+1}^4
      3. p0_trace: single central plaquette (c0,c0,c0,c0; mu=0, nu=1) trace in [-1, 1]
    """
    # All 24 plaquettes inside {c0, c0+1}^4: 6 planes (mu<nu) x 4 transverse positions
    p_sum = 0.0
    p0 = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            other = [d for d in range(4) if d != mu and d != nu]
            for b0 in (0, 1):
                for b1 in (0, 1):
                    x = [c0, c0, c0, c0]
                    x[other[0]] += b0
                    x[other[1]] += b1
                    x_mu = list(x); x_mu[mu] += 1
                    x_nu = list(x); x_nu[nu] += 1
                    u1 = U[x[0], x[1], x[2], x[3], mu]
                    u2 = U[x_mu[0], x_mu[1], x_mu[2], x_mu[3], nu]
                    u3 = qconj(U[x_nu[0], x_nu[1], x_nu[2], x_nu[3], mu])
                    u4 = qconj(U[x[0], x[1], x[2], x[3], nu])
                    tr = qmul(qmul(u1, u2), qmul(u3, u4))[0]
                    p_sum += tr
                    if mu == 0 and nu == 1 and b0 == 0 and b1 == 0:
                        p0 = tr
    P_core = p_sum / 24.0

    # 12 bent 6-link loops (chair loops) at corner (c0,c0,c0,c0): choose ordered (mu, nu, rho) with mu<nu, rho!=mu,nu
    l6_sum = 0.0
    cnt6 = 0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            for rho in range(4):
                if rho == mu or rho == nu:
                    continue
                # Path: +mu, +nu, +rho, -mu, -nu, -rho
                x = [c0, c0, c0, c0]
                a = U[x[0], x[1], x[2], x[3], mu]
                x[mu] += 1
                a = qmul(a, U[x[0], x[1], x[2], x[3], nu])
                x[nu] += 1
                a = qmul(a, U[x[0], x[1], x[2], x[3], rho])
                x[rho] += 1
                x[mu] -= 1
                a = qmul(a, qconj(U[x[0], x[1], x[2], x[3], mu]))
                x[nu] -= 1
                a = qmul(a, qconj(U[x[0], x[1], x[2], x[3], nu]))
                x[rho] -= 1
                a = qmul(a, qconj(U[x[0], x[1], x[2], x[3], rho]))
                l6_sum += a[0]
                cnt6 += 1
    L6_core = l6_sum / cnt6
    return P_core, L6_core, p0


def run_ensemble(L, c0, bdy_class, beta, n_therm, n_meas, n_skip, rng, init_U=None, custom_free=None):
    if init_U is None:
        U, free = init_box(L, bdy_class, rng)
    else:
        U = init_U.copy()
        free = custom_free
    plan = build_sweep_indices(L, free)
    for _ in range(n_therm):
        sweep_heatbath(U, L, plan, beta, rng)
    Ps = np.empty(n_meas)
    L6s = np.empty(n_meas)
    p0s = np.empty(n_meas)
    for i in range(n_meas):
        for _ in range(n_skip):
            sweep_heatbath(U, L, plan, beta, rng)
        Ps[i], L6s[i], p0s[i] = measure_core(U, c0)
    return Ps, L6s, p0s, U


def tv_and_w1(samples_a, samples_b, n_bins=20):
    edges = np.linspace(-1.0, 1.0, n_bins + 1)
    ha, _ = np.histogram(samples_a, bins=edges, density=False)
    hb, _ = np.histogram(samples_b, bins=edges, density=False)
    pa = ha / ha.sum()
    pb = hb / hb.sum()
    tv = 0.5 * float(np.sum(np.abs(pa - pb)))
    # Exact 1D Wasserstein-1 on sorted equal-length arrays
    w1 = float(np.mean(np.abs(np.sort(samples_a) - np.sort(samples_b))))
    return tv, w1


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261225)
    beta = 1.0
    bdy_classes = ["cold", "z2_frustrated", "tilted_noncentral", "haar_random", "nonabelian_twist"]

    # 1. Direct (GI-SM) on Lambda_1 = 6^4, core Delta = {2,3}^4 (depth >= 2 from dLambda_1)
    print("=== PART 1: DIRECT (GI-SM) ON LAMBDA_1 = 6^4 (CORE DEPTH >= 2, BETA = 1.0) ===")
    n_therm_6, n_meas_6, n_skip_6 = 40, 2000, 2
    res6 = {}
    for cls in bdy_classes:
        Ps, L6s, p0s, _ = run_ensemble(6, 2, cls, beta, n_therm_6, n_meas_6, n_skip_6, rng)
        res6[cls] = (Ps, L6s, p0s)
        print(f"  6^4 [{cls:18s}] | P_core={Ps.mean():.6f} +/- {Ps.std()/np.sqrt(n_meas_6):.6f} | "
              f"L6_core={L6s.mean():.6f} +/- {L6s.std()/np.sqrt(n_meas_6):.6f}")

    # Pairwise max differences on 6^4
    p_means_6 = [res6[c][0].mean() for c in bdy_classes]
    l6_means_6 = [res6[c][1].mean() for c in bdy_classes]
    max_tv_6, max_w1_6 = 0.0, 0.0
    for i in range(len(bdy_classes)):
        for j in range(i + 1, len(bdy_classes)):
            tv, w1 = tv_and_w1(res6[bdy_classes[i]][2], res6[bdy_classes[j]][2])
            max_tv_6 = max(max_tv_6, tv)
            max_w1_6 = max(max_w1_6, w1)
    # Null baseline TV/W1 between two independent halves of cold 6^4 (finite-sample noise floor)
    null_tv_6, null_w1_6 = tv_and_w1(res6["cold"][2][:1000], res6["cold"][2][1000:])
    print(f"  >>> 6^4 DIRECT SPREAD: dP_max={max(p_means_6)-min(p_means_6):.6f}, "
          f"dL6_max={max(l6_means_6)-min(l6_means_6):.6f}, "
          f"TV_p0_max={max_tv_6:.4f} (null_half={null_tv_6:.4f}), W1_p0_max={max_w1_6:.5f} (null_half={null_w1_6:.5f})")

    # 2. Embedded (GL) on Lambda_1 = {1..6}^4 inside Lambda_2 = {0..7}^4 (8^4, live Wilson annulus)
    print("\n=== PART 2: EMBEDDED (GL) ON LAMBDA_1 SUBSET LAMBDA_2 = 8^4 (LIVE ANNULUS, BETA = 1.0) ===")
    n_therm_8, n_meas_8, n_skip_8 = 40, 1200, 2
    res8 = {}
    saved_shells = {}
    for cls in bdy_classes:
        Ps, L6s, p0s, U8 = run_ensemble(8, 3, cls, beta, n_therm_8, n_meas_8, n_skip_8, rng)
        res8[cls] = (Ps, L6s, p0s)
        if cls in ("cold", "nonabelian_twist"):
            # Harvest 12 independent inner-shell configurations on {1..6}^4 from the live 8^4 run!
            shells = []
            _, free8 = init_box(8, cls, rng)
            plan8 = build_sweep_indices(8, free8)
            for _ in range(12):
                for _ in range(5):
                    sweep_heatbath(U8, 8, plan8, beta, rng)
                shells.append(U8[1:7, 1:7, 1:7, 1:7].copy())
            saved_shells[cls] = shells
        print(f"  8^4 [{cls:18s}] | P_core={Ps.mean():.6f} +/- {Ps.std()/np.sqrt(n_meas_8):.6f} | "
              f"L6_core={L6s.mean():.6f} +/- {L6s.std()/np.sqrt(n_meas_8):.6f}")

    p_means_8 = [res8[c][0].mean() for c in bdy_classes]
    l6_means_8 = [res8[c][1].mean() for c in bdy_classes]
    max_tv_8, max_w1_8 = 0.0, 0.0
    for i in range(len(bdy_classes)):
        for j in range(i + 1, len(bdy_classes)):
            tv, w1 = tv_and_w1(res8[bdy_classes[i]][2], res8[bdy_classes[j]][2])
            max_tv_8 = max(max_tv_8, tv)
            max_w1_8 = max(max_w1_8, w1)
    null_tv_8, null_w1_8 = tv_and_w1(res8["cold"][2][:600], res8["cold"][2][600:])
    print(f"  >>> 8^4 EMBEDDED SPREAD: dP_max={max(p_means_8)-min(p_means_8):.6f}, "
          f"dL6_max={max(l6_means_8)-min(l6_means_8):.6f}, "
          f"TV_p0_max={max_tv_8:.4f} (null_half={null_tv_8:.4f}), W1_p0_max={max_w1_8:.5f} (null_half={null_w1_8:.5f})")

    # Compare 6^4 cold vs 8^4 cold (bulk convergence check)
    diff_6_8 = abs(res6["cold"][0].mean() - res8["cold"][0].mean())
    print(f"  >>> |P_core(6^4 cold) - P_core(8^4 cold)| = {diff_6_8:.6f}")

    # 3. Quenched random-annulus conditional test of (GL):
    # Freeze each harvested inner-shell eta_k on dLambda_1 (from 8^4 cold & nonabelian_twist, plus 12 pure Haar shells)
    # and measure E_{Lambda_1}^{eta_k}[P_core] to separate true conditional variance Var(E[F|eta]) from MC noise!
    print("\n=== PART 3: QUENCHED SHELL CONDITIONAL TEST OF (GL) (K=12 SHELLS PER FAMILY, M=600 EACH) ===")
    free6, _ = make_boundary_mask(6)
    for label, shell_list in [
        ("annulus_from_8^4_cold", saved_shells["cold"]),
        ("annulus_from_8^4_nonab", saved_shells["nonabelian_twist"]),
        ("independent_haar_shells", [init_box(6, "haar_random", rng)[0] for _ in range(12)]),
    ]:
        cond_means = []
        cond_ses = []
        for U_sh in shell_list:
            # Reset interior links to identity so only the shell eta_k is preserved!
            U_init = U_sh.copy()
            U_init[free6] = np.array([1.0, 0.0, 0.0, 0.0])
            Ps, _, _, _ = run_ensemble(6, 2, "custom", beta, 25, 600, 2, rng, init_U=U_init, custom_free=free6)
            cond_means.append(Ps.mean())
            cond_ses.append(Ps.std() / np.sqrt(len(Ps)))
        cond_means = np.array(cond_means)
        cond_ses = np.array(cond_ses)
        obs_var = float(np.var(cond_means, ddof=1))
        noise_var = float(np.mean(cond_ses ** 2))
        excess_std = math.sqrt(max(0.0, obs_var - noise_var))
        print(f"  [{label:24s}] mean={cond_means.mean():.6f} | raw_std={np.sqrt(obs_var):.6f} | "
              f"mc_se={np.sqrt(noise_var):.6f} | excess_cond_std={excess_std:.6f} | "
              f"range={cond_means.max()-cond_means.min():.6f}")

    print(f"\nDONE in {time.time() - t0:.1f}s.")


import math
if __name__ == "__main__":
    main()
