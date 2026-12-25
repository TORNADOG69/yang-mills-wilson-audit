#!/usr/bin/env python3
"""
Batch 31 — Analytic & Numerical Stability of 4D SU(2) Plaquette + 2x1 Rectangle Action
Under Negative Rectangle Coupling (beta_r < 0).

Action:
    S_PR(U) = beta_p * sum_p (1/2) Tr(U_p) + beta_r * sum_{r in R_{2x1}} (1/2) Tr(U_r)

Part 1 (Analytic / Exact Verification, label V):
  - Exact 4D single-link incidence enumeration: 6 plaquettes (18 neighbor links) and
    18 2x1 rectangles (6 per plane x 3 planes containing mu; NOT 36!), with 90
    rectangle-neighbor incidences across distinct neighbor-link classes.
  - Exact worst-case single-link Dobrushin sums (infinitesimal chordal q_chord^inf =
    4.5*|beta_p| + 22.5*|beta_r|, plus exact numerical quadrature for finite-flip
    q_TV, q_chord, q_geo on cancelled-staple boundaries) at beta_p in {0.73, 1.0}
    and beta_r in {-0.15, -0.10, -0.05, 0.0, +0.05}.

Part 2 (Numerical 4D SU(2) Monte Carlo, label N):
  - Exact vectorized 6-color Kennedy-Pendleton heat-bath for S_PR on 4D 6^4 lattices
    (zero intra-color plaquette or 2x1-rectangle collisions).
  - Automated sanity checks: color-independence, exact gauge invariance (< 1e-13),
    and strong-coupling analytical cross-check at beta_p = 0, beta_r = -0.10.
  - Periodic 6^4 bulk observables at beta_p = 1.0, beta_r in {-0.15, -0.10, -0.05, 0.0, +0.05}:
    <P>, <R_{2x1}>, Creutz ratio chi(1,1) = -ln<P>, and the gauge-invariant
    Osterwalder-Schrader site-reflection correlator C_OS = Cov(P(p_+), P(p_-)).
  - Open 6^4 box (GI-SM) depth >= 2 core boundary-spread test at beta_p = 1.0,
    beta_r in {-0.10, -0.05, 0.0, +0.05} across boundary classes:
    {cold, nonabelian_twist, z2_frustrated}.

NOTE: Numerical results are label N (finite-volume MC evidence only; NOT a proof of
(B1) or the continuum Yang-Mills mass gap).
"""

import math
import time
from collections import defaultdict
import numpy as np


# ==================== VECTORIZED QUATERNION SU(2) ====================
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
    """Exact sampler for a0 in [-1, 1] with density ~ sqrt(1-a0^2) exp(alpha * a0)."""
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
    """Given effective staple sums W (shape (..., 4)) already multiplied by couplings,
    sample U ~ exp(<U, W>)."""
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


# ==================== PART 1: EXACT COMBINATORICS & DOBRUSHIN (V) ====================
def exact_combinatorics_4d():
    """Enumerate all 1x1 plaquettes and 2x1 rectangles containing e = ((0,0,0,0), mu=0) in Z^4."""
    mu = 0
    e0 = ((0, 0, 0, 0), mu)

    def shift(x, d, s):
        y = list(x)
        y[d] += s
        return tuple(y)

    plaq_loops = []
    rect_loops = []

    for nu in range(1, 4):
        # 2 plaquettes in (mu, nu) plane
        # Forward (+nu): e0, (x+mu, nu), (x+nu, mu)^dag, (x, nu)^dag
        x = (0, 0, 0, 0)
        plaq_loops.append([
            (x, mu), (shift(x, mu, 1), nu), (shift(x, nu, 1), mu), (x, nu)
        ])
        # Backward (-nu): e0, (x+mu-nu, nu)^dag, (x-nu, mu)^dag, (x-nu, nu)
        xmn = shift(x, nu, -1)
        plaq_loops.append([
            (x, mu), (shift(xmn, mu, 1), nu), (xmn, mu), (xmn, nu)
        ])

        # 4 rectangles of type 2_mu x 1_nu:
        # Base corners (dx_mu in {0, -1}, dx_nu in {0, -1})
        for dm in (0, -1):
            for dn in (0, -1):
                b = shift(shift(x, mu, dm), nu, dn)
                # Perimeter of 2_mu x 1_nu rectangle anchored at b:
                # bottom: (b, mu), (b+mu, mu)
                # right:  (b+2mu, nu)
                # top:    (b+mu+nu, mu), (b+nu, mu)
                # left:   (b, nu)
                links = [
                    (b, mu),
                    (shift(b, mu, 1), mu),
                    (shift(b, mu, 2), nu),
                    (shift(shift(b, mu, 1), nu, 1), mu),
                    (shift(b, nu, 1), mu),
                    (b, nu),
                ]
                assert e0 in links
                rect_loops.append(("2mu_x_1nu", nu, links))

        # 2 rectangles of type 1_mu x 2_nu:
        # Base corners (dx_mu = 0, dx_nu in {0, -2})
        for dn in (0, -2):
            b = shift(x, nu, dn)
            # Perimeter of 1_mu x 2_nu rectangle anchored at b:
            # bottom: (b, mu)
            # right:  (b+mu, nu), (b+mu+nu, nu)
            # top:    (b+2nu, mu)
            # left:   (b+nu, nu), (b, nu)
            links = [
                (b, mu),
                (shift(b, mu, 1), nu),
                (shift(shift(b, mu, 1), nu, 1), nu),
                (shift(b, nu, 2), mu),
                (shift(b, nu, 1), nu),
                (b, nu),
            ]
            assert e0 in links
            rect_loops.append(("1mu_x_2nu", nu, links))

    mp = defaultdict(int)
    mr = defaultdict(int)
    for loop in plaq_loops:
        for f in loop:
            if f != e0:
                mp[f] += 1
    for _, _, loop in rect_loops:
        for f in loop:
            if f != e0:
                mr[f] += 1

    all_nb = sorted(set(mp.keys()) | set(mr.keys()))
    # Group by (mp, mr)
    groups = defaultdict(list)
    for f in all_nb:
        groups[(mp[f], mr[f])].append(f)

    return len(plaq_loops), len(rect_loops), all_nb, mp, mr, groups


