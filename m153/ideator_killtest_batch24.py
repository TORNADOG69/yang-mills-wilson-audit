#!/usr/bin/env python3
"""
Batch 24 — Ideator Division Quantitative Kill-Test Script.

Tests two concrete falsifiable hypotheses on the beta = 1 SU(2) fixed-coupling wall:
  Kill-Test 1: Exact SU(2) character L^p / L^2 norms and exact S^3 heat/Poisson/log-Sobolev
               hypercontractivity vs Dot's gauge-tree condition s^81 <= (p-1)^55, plus
               direct diagnosis of where the 6,871x gap in HG D13..D21 (1.368) actually lives.
  Kill-Test 2: Exact higher-spin kinetic suppression r_n(beta) / r_1(beta)^n for n = 1..8
               at beta = 1 (plaquette/transfer weight) and beta = 4 (3D conditional cap),
               plus dimension-weighted factors (n+1) and (n+1)^2, to test whether mixed13/mixed14
               are kinetically suppressed or enhanced relative to pure13/pure14.

Pure Python standard library (fractions, math, json, pathlib) — zero external dependencies.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import cos, factorial as fac, pi, sin, sqrt
from pathlib import Path
import json


# ---------------------------------------------------------------------------
# 1. Exact rational Bessel I_n(b) bounds (same clean-room series as Batch 18)
# ---------------------------------------------------------------------------
@lru_cache(None)
def bessel_I_bounds(n: int, b: F):
    """Exact lower and upper rational bounds for modified Bessel I_n(b)."""
    x = b / 2
    K = 50
    z = sum(x ** (n + 2 * k) / F(fac(k) * fac(n + k)) for k in range(K))
    u = x ** (n + 2 * K) / F(fac(K) * fac(n + K))
    assert x * x / F((K + 1) * (K + 1 + n)) < F(1, 2)
    return z, z + 2 * u


def r_n_bounds(n: int, b: F):
    """Exact [lo, hi] rational bracket for r_n(b) = I_{n+1}(b) / I_1(b)."""
    num_lo, num_hi = bessel_I_bounds(n + 1, b)
    den_lo, den_hi = bessel_I_bounds(1, b)
    return num_lo / den_hi, num_hi / den_lo


# ---------------------------------------------------------------------------
# 2. High-precision Gauss-Legendre quadrature for ||chi_{n/2}||_{L^p(SU(2))}
# ---------------------------------------------------------------------------
def gauss_legendre_nodes_weights(m: int):
    """Compute m-point Gauss-Legendre nodes and weights on [-1, 1] via Newton."""
    nodes = []
    weights = []
    half = (m + 1) // 2
    for i in range(1, half + 1):
        # Initial approximation (Tricomi)
        x = cos(pi * (i - 0.25) / (m + 0.5))
        for _ in range(30):
            p0 = 1.0
            p1 = x
            for k in range(2, m + 1):
                p2 = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
                p0, p1 = p1, p2
            dp = m * (x * p1 - p0) / (x * x - 1.0)
            dx = -p1 / dp
            x += dx
            if abs(dx) < 1e-16:
                break
        w = 2.0 / ((1.0 - x * x) * dp * dp)
        nodes.append(-x)
        weights.append(w)
        if i != m + 1 - i:
            nodes.append(x)
            weights.append(w)
    pairs = sorted(zip(nodes, weights))
    return [a for a, _ in pairs], [b for _, b in pairs]


def chi_lp_norm(n: int, p: float, gl_order: int = 48) -> float:
    """
    Compute ||chi_{n/2}||_{L^p(SU(2))} where chi_{n/2}(theta) = sin((n+1)theta)/sin(theta),
    Haar measure = (2/pi) sin^2(theta) dtheta on [0, pi].
    Splits [0, pi] at the exact zeros k*pi/(n+1) so the integrand is smooth on each panel,
    and uses u-substitution near zeros via high-order Gauss-Legendre on subpanels.
    """
    xs, ws = gauss_legendre_nodes_weights(gl_order)
    total = 0.0
    # Split each [k*pi/(n+1), (k+1)*pi/(n+1)] into 2 halves so endpoint singularities
    # sit only at panel boundaries and are well-resolved.
    n_panels = 2 * (n + 1)
    for k in range(n_panels):
        a = k * pi / n_panels
        b = (k + 1) * pi / n_panels
        mid = 0.5 * (a + b)
        rad = 0.5 * (b - a)
        for x, w in zip(xs, ws):
            th = mid + rad * x
            s = sin(th)
            if s < 1e-15:
                val = float(n + 1)
            else:
                val = abs(sin((n + 1) * th) / s)
            total += w * rad * (val ** p) * (s * s)
    return ((2.0 / pi) * total) ** (1.0 / p)


def main():
    print("=" * 84)
    print("BATCH 24 IDEATOR KILL-TEST: SU(2) HYPERCONTRACTIVITY & HIGHER-SPIN SUPPRESSION")
    print("=" * 84)

    # -----------------------------------------------------------------------
    # KILL-TEST 1: Exact SU(2) character L^p norms vs Heat / Poisson / Dot
    # -----------------------------------------------------------------------
    print("\n[KILL-TEST 1A] Exact ||chi_{n/2}||_{L^p(SU(2))} / ||chi_{n/2}||_{L^2(SU(2))}")
    print("Check quadrature accuracy (GL-48 vs GL-96) at n=1..6, p=1.1:")
    max_diff = 0.0
    for n in range(1, 7):
        v48 = chi_lp_norm(n, 1.1, 48)
        v96 = chi_lp_norm(n, 1.1, 96)
        max_diff = max(max_diff, abs(v48 - v96))
        v2 = chi_lp_norm(n, 2.0, 48)
        assert abs(v2 - 1.0) < 1e-13, f"L2 norm mismatch for n={n}: {v2}"
    print(f"  Max |GL48 - GL96| at p=1.1 across n=1..6: {max_diff:.3e}; all L^2 norms = 1.000000000000")

    p_vals = [1.1, 1.2, 1.3, 1.42, 1.5, 1.6, 1.65, 1.7, 1.8, 1.9, 2.0]
    print("\nTable 1A-1: n=1 (fundamental, j=1/2) single-link vs gauge-tree multipliers")
    print(f"{'p':>5} | {'||chi_1/2||_p':>13} | {'(p-1)^0.5 (1-lnk)':>17} | {'s^0.5 (55/81)':>13} | {'ratio chi/s^0.5':>15}")
    print("-" * 76)
    for p in p_vals:
        c1 = chi_lp_norm(1, p, 48)
        lam1 = (p - 1.0) ** 0.5
        s_dot_half = (p - 1.0) ** (55.0 / 162.0)
        print(f"{p:5.2f} | {c1:13.8f} | {lam1:17.8f} | {s_dot_half:13.8f} | {c1 / s_dot_half:15.6f}")

    print("\nTable 1A-2: Higher spin n=1..6 at representative p in {1.2, 1.5, 1.65, 1.8}")
    print("Compare: chi_n(p) = ||chi_{n/2}||_p vs Poisson (p-1)^{n/2} vs Heat (p-1)^{n(n+2)/6} vs Dot s^{n/2}")
    for p in [1.2, 1.5, 1.65, 1.8]:
        print(f"\n  p = {p:.2f} (p-1 = {p-1:.2f}, Dot s = (p-1)^(55/81) = {(p-1)**(55/81):.6f}):")
        print(f"  {'n':>2} | {'||chi_{n/2}||_p':>15} | {'Poisson (p-1)^(n/2)':>19} | {'Heat (p-1)^(n(n+2)/6)':>21} | {'Dot s^(n/2)':>12} | {'chi / Dot':>10}")
        for n in range(1, 7):
            cn = chi_lp_norm(n, p, 48)
            pois = (p - 1.0) ** (0.5 * n)
            heat = (p - 1.0) ** (n * (n + 2) / 6.0)
            dot_s = (p - 1.0) ** ((55.0 / 81.0) * 0.5 * n)
            print(f"  {n:2d} | {cn:15.8f} | {pois:19.8f} | {heat:21.8f} | {dot_s:12.8f} | {cn / dot_s:10.4f}")

    # -----------------------------------------------------------------------
    # KILL-TEST 1B: Local-linearization obstruction check on f = 1 + eps * chi_{1/2}
    # -----------------------------------------------------------------------
    print("\n[KILL-TEST 1B] Universal Local-Linearization Obstruction on SU(2)")
    print("For f_eps = 1 + eps * chi_{1/2}, any unital L^p -> L^2 contraction T (T1=1, T chi = lam*chi)")
    print("must satisfy lam^2 <= (||1 + eps*chi||_p^2 - 1) / eps^2 -> (p - 1) as eps -> 0:")
    xs, ws = gauss_legendre_nodes_weights(64)
    for p in [1.2, 1.5, 1.65, 1.8]:
        eps = 1e-4
        # Integrate |1 + eps * 2 cos(theta)|^p * (2/pi) sin^2(theta) on [0, pi]
        tot = 0.0
        for x, w in zip(xs, ws):
            th = 0.5 * pi * (x + 1.0)
            val = abs(1.0 + eps * 2.0 * cos(th)) ** p
            tot += w * (0.5 * pi) * val * (sin(th) ** 2)
        lp_sq = ((2.0 / pi) * tot) ** (2.0 / p)
        lam_sq_max = (lp_sq - 1.0) / (eps * eps)
        print(f"  p={p:.2f}: exact (||1+eps*chi||_p^2 - 1)/eps^2 = {lam_sq_max:.10f}  vs  p-1 = {p-1:.10f}")

    # -----------------------------------------------------------------------
    # KILL-TEST 1C: Diagnose the 6,871x gap in HG D13..D21 (1.368) directly!
    # -----------------------------------------------------------------------
    print("\n[KILL-TEST 1C] Direct Decomposition of Dot's HG D13..D21 Bound (1.36809)")
    root = Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")
    far_path = root / "r7-dec25-0615-root" / "far-tail-independent-output.txt"
    hg_dir_path = root / "r7-dec25-0815-root" / "HG-direct-grid.json"
    hg_grid_path = root / "r7-dec25-0815-root" / "HG-grid.json"

    if far_path.exists() and hg_dir_path.exists():
        j = json.loads(far_path.read_text().splitlines()[-1])
        G = j["strata"]
        r1 = float(r_n_bounds(1, F(1))[1])
        params = [
            (1.42, 0.5545, 3500.0),
            (1.6, 0.7069, 157835.0),
            (1.7, 0.7849, 1215745.0),
            (2.0, 1.0, 3490246064.539),
        ]
        for p_s, s_s, a_s in json.loads(hg_grid_path.read_text()):
            params.append((float(F(p_s)), float(F(s_s)), float(F(a_s))))
        for p_s, s_s, a_s in json.loads(hg_dir_path.read_text()):
            params.append((float(F(p_s)), float(F(s_s)), float(F(a_s))))

        print(f"  Total HG G[M][q][d] state counts at d=12..16 (summed over M=0..3, q=0..7):")
        for d in [12, 13, 14, 15, 16, 21, 22]:
            tot_q1 = sum(G[M][1][d] for M in range(4))
            tot_q7 = G[0][7][d]
            tot_all = sum(
                G[M][q][d] * (1 if M == 0 else (3 - q.bit_count()) * [1, 3, 3, 1][M])
                for q in range(8)
                for M in (range(1) if q == 7 else range(4))
            )
            # Note: G[M][q][d] is already summed or per-orbit; in d13 script HG uses G[M][q][d] directly without mult!
            tot_hg_raw = sum(G[M][q][d] for q in range(8) for M in (range(1) if q == 7 else range(4)))
            # Evaluate best HG (p, s, a) for degree d alone
            best_hg = min(a * (r1 * r1 / s) ** d * tot_hg_raw for p, s, a in params)
            best_p, best_s, best_a = min(params, key=lambda t: t[2] * (r1 * r1 / t[1]) ** d)
            # Compare against naive Haar L2 (s=1, a=1, i.e., sum G * r^{2d})
            haar_l2 = tot_hg_raw * (r1 ** (2 * d))
            # Compare against hypothetical upper bound if s were lifted to ||chi_{1/2}||_p^{2 * 55/81}
            hyp_best = min(
                a * (r1 * r1 / (chi_lp_norm(1, p, 48) ** (2.0 * 55.0 / 81.0))) ** d * tot_hg_raw
                for p, s, a in params if p < 2.0
            )
            print(
                f"  d={d:2d}: G_tot={tot_hg_raw:13d} (q=1:{tot_q1:11d}, q=7:{tot_q7:10d}) | "
                f"Haar(r^2d*G)={haar_l2:.4e} | HG={best_hg:.4e} (p={best_p:.2f}, a={best_a:.1f}, s={best_s:.4f}) | "
                f"HG/Haar={best_hg/haar_l2:7.1f}x | HypChi={hyp_best:.4e}"
            )
        # Compare G[q=1][13] vs Batch 17 pure13 rank!
        g_q1_13 = sum(G[M][1][13] for M in range(4))
        g_q7_13 = G[0][7][13]
        pure13_q1_rank = 1972512 + 7250580  # from Batch 17
        pure13_q7_rank = 2349000 + 6492555  # from Batch 17
        print(f"\n  [CRITICAL RATIO at d=13]:")
        print(f"    q=1 (per charge): G_HG(d=13) = {g_q1_13:,} vs pure13_rank = {pure13_q1_rank:,}  (ratio = {g_q1_13/pure13_q1_rank:.3f}x)")
        print(f"    q=7:              G_HG(d=13) = {g_q7_13:,} vs pure13_rank = {pure13_q7_rank:,}  (ratio = {g_q7_13/pure13_q7_rank:.3f}x)")
        print(f"    Batch 17 pure13 self = 9.603e-5 vs Haar(pure13_rank * r^26) = {(3*pure13_q1_rank + pure13_q7_rank)*(r1**26):.4e}")
    else:
        print("  (Upstream far-tail-independent-output.txt not found; skipping 1C)")

    # -----------------------------------------------------------------------
    # KILL-TEST 2: Exact Higher-Spin Kinetic Suppression r_n(beta) vs r_1(beta)^n
    # -----------------------------------------------------------------------
    print("\n" + "=" * 84)
    print("[KILL-TEST 2] Exact Higher-Spin Kinetic Suppression r_n(beta) vs r_1(beta)^n")
    print("=" * 84)

    for beta_int, label in [(1, "beta = 1 (plaquette / temporal transfer weight)"),
                            (4, "beta = 4 (3D single-link conditional staple cap)")]:
        b = F(beta_int)
        r1_lo, r1_hi = r_n_bounds(1, b)
        r1_mid = 0.5 * (float(r1_lo) + float(r1_hi))
        print(f"\n--- {label}: r_1({beta_int}) = {r1_mid:.12f} ---")
        print(
            f"{'n':>2} | {'j=n/2':>5} | {'d=n+1':>5} | {'r_n(b)':>14} | {'r_1(b)^n':>14} | "
            f"{'r_n/r_1^n':>10} | {'(r_n/r_1^n)^2':>13} | {'(n+1)*r_n/r_1^n':>15} | {'((n+1)*r_n/r_1^n)^2':>19}"
        )
        print("-" * 116)
        for n in range(1, 9):
            rn_lo, rn_hi = r_n_bounds(n, b)
            assert float(rn_hi - rn_lo) < 1e-30
            rn = float(rn_hi)
            r1n = r1_mid ** n
            rat = rn / r1n
            rat2 = rat * rat
            drat = (n + 1) * rat
            drat2 = drat * drat
            print(
                f"{n:2d} | {n/2:5.1f} | {n+1:5d} | {rn:14.10f} | {r1n:14.10f} | "
                f"{rat:10.6f} | {rat2:13.6f} | {drat:15.6f} | {drat2:19.6f}"
            )

    # Check exact spin-weighted 1D/3D transfer-matrix suppression for mixed13 vs pure13
    r1_b1 = float(r_n_bounds(1, F(1))[1])
    r2_b1 = float(r_n_bounds(2, F(1))[1])
    r3_b1 = float(r_n_bounds(3, F(1))[1])
    r4_b1 = float(r_n_bounds(4, F(1))[1])
    print("\n[KILL-TEST 2B] Concrete Edge-Replacement Factors at beta = 1:")
    print(f"  Replacing 2 fundamental edges (n=1,1) by 1 adjoint edge (n=2):")
    print(f"    Amplitude ratio r_2(1) / r_1(1)^2     = {r2_b1 / r1_b1**2:.6f}  (SUPPRESSED by {r1_b1**2 / r2_b1:.3f}x)")
    print(f"    L^2 energy ratio (r_2 / r_1^2)^2      = {(r2_b1 / r1_b1**2)**2:.6f}  (SUPPRESSED by {(r1_b1**2 / r2_b1)**2:.3f}x)")
    print(f"    With adjoint dim factor d_2 = 3:      = {3 * r2_b1 / r1_b1**2:.6f}  (amplitude), {(3 * r2_b1 / r1_b1**2)**2:.6f} (L^2)")
    print(f"  Replacing 3 fundamental edges (n=1,1,1) by 1 spin-3/2 edge (n=3):")
    print(f"    Amplitude ratio r_3(1) / r_1(1)^3     = {r3_b1 / r1_b1**3:.6f}  (SUPPRESSED by {r1_b1**3 / r3_b1:.3f}x)")
    print(f"    L^2 energy ratio (r_3 / r_1^3)^2      = {(r3_b1 / r1_b1**3)**2:.6f}  (SUPPRESSED by {(r1_b1**3 / r3_b1)**2:.3f}x)")
    print(f"  Replacing 4 fundamental edges by 1 spin-2 edge (n=4):")
    print(f"    Amplitude ratio r_4(1) / r_1(1)^4     = {r4_b1 / r1_b1**4:.6f}  (SUPPRESSED by {r1_b1**4 / r4_b1:.3f}x)")
    print(f"    L^2 energy ratio (r_4 / r_1^4)^2      = {(r4_b1 / r1_b1**4)**2:.6f}  (SUPPRESSED by {(r1_b1**4 / r4_b1)**2:.3f}x)")


if __name__ == "__main__":
    main()