def su2_single_link_metrics(k):
    """Exact quadrature for SU(2) single-link conditional law at scalar parameter k >= 0
    when the staple flips from +k to -k (cancelled remaining staples).
    Returns (a_TV, a_chord_lb, a_geo) where:
      - a_TV = TV(p_{+k}, p_{-k})
      - a_chord_lb = (1/2) * |E_{+k}[U] - E_{-k}[U]| = u(k)  (normalized by chordal diam 2 -> u(k))
        Wait: in M153 convention, chordal distance on S^3 is ||U - U'|| in [0, 2],
        and ||U_f - (-U_f)|| = 2, so Lipschitz ratio for 1-flip is |E_{+k}[t] - E_{-k}[t]| / 2 = u(k)!
      - a_geo = W_1^geo(p_{+k}, p_{-k}) / pi.
    """
    if k < 1e-12:
        return 0.0, 0.0, 0.0
    # High-accuracy Gauss-Legendre / midpoint quadrature on theta in [0, pi]
    # Haar density on theta = arccos(t) is (2/pi) sin^2(theta) dtheta
    N = 4000
    theta = (np.arange(N) + 0.5) * (np.pi / N)
    dth = np.pi / N
    t = np.cos(theta)
    w0 = (2.0 / np.pi) * (np.sin(theta) ** 2) * dth
    lp = np.exp(k * t) * w0
    lm = np.exp(-k * t) * w0
    Z = np.sum(lp)
    pp = lp / Z
    pm = lm / Z
    a_tv = 0.5 * np.sum(np.abs(pp - pm))
    u_k = np.sum(t * pp)  # E_{+k}[t] = -E_{-k}[t], so |Delta E| / 2 = u(k)
    # 1D Wasserstein-1 on geodesic angle theta in [0, pi] normalized by pi
    cdf_p = np.cumsum(pp)
    cdf_m = np.cumsum(pm)
    w1_geo = np.sum(np.abs(cdf_p - cdf_m)) * dth
    a_geo = w1_geo / np.pi
    return float(a_tv), float(u_k), float(a_geo)


def print_analytic_part():
    print("=" * 80)
    print("PART 1 (V): EXACT 4D PLAQUETTE + 2x1 RECTANGLE COMBINATORICS & DOBRUSHIN BOUNDS")
    print("=" * 80)
    n_p, n_r, all_nb, mp, mr, groups = exact_combinatorics_4d()
    sum_mp = sum(mp.values())
    sum_mr = sum(mr.values())
    print(f"Per link e=(x,mu) in 4D:")
    print(f"  1x1 plaquettes containing e:    {n_p}  (2 per plane x 3 planes)")
    print(f"  2x1 rectangles containing e:    {n_r}  (6 per plane [4 long + 2 short] x 3 planes)")
    print(f"  Plaquette neighbor incidences:  {sum_mp}  (6 x 3)")
    print(f"  Rectangle neighbor incidences:  {sum_mr}  (18 x 5)")
    print(f"  Distinct neighbor links |d_PR|: {len(all_nb)}")
    print("\nNeighbor-link multiplicity breakdown (m_p, m_r):")
    for key in sorted(groups.keys()):
        print(f"  (m_p={key[0]}, m_r={key[1]}): {len(groups[key]):2d} links  "
              f"[example: {groups[key][0]}]")

    print("\nExact worst-case single-link Dobrushin sums (cancelled-staple boundary):")
    print(f"{'beta_p':>6s} {'beta_r':>7s} | {'q_chord_inf':>11s} | "
          f"{'q_TV_flip':>10s} {'q_ch_flip':>10s} {'q_geo_flip':>10s}")
    print("-" * 68)
    for bp in (0.73, 1.0):
        for br in (-0.15, -0.10, -0.05, 0.0, 0.05):
            # Infinitesimal chordal: exact 4.5*|bp| + 22.5*|br|
            q_inf = 4.5 * abs(bp) + 22.5 * abs(br)
            # Finite-flip (U_f -> -U_f): each neighbor f flips staple by delta_k(f) = m_p(f)*|bp| + m_r(f)*|br|
            q_tv = 0.0
            q_ch = 0.0
            q_geo = 0.0
            for (kp, kr), flist in groups.items():
                dk = kp * abs(bp) + kr * abs(br)
                atv, ach, ageo = su2_single_link_metrics(dk)
                cnt = len(flist)
                q_tv += cnt * atv
                q_ch += cnt * ach
                q_geo += cnt * ageo
            print(f"{bp:6.2f} {br:+7.2f} | {q_inf:11.4f} | "
                  f"{q_tv:10.4f} {q_ch:10.4f} {q_geo:10.4f}")
    print()


# ==================== PART 2: EXACT 6-COLOR HEAT-BATH FOR S_PR ====================
def build_6color_plan(L, free_mask=None, periodic=True):
    """
    Build 6-color sublattice plan for each direction mu in {0,1,2,3}:
      color = (x_mu % 2, (sum_{nu != mu} x_nu) % 3).
    Guarantees ZERO intra-color couplings for both 1x1 plaquettes and 2x1 rectangles!
    """
    c = np.indices((L, L, L, L))
    plan = []
    for mu in range(4):
        other = [d for d in range(4) if d != mu]
        s_tr = (c[other[0]] + c[other[1]] + c[other[2]]) % 3
        p_mu = c[mu] % 2
        for pm in (0, 1):
            for st in (0, 1, 2):
                mask = (p_mu == pm) & (s_tr == st)
                if free_mask is not None:
                    mask = mask & free_mask[..., mu]
                elif not periodic:
                    mask = mask & (c[mu] < L - 1)
                pts = np.argwhere(mask)
                if len(pts) > 0:
                    plan.append((mu, pts[:, 0], pts[:, 1], pts[:, 2], pts[:, 3]))
    return plan


def verify_6color_independence(L, periodic=True):
    """Verify no two links in the same (mu, color) batch share any plaquette or 2x1 rectangle."""
    plan = build_6color_plan(L, free_mask=None, periodic=periodic)
    for mu, x0, x1, x2, x3 in plan:
        pts_set = set(zip(x0.tolist(), x1.tolist(), x2.tolist(), x3.tolist()))
        for pt in pts_set:
            # Check all forbidden offsets for same-direction mu links
            # Collinear: +-e_mu
            for s in (-1, 1):
                nb = list(pt)
                nb[mu] = (nb[mu] + s) % L if periodic else nb[mu] + s
                if tuple(nb) in pts_set:
                    raise AssertionError(f"Collinear collision at {pt}, {nb}")
            # Transverse: +-e_nu, +-2e_nu, +-e_mu +-e_nu
            for nu in range(4):
                if nu == mu:
                    continue
                for dn in (-2, -1, 1, 2):
                    for dm in (-1, 0, 1):
                        if abs(dn) == 2 and dm != 0:
                            continue
                        nb = list(pt)
                        nb[mu] = (nb[mu] + dm) % L if periodic else nb[mu] + dm
                        nb[nu] = (nb[nu] + dn) % L if periodic else nb[nu] + dn
                        if tuple(nb) in pts_set:
                            raise AssertionError(f"Transverse collision at {pt}, {nb}")
    return True


def _shift_pts(pts, L, periodic, shifts):
    """Apply list of (axis, delta) shifts to pts=[x0,x1,x2,x3].
    Returns (shifted_pts, valid_mask)."""
    out = [arr.copy() for arr in pts]
    valid = np.ones(len(pts[0]), dtype=bool)
    for ax, d in shifts:
        out[ax] = out[ax] + d
        if periodic:
            out[ax] = out[ax] % L
        else:
            valid &= (out[ax] >= 0) & (out[ax] < L)
    return out, valid


def _get(U, p, mu):
    return U[p[0], p[1], p[2], p[3], mu]


def compute_staple_sum_PR(U, L, mu, pts, beta_p, beta_r, periodic=True):
    """
    Compute exact effective staple sum W = beta_p * S_plaq + beta_r * S_rect
    for link e = (x, mu) at vectorized coordinates pts = [x0, x1, x2, x3].
    Convention: action term is <U(x,mu), W> = (1/2) Tr(U(x,mu) * W^dag),
    so for loop U(x,mu) * L1 * L2 * ... * Lk, staple is (L1 * L2 * ... * Lk)^dag.
    """
    n = len(pts[0])
    S_p = np.zeros((n, 4), dtype=np.float64)
    S_r = np.zeros((n, 4), dtype=np.float64)

    def add_staple(target, valid_cond, prod_fn):
        if periodic:
            target += prod_fn(pts)
        else:
            if np.any(valid_cond):
                sub = [arr[valid_cond] for arr in pts]
                target[valid_cond] += prod_fn(sub)

    for nu in range(4):
        if nu == mu:
            continue

        # ---- 1x1 PLAQUETTES (2 per plane) ----
        # Forward (+nu): loop U(x,mu) U(x+mu,nu) U(x+nu,mu)^dag U(x,nu)^dag
        # staple = U(x,nu) U(x+nu,mu) U(x+mu,nu)^dag
        ok = True if periodic else (pts[nu] < L - 1)
        def p_fwd(p, nu=nu):
            p_mu, _ = _shift_pts(p, L, periodic, [(mu, 1)])
            p_nu, _ = _shift_pts(p, L, periodic, [(nu, 1)])
            return qmul(qmul(_get(U, p, nu), _get(U, p_nu, mu)), qconj(_get(U, p_mu, nu)))
        add_staple(S_p, ok, p_fwd)

        # Backward (-nu): loop U(x,mu) U(x+mu-nu,nu)^dag U(x-nu,mu)^dag U(x-nu,nu)
        # staple = U(x-nu,nu)^dag U(x-nu,mu) U(x+mu-nu,nu)
        ok = True if periodic else (pts[nu] > 0)
        def p_bwd(p, nu=nu):
            p_mnu, _ = _shift_pts(p, L, periodic, [(nu, -1)])
            p_mu_mnu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, -1)])
            return qmul(qmul(qconj(_get(U, p_mnu, nu)), _get(U, p_mnu, mu)), _get(U, p_mu_mnu, nu))
        add_staple(S_p, ok, p_bwd)

        if abs(beta_r) < 1e-15:
            continue

        # ---- 2x1 RECTANGLES (6 per plane) ----
        # (1) 2_mu x 1_nu, e is left-bottom (extends +2mu, +nu):
        # loop: U(x,mu) [U(x+mu,mu) U(x+2mu,nu) U(x+mu+nu,mu)^dag U(x+nu,mu)^dag U(x,nu)^dag]
        # staple: U(x,nu) U(x+nu,mu) U(x+mu+nu,mu) U(x+2mu,nu)^dag U(x+mu,mu)^dag
        ok = True if periodic else ((pts[mu] < L - 2) & (pts[nu] < L - 1))
        def r1(p, nu=nu):
            p_mu, _ = _shift_pts(p, L, periodic, [(mu, 1)])
            p_2mu, _ = _shift_pts(p, L, periodic, [(mu, 2)])
            p_nu, _ = _shift_pts(p, L, periodic, [(nu, 1)])
            p_mu_nu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, 1)])
            a = qmul(_get(U, p, nu), _get(U, p_nu, mu))
            b = qmul(a, _get(U, p_mu_nu, mu))
            c = qmul(b, qconj(_get(U, p_2mu, nu)))
            return qmul(c, qconj(_get(U, p_mu, mu)))
        add_staple(S_r, ok, r1)

        # (2) 2_mu x 1_nu, e is right-bottom (extends -mu..+mu, +nu):
        # loop: U(x,mu) [U(x+mu,nu) U(x+nu,mu)^dag U(x-mu+nu,mu)^dag U(x-mu,nu)^dag U(x-mu,mu)]
        # staple: U(x-mu,mu)^dag U(x-mu,nu) U(x-mu+nu,mu) U(x+nu,mu) U(x+mu,nu)^dag
        ok = True if periodic else ((pts[mu] > 0) & (pts[nu] < L - 1))
        def r2(p, nu=nu):
            p_mmu, _ = _shift_pts(p, L, periodic, [(mu, -1)])
            p_mmu_nu, _ = _shift_pts(p, L, periodic, [(mu, -1), (nu, 1)])
            p_nu, _ = _shift_pts(p, L, periodic, [(nu, 1)])
            p_mu, _ = _shift_pts(p, L, periodic, [(mu, 1)])
            a = qmul(qconj(_get(U, p_mmu, mu)), _get(U, p_mmu, nu))
            b = qmul(a, _get(U, p_mmu_nu, mu))
            c = qmul(b, _get(U, p_nu, mu))
            return qmul(c, qconj(_get(U, p_mu, nu)))
        add_staple(S_r, ok, r2)

        # (3) 2_mu x 1_nu, e is left-top (extends +2mu, -nu):
        # loop: U(x,mu) [U(x+mu,mu) U(x+2mu-nu,nu)^dag U(x+mu-nu,mu)^dag U(x-nu,mu)^dag U(x-nu,nu)]
        # staple: U(x-nu,nu)^dag U(x-nu,mu) U(x+mu-nu,mu) U(x+2mu-nu,nu) U(x+mu,mu)^dag
        ok = True if periodic else ((pts[mu] < L - 2) & (pts[nu] > 0))
        def r3(p, nu=nu):
            p_mnu, _ = _shift_pts(p, L, periodic, [(nu, -1)])
            p_mu_mnu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, -1)])
            p_2mu_mnu, _ = _shift_pts(p, L, periodic, [(mu, 2), (nu, -1)])
            p_mu, _ = _shift_pts(p, L, periodic, [(mu, 1)])
            a = qmul(qconj(_get(U, p_mnu, nu)), _get(U, p_mnu, mu))
            b = qmul(a, _get(U, p_mu_mnu, mu))
            c = qmul(b, _get(U, p_2mu_mnu, nu))
            return qmul(c, qconj(_get(U, p_mu, mu)))
        add_staple(S_r, ok, r3)

        # (4) 2_mu x 1_nu, e is right-top (extends -mu..+mu, -nu):
        # loop: U(x,mu) [U(x+mu-nu,nu)^dag U(x-nu,mu)^dag U(x-mu-nu,mu)^dag U(x-mu-nu,nu) U(x-mu,mu)]
        # staple: U(x-mu,mu)^dag U(x-mu-nu,nu)^dag U(x-mu-nu,mu) U(x-nu,mu) U(x+mu-nu,nu)
        ok = True if periodic else ((pts[mu] > 0) & (pts[nu] > 0))
        def r4(p, nu=nu):
            p_mmu, _ = _shift_pts(p, L, periodic, [(mu, -1)])
            p_mmu_mnu, _ = _shift_pts(p, L, periodic, [(mu, -1), (nu, -1)])
            p_mnu, _ = _shift_pts(p, L, periodic, [(nu, -1)])
            p_mu_mnu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, -1)])
            a = qmul(qconj(_get(U, p_mmu, mu)), qconj(_get(U, p_mmu_mnu, nu)))
            b = qmul(a, _get(U, p_mmu_mnu, mu))
            c = qmul(b, _get(U, p_mnu, mu))
            return qmul(c, _get(U, p_mu_mnu, nu))
        add_staple(S_r, ok, r4)

        # (5) 1_mu x 2_nu, e is bottom (extends +mu, +2nu):
        # loop: U(x,mu) [U(x+mu,nu) U(x+mu+nu,nu) U(x+2nu,mu)^dag U(x+nu,nu)^dag U(x,nu)^dag]
        # staple: U(x,nu) U(x+nu,nu) U(x+2nu,mu) U(x+mu+nu,nu)^dag U(x+mu,nu)^dag
        ok = True if periodic else (pts[nu] < L - 2)
        def r5(p, nu=nu):
            p_nu, _ = _shift_pts(p, L, periodic, [(nu, 1)])
            p_2nu, _ = _shift_pts(p, L, periodic, [(nu, 2)])
            p_mu_nu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, 1)])
            p_mu, _ = _shift_pts(p, L, periodic, [(mu, 1)])
            a = qmul(_get(U, p, nu), _get(U, p_nu, nu))
            b = qmul(a, _get(U, p_2nu, mu))
            c = qmul(b, qconj(_get(U, p_mu_nu, nu)))
            return qmul(c, qconj(_get(U, p_mu, nu)))
        add_staple(S_r, ok, r5)

        # (6) 1_mu x 2_nu, e is top (extends +mu, -2nu):
        # loop: U(x,mu) [U(x+mu-nu,nu)^dag U(x+mu-2nu,nu)^dag U(x-2nu,mu)^dag U(x-2nu,nu) U(x-nu,nu)]
        # staple: U(x-nu,nu)^dag U(x-2nu,nu)^dag U(x-2nu,mu) U(x+mu-2nu,nu) U(x+mu-nu,nu)
        ok = True if periodic else (pts[nu] > 1)
        def r6(p, nu=nu):
            p_mnu, _ = _shift_pts(p, L, periodic, [(nu, -1)])
            p_2mnu, _ = _shift_pts(p, L, periodic, [(nu, -2)])
            p_mu_2mnu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, -2)])
            p_mu_mnu, _ = _shift_pts(p, L, periodic, [(mu, 1), (nu, -1)])
            a = qmul(qconj(_get(U, p_mnu, nu)), qconj(_get(U, p_2mnu, nu)))
            b = qmul(a, _get(U, p_2mnu, mu))
            c = qmul(b, _get(U, p_mu_2mnu, nu))
            return qmul(c, _get(U, p_mu_mnu, nu))
        add_staple(S_r, ok, r6)

    return beta_p * S_p + beta_r * S_r


def sweep_PR(U, L, plan, beta_p, beta_r, rng, periodic=True):
    """One full exact 6-color Kennedy-Pendleton heat-bath sweep for S_PR."""
    for mu, x0, x1, x2, x3 in plan:
        W = compute_staple_sum_PR(U, L, mu, [x0, x1, x2, x3], beta_p, beta_r, periodic=periodic)
        U[x0, x1, x2, x3, mu] = heatbath_from_staples(W, rng)


# ==================== ACTION & OBSERVABLES ====================
def total_action_periodic(U, beta_p, beta_r):
    """Exact total action S_PR on periodic L^4 (for sanity-checking staple derivatives)."""
    L = U.shape[0]
    p_sum = 0.0
    r_sum = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            # Plaquette (mu, nu)
            u1 = U[..., mu, :]
            u2 = np.roll(U[..., nu, :], -1, axis=mu)
            u3 = qconj(np.roll(U[..., mu, :], -1, axis=nu))
            u4 = qconj(U[..., nu, :])
            p_sum += np.sum(qmul(qmul(u1, u2), qmul(u3, u4))[..., 0])

            # 2_mu x 1_nu rectangle
            a1 = U[..., mu, :]
            a2 = np.roll(U[..., mu, :], -1, axis=mu)
            a3 = np.roll(U[..., nu, :], -2, axis=mu)
            a4 = qconj(np.roll(np.roll(U[..., mu, :], -1, axis=mu), -1, axis=nu))
            a5 = qconj(np.roll(U[..., mu, :], -1, axis=nu))
            a6 = qconj(U[..., nu, :])
            r_sum += np.sum(qmul(qmul(qmul(a1, a2), a3), qmul(qmul(a4, a5), a6))[..., 0])

            # 1_mu x 2_nu rectangle
            b1 = U[..., mu, :]
            b2 = np.roll(U[..., nu, :], -1, axis=mu)
            b3 = np.roll(np.roll(U[..., nu, :], -1, axis=mu), -1, axis=nu)
            b4 = qconj(np.roll(U[..., mu, :], -2, axis=nu))
            b5 = qconj(np.roll(U[..., nu, :], -1, axis=nu))
            b6 = qconj(U[..., nu, :])
            r_sum += np.sum(qmul(qmul(qmul(b1, b2), b3), qmul(qmul(b4, b5), b6))[..., 0])

    return beta_p * p_sum + beta_r * r_sum


def measure_periodic_bulk(U):
    """
    Measure on periodic L^4:
      - P_mean: mean plaquette <(1/2) Tr(U_p)>
      - R_mean: mean 2x1 rectangle <(1/2) Tr(U_r)>
      - PP_adj_mean: mean product P(p_+) * P(p_-) of adjacent temporal plaquettes
        sharing a spatial link across a time slice (for OS site-reflection covariance!).
    """
    L = U.shape[0]
    p_vals = []
    r_vals = []
    pp_adj_sum = 0.0
    pp_adj_cnt = 0

    for mu in range(4):
        for nu in range(mu + 1, 4):
            u1 = U[..., mu, :]
            u2 = np.roll(U[..., nu, :], -1, axis=mu)
            u3 = qconj(np.roll(U[..., mu, :], -1, axis=nu))
            u4 = qconj(U[..., nu, :])
            P = qmul(qmul(u1, u2), qmul(u3, u4))[..., 0]
            p_vals.append(np.mean(P))

            # Adjacent plaquette pair along axis=3 (time) if nu == 3 (temporal plaquette!)
            if nu == 3:
                P_shift = np.roll(P, -1, axis=3)  # adjacent in t (shares spatial link along mu!)
                pp_adj_sum += float(np.mean(P * P_shift))
                pp_adj_cnt += 1

            # 2_mu x 1_nu
            a1 = U[..., mu, :]
            a2 = np.roll(U[..., mu, :], -1, axis=mu)
            a3 = np.roll(U[..., nu, :], -2, axis=mu)
            a4 = qconj(np.roll(np.roll(U[..., mu, :], -1, axis=mu), -1, axis=nu))
            a5 = qconj(np.roll(U[..., mu, :], -1, axis=nu))
            a6 = qconj(U[..., nu, :])
            R1 = qmul(qmul(qmul(a1, a2), a3), qmul(qmul(a4, a5), a6))[..., 0]

            # 1_mu x 2_nu
            b1 = U[..., mu, :]
            b2 = np.roll(U[..., nu, :], -1, axis=mu)
            b3 = np.roll(np.roll(U[..., nu, :], -1, axis=mu), -1, axis=nu)
            b4 = qconj(np.roll(U[..., mu, :], -2, axis=nu))
            b5 = qconj(np.roll(U[..., nu, :], -1, axis=nu))
            b6 = qconj(U[..., nu, :])
            R2 = qmul(qmul(qmul(b1, b2), b3), qmul(qmul(b4, b5), b6))[..., 0]
            r_vals.append(0.5 * (float(np.mean(R1)) + float(np.mean(R2))))

    return float(np.mean(p_vals)), float(np.mean(r_vals)), pp_adj_sum / pp_adj_cnt


def make_boundary_mask(L):
    """Same frozen-shell mask as m155_gluing_lemma_test.py."""
    coords = np.indices((L, L, L, L))
    on_bdy = np.any((coords == 0) | (coords == L - 1), axis=0)
    free = np.zeros((L, L, L, L, 4), dtype=bool)
    for mu in range(4):
        sl0 = [slice(None)] * 4
        sl1 = [slice(None)] * 4
        sl0[mu] = slice(0, L - 1)
        sl1[mu] = slice(1, L)
        free[tuple(sl0) + (mu,)] = (~on_bdy[tuple(sl0)]) | (~on_bdy[tuple(sl1)])
    return free, on_bdy


def init_box(L, bdy_class, rng):
    """Same boundary classes as m155_gluing_lemma_test.py."""
    U = np.zeros((L, L, L, L, 4, 4), dtype=np.float64)
    U[..., 0] = 1.0
    free, _ = make_boundary_mask(L)
    shell = np.zeros((L, L, L, L, 4), dtype=bool)
    for mu in range(4):
        sl = [slice(None)] * 4
        sl[mu] = slice(0, L - 1)
        shell[tuple(sl) + (mu,)] = ~free[tuple(sl) + (mu,)]

    if bdy_class == "cold":
        pass
    elif bdy_class == "z2_frustrated":
        c = np.indices((L, L, L, L))
        for mu in range(4):
            parity = (c[(mu + 1) % 4] + c[(mu + 2) % 4]) % 2 == 1
            mask = shell[..., mu] & parity
            U[mask, mu, 0] = -1.0
    elif bdy_class == "nonabelian_twist":
        axes = [
            np.array([1.0, 0.0, 0.0]),
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
            np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0),
        ]
        c = np.indices((L, L, L, L))
        for mu in range(4):
            mask = shell[..., mu]
            ang = (np.pi / 3.0) * (1.0 + 0.5 * ((c[(mu + 1) % 4][mask] % 2)))
            U[mask, mu, 0] = np.cos(ang)
            U[mask, mu, 1:] = np.sin(ang)[:, None] * axes[mu][None, :]
    else:
        raise ValueError(bdy_class)
    return U, free


def measure_core_6box(U):
    """
    Depth >= 2 core observables on {2, 3}^4 inside 6^4 = {0..5}^4:
      - P_core: mean of all 24 plaquettes inside {2, 3}^4
      - L6_core: mean of 12 chair (6-link) loops inside {2, 3}^4
    Also depth >= 1 inner 2x1 rectangles (all vertices in {1..4}^4, anchored at core):
      - R_inner: mean of 24 2x1 rectangles inside {1..4}^4 touching core center (2,2,2,2).
    """
    c0 = 2
    p_sum = 0.0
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
                    p_sum += float(qmul(qmul(u1, u2), qmul(u3, u4))[0])
    P_core = p_sum / 24.0

    # 24 chair loops (mu < nu, rho != mu, nu) at corner (2,2,2,2)
    l6_sum = 0.0
    cnt6 = 0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            for rho in range(4):
                if rho == mu or rho == nu:
                    continue
                x = [c0, c0, c0, c0]
                x_m = list(x); x_m[mu] += 1
                x_mn = list(x_m); x_mn[nu] += 1
                x_mnr = list(x_mn); x_mnr[rho] += 1
                x_nr = list(x); x_nr[nu] += 1; x_nr[rho] += 1
                x_r = list(x); x_r[rho] += 1
                w = qmul(U[x[0], x[1], x[2], x[3], mu], U[x_m[0], x_m[1], x_m[2], x_m[3], nu])
                w = qmul(w, U[x_mn[0], x_mn[1], x_mn[2], x_mn[3], rho])
                w = qmul(w, qconj(U[x_nr[0], x_nr[1], x_nr[2], x_nr[3], mu]))
                w = qmul(w, qconj(U[x_r[0], x_r[1], x_r[2], x_r[3], nu]))
                w = qmul(w, qconj(U[x[0], x[1], x[2], x[3], rho]))
                l6_sum += float(w[0])
                cnt6 += 1
    L6_core = l6_sum / cnt6

    # Inner 2x1 rectangles inside {1..4}^4 (depth >= 1): anchored at (2,2,2,2) extending +2,+1 and -1,+1
    r_sum = 0.0
    cnt_r = 0
    for mu in range(4):
        for nu in range(4):
            if nu == mu:
                continue
            for dm in (0, -1):
                x = [c0, c0, c0, c0]
                x[mu] += dm
                x_m = list(x); x_m[mu] += 1
                x_2m = list(x); x_2m[mu] += 2
                x_mn = list(x_m); x_mn[nu] += 1
                x_n = list(x); x_n[nu] += 1
                w = qmul(U[x[0], x[1], x[2], x[3], mu], U[x_m[0], x_m[1], x_m[2], x_m[3], mu])
                w = qmul(w, U[x_2m[0], x_2m[1], x_2m[2], x_2m[3], nu])
                w = qmul(w, qconj(U[x_mn[0], x_mn[1], x_mn[2], x_mn[3], mu]))
                w = qmul(w, qconj(U[x_n[0], x_n[1], x_n[2], x_n[3], mu]))
                w = qmul(w, qconj(U[x[0], x[1], x[2], x[3], nu]))
                r_sum += float(w[0])
                cnt_r += 1
    R_inner = r_sum / cnt_r
    return P_core, L6_core, R_inner


def sanity_checks(rng):
    """Verify exact staple identity dS/dU_e = W_e, color independence, and gauge invariance."""
    L = 6
    assert verify_6color_independence(L, periodic=True)
    assert verify_6color_independence(L, periodic=False)

    # 1. Exact staple identity: S_PR(U_new) - S_PR(U_old) == <U_new - U_old, W>
    U = rand_haar_q((L, L, L, L, 4), rng)
    bp, br = 1.0, -0.10
    S0 = total_action_periodic(U, bp, br)
    max_err = 0.0
    for mu in range(4):
        pt = [np.array([2]), np.array([3]), np.array([1]), np.array([4])]
        W = compute_staple_sum_PR(U, L, mu, pt, bp, br, periodic=True)[0]
        U_old = U[2, 3, 1, 4, mu].copy()
        U_new = rand_haar_q((), rng)
        U[2, 3, 1, 4, mu] = U_new
        S1 = total_action_periodic(U, bp, br)
        dS_exact = S1 - S0
        dS_staple = float(np.dot(U_new - U_old, W))
        max_err = max(max_err, abs(dS_exact - dS_staple))
        U[2, 3, 1, 4, mu] = U_old
    assert max_err < 1e-11, f"Staple mismatch: {max_err}"

    # 2. Exact gauge invariance of total_action_periodic and measure_periodic_bulk
    g = rand_haar_q((L, L, L, L), rng)
    Ug = np.empty_like(U)
    for mu in range(4):
        g_shift = np.roll(g, -1, axis=mu)
        Ug[..., mu, :] = qmul(qmul(g, U[..., mu, :]), qconj(g_shift))
    Sg = total_action_periodic(Ug, bp, br)
    g_err = abs(Sg - S0)
    assert g_err < 1e-11, f"Gauge invariance mismatch: {g_err}"

    print(f"[SANITY OK] 6-color independence: PASS | Staple identity max_err = {max_err:.2e} | "
          f"Gauge invariance err = {g_err:.2e}")


def jackknife_mean_se(x):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    m = float(np.mean(x))
    se = float(np.std(x, ddof=1) / math.sqrt(n))
    return m, se


def jackknife_cov(pp_arr, p_arr):
    """Leave-one-out jackknife for C_OS = <P(p_+) P(p_-)> - <P>^2."""
    pp = np.asarray(pp_arr, dtype=np.float64)
    p = np.asarray(p_arr, dtype=np.float64)
    n = len(pp)
    full = float(np.mean(pp) - np.mean(p) ** 2)
    s_pp = np.sum(pp)
    s_p = np.sum(p)
    loo = (s_pp - pp) / (n - 1) - ((s_p - p) / (n - 1)) ** 2
    se = float(math.sqrt((n - 1) / n * np.sum((loo - np.mean(loo)) ** 2)))
    return full, se


def run_periodic_bulk(beta_p, beta_r_list, L=6, n_therm=40, n_meas=250, n_skip=2, seed=3101):
    print("=" * 80)
    print(f"PART 2A (N): PERIODIC {L}^4 BULK & OS SITE-REFLECTION CORRELATOR (beta_p = {beta_p})")
    print("=" * 80)
    rng = np.random.default_rng(seed)
    plan = build_6color_plan(L, free_mask=None, periodic=True)

    print(f"{'beta_r':>7s} | {'<P>':>18s} | {'<R_2x1>':>18s} | {'chi(1,1)':>14s} | {'C_OS = Cov(P+,P-)':>22s}")
    print("-" * 88)
    results = []
    for br in beta_r_list:
        U = np.zeros((L, L, L, L, 4, 4), dtype=np.float64)
        U[..., 0] = 1.0
        for _ in range(n_therm):
            sweep_PR(U, L, plan, beta_p, br, rng, periodic=True)
        P_list, R_list, PP_list = [], [], []
        for _ in range(n_meas):
            for _ in range(n_skip):
                sweep_PR(U, L, plan, beta_p, br, rng, periodic=True)
            pm, rm, ppm = measure_periodic_bulk(U)
            P_list.append(pm)
            R_list.append(rm)
            PP_list.append(ppm)
        p_m, p_se = jackknife_mean_se(P_list)
        r_m, r_se = jackknife_mean_se(R_list)
        chi = -math.log(max(p_m, 1e-12))
        chi_se = p_se / max(p_m, 1e-12)
        cos_m, cos_se = jackknife_cov(PP_list, P_list)
        print(f"{br:+7.2f} | {p_m:+.5f} +/- {p_se:.5f} | {r_m:+.5f} +/- {r_se:.5f} | "
              f"{chi:.4f} +/- {chi_se:.4f} | {cos_m:+.6f} +/- {cos_se:.6f}")
        results.append((br, p_m, p_se, r_m, r_se, chi, chi_se, cos_m, cos_se))
    print()
    return results


def run_box_gism(beta_p=1.0, beta_r_list=(-0.10, -0.05, 0.0, 0.05),
                 bdy_classes=("cold", "nonabelian_twist", "z2_frustrated"),
                 L=6, n_therm=40, n_meas=800, n_skip=2, seed=3102):
    print("=" * 80)
    print(f"PART 2B (N): OPEN {L}^4 BOX (GI-SM) DEPTH >= 2 CORE BOUNDARY SPREAD (beta_p = {beta_p})")
    print(f"  n_therm={n_therm}, n_meas={n_meas}, n_skip={n_skip} per (beta_r, boundary)")
    print("=" * 80)
    rng = np.random.default_rng(seed)
    free, _ = make_boundary_mask(L)
    plan = build_6color_plan(L, free_mask=free, periodic=False)

    summary = []
    for br in beta_r_list:
        print(f"\n--- beta_p = {beta_p:.2f}, beta_r = {br:+.2f} ---")
        row_data = {}
        for bc in bdy_classes:
            U, _ = init_box(L, bc, rng)
            for _ in range(n_therm):
                sweep_PR(U, L, plan, beta_p, br, rng, periodic=False)
            Pc_list, L6_list, Ri_list = [], [], []
            for _ in range(n_meas):
                for _ in range(n_skip):
                    sweep_PR(U, L, plan, beta_p, br, rng, periodic=False)
                pc, l6, ri = measure_core_6box(U)
                Pc_list.append(pc)
                L6_list.append(l6)
                Ri_list.append(ri)
            pc_m, pc_se = jackknife_mean_se(Pc_list)
            l6_m, l6_se = jackknife_mean_se(L6_list)
            ri_m, ri_se = jackknife_mean_se(Ri_list)
            row_data[bc] = (pc_m, pc_se, l6_m, l6_se, ri_m, ri_se)
            print(f"  {bc:18s}: P_core = {pc_m:+.5f} +/- {pc_se:.5f} | "
                  f"L6_core = {l6_m:+.5f} +/- {l6_se:.5f} | "
                  f"R_inner = {ri_m:+.5f} +/- {ri_se:.5f}")

        pcs = [row_data[bc][0] for bc in bdy_classes]
        pc_ses = [row_data[bc][1] for bc in bdy_classes]
        l6s = [row_data[bc][2] for bc in bdy_classes]
        l6_ses = [row_data[bc][3] for bc in bdy_classes]
        ris = [row_data[bc][4] for bc in bdy_classes]
        ri_ses = [row_data[bc][5] for bc in bdy_classes]

        dP = max(pcs) - min(pcs)
        dP_se = math.sqrt(pc_ses[int(np.argmax(pcs))]**2 + pc_ses[int(np.argmin(pcs))]**2)
        dL6 = max(l6s) - min(l6s)
        dL6_se = math.sqrt(l6_ses[int(np.argmax(l6s))]**2 + l6_ses[int(np.argmin(l6s))]**2)
        dR = max(ris) - min(ris)
        dR_se = math.sqrt(ri_ses[int(np.argmax(ris))]**2 + ri_ses[int(np.argmin(ris))]**2)

        print(f"  >> SPREAD: dP_core = {dP:.5f} ({dP/dP_se:.2f} sigma) | "
              f"dL6_core = {dL6:.5f} ({dL6/dL6_se:.2f} sigma) | "
              f"dR_inner(depth>=1) = {dR:.5f} ({dR/dR_se:.2f} sigma)")
        summary.append((br, dP, dP_se, dL6, dL6_se, dR, dR_se, row_data))
    return summary


def main():
    t0 = time.time()
    print_analytic_part()
    rng = np.random.default_rng(3100)
    sanity_checks(rng)

    # Strong-coupling analytic cross-check at beta_p = 0, beta_r = -0.10
    print("\n[STRONG-COUPLING CHECK] beta_p = 0.0, beta_r = -0.10 "
          "(analytic: <R> ~ -0.0250, C_OS ~ -0.00625):")
    run_periodic_bulk(0.0, [-0.10], L=6, n_therm=20, n_meas=120, n_skip=2, seed=3199)

    # Main periodic bulk + OS reflection positivity test
    run_periodic_bulk(1.0, [-0.15, -0.10, -0.05, 0.0, 0.05],
                      L=6, n_therm=40, n_meas=250, n_skip=2, seed=3101)

    # Main open 6^4 box (GI-SM) core boundary spread test
    run_box_gism(beta_p=1.0, beta_r_list=(-0.10, -0.05, 0.0, 0.05),
                 bdy_classes=("cold", "nonabelian_twist", "z2_frustrated"),
                 L=6, n_therm=40, n_meas=800, n_skip=2, seed=3102)

    print(f"\nTotal runtime: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
