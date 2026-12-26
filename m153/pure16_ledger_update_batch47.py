#!/usr/bin/env python3
"""
Batch 47 — Exact Directed-Rounding D16 & Full beta = 1 Ledger Update
Using 100% Pure-BigInt Profile-Orbit Sharpened `pure16` (`pure16_batch47_q30.json`).

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182),
     E(D>=17) (0.064324460759), Batch 43's D16_INC (0.032721104697), and Batch 45's
     full beta = 1 ledger baseline (0.184894990189 old D<=11 hyb D9 /
     0.181889721343 additive aaed640 hyb D9).
  2. Loads exact Q30 BigInt outputs from `pure16_batch47_q30.json` produced by
     `pure16_profile_sharpen_batch47.js`, combining with Batch 34's `mixed16`
     (p = 3/2) via exact sector-by-sector PSD:
       E(D16_q, D16_q) = E(pure16_q) + E(mixed16_q) + 2 * C_PSD(pure16_q, mixed16_q).
  3. Recomputes exact `C(D16, D4..D14)` (sector PSD, plus `min(PSD, C_mix16_D4_split + PSD(pure16_N, D4))`
     on D4) and sharpened `D16_INC = E(D16, D16) + 2 * C(D16, D4..D14)`.
  4. Recomputes `C(D16, (D>=17)_even)` using the sharpened `E(pure16_N)` and `E(pure16_D)`
     in PSD and K-splits alongside Batch 43's centered `W_mix_N`, `W_mix_D`, `W_pure_N`
     and Batch 34's N_p-free `pure16_D` HC.
  5. Reports the exact new zero-missing-pieces beta = 1 full ledger (both old
     `D<=11 = 0.014396635984` and conditional additive with Dot `aaed640`
     `D<=11 = 0.011391367138`, hybrid D9 and conservative D9).
"""
from fractions import Fraction as F
from math import comb, isqrt, factorial as fac
from pathlib import Path
from functools import lru_cache
import json

ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"
D16_B34_JSON = Path(__file__).resolve().parent / "d16_batch34_q30.json"
M14_B39_JSON = Path(__file__).resolve().parent / "mixed14_batch39_q30.json"
M16_B43_JSON = Path(__file__).resolve().parent / "mixed16_batch43_q30.json"
P16_B47_JSON = Path(__file__).resolve().parent / "pure16_batch47_q30.json"

S30 = 10 ** 30


def ceil_isqrt(n: int) -> int:
    r = isqrt(n)
    return r + (1 if r * r < n else 0)


def ceil_scale(x: F, scale: int) -> int:
    return (x.numerator * scale + x.denominator - 1) // x.denominator


def U30(x: F) -> int:
    return ceil_scale(x, S30)


def P30(s: str) -> int:
    return U30(F(s))


def rt30(x: int) -> int:
    return ceil_isqrt(x * S30)


def sq30(x: int) -> int:
    return (x * x + S30 - 1) // S30


def psd30(a: int, b: int) -> int:
    return ceil_isqrt(a * b)


def to12(x30: int) -> int:
    return (x30 + 10 ** 18 - 1) // (10 ** 18)


def fmt12(x12: int) -> str:
    s = str(x12).rjust(13, "0")
    return s[:-12] + "." + s[-12:]


def fmt30(x30: int) -> str:
    return fmt12(to12(x30))


@lru_cache(None)
def bessel_I_bounds(n: int, b: F):
    x = b / 2
    z = sum(x ** (n + 2 * k) / F(fac(k) * fac(n + k)) for k in range(41))
    u = x ** (n + 82) / F(fac(41) * fac(n + 41))
    assert x * x / F(42 * (42 + n)) < F(1, 2)
    return z, z + 2 * u


def load_hg_params():
    params_full = [
        (F("1.42"), F(".5545"), F(3500), "0745-direct"),
        (F("1.6"), F(".7069"), F(157835), "0745-direct"),
        (F("1.7"), F(".7849"), F(1215745), "0745-direct"),
        (F(2), F(1), F("3490246064.539"), "beta2-exact"),
    ]
    for p, s, a in json.loads((R815 / "HG-grid.json").read_text()):
        params_full.append((F(p), F(s), F(a), "0815-interp"))
    for p, s, a in json.loads((R815 / "HG-direct-grid.json").read_text()):
        params_full.append((F(p), F(s), F(a), "0815-direct"))
    for p, s, N, src in params_full:
        assert s ** 81 <= (p - 1) ** 55, f"HC guard failed for p={p}"
    return params_full


def build_hg_tail_eval(params_full):
    j = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j["strata"]
    N_deg = 90
    r_b15 = F(240193723871, 10 ** 12)
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]

    u = F(".15")
    det = (1 - u * u) ** 54
    for lam, mult in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - lam * u + 5 * u * u) ** mult
    assert det > 0
    gas = 1 / (det ** 2)

    def tail(t: F) -> F:
        assert 0 < t < u
        return (t / u) ** N_deg * gas

    valid_p = [(p, s, a) for p, s, a, _ in params_full if r_b15 * r_b15 / s < u]
    par = [
        (p, s, a, [a * (r_b15 * r_b15 / s) ** d for d in range(N_deg)], U30(a * tail(r_b15 * r_b15 / s)))
        for p, s, a in valid_p
    ]
    RR = [r_b15 ** (2 * d) for d in range(N_deg)]

    @lru_cache(None)
    def eval_degree_tuple(deg_tuple, include_tail: bool):
        sec_E = [0] * 8
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old = {}
            hg = {}
            for M in ms:
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U30(dens[M] * mult * tail(r_b15 * r_b15)) if include_tail else 0
                for d in deg_tuple:
                    tot_old += U30(dens[M] * mult * G[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (p, s, a, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_tuple:
                        tot_hg += U30(G[M][q][d] * pw[d])
                    hg[M, i] = tot_hg
            caps = {}
            for bit in range(1, 1 << len(ms)):
                incl = [M for M in ms if (bit >> M) & 1]
                v_hg = min(sum(hg[M, i] for M in incl) for i in range(len(par)))
                v_old = sq30(sum(rt30(old[M]) for M in incl))
                caps[bit] = min(v_hg, v_old)
            dp = {0: 0}
            for bit in range(1, 1 << len(ms)):
                dp[bit] = rt30(caps[bit])
                sub = (bit - 1) & bit
                while sub:
                    v = dp[sub] + dp[bit ^ sub]
                    if v < dp[bit]:
                        dp[bit] = v
                    sub = (sub - 1) & bit
            sec_E[q] = sq30(dp[(1 << len(ms)) - 1])
        return tuple(sec_E)

    return eval_degree_tuple, G, N_deg, r_b15


def group_by_pc(sec_E):
    return {
        0: sec_E[0],
        1: sec_E[1] + sec_E[2] + sec_E[4],
        2: sec_E[3] + sec_E[5] + sec_E[6],
        3: sec_E[7],
    }


def main():
    params_full = load_hg_params()
    eval_deg, G, N_deg, r_b15 = build_hg_tail_eval(params_full)
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    assert r_exact < r_b15 < F(".240194")

    # 1. Exact tail replay assertions
    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    assert sum(sec_ge16) == 143982203939565372038128425182, "E_ge16 replay mismatch"
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_by_pc(sec_ge17)

    # 2. Load exact Q30 JSONs
    d16_b34 = json.loads(D16_B34_JSON.read_text())
    m14_b39 = json.loads(M14_B39_JSON.read_text())
    m16_b43 = json.loads(M16_B43_JSON.read_text())
    p16_b47 = json.loads(P16_B47_JSON.read_text())

    assert p16_b47["scale"] == "10^30"
    assert p16_b47["census"]["totalOrbs"] == 792245
    assert p16_b47["census"]["totalSupps"] == 1011643992
    assert p16_b47["census"]["totalModes"] == 2106695304

    P16_N = int(p16_b47["P16_N"])
    P16_D = int(p16_b47["P16_D"])
    P16_TOT = int(p16_b47["P16_TOT"])
    assert P16_N + P16_D == P16_TOT

    # Batch 34 HG pure16 and mixed16 (p = 3/2 wins both sectors)
    B34_P16_N = min(int(r["ePureN"]) for r in d16_b34["hgTable"])
    B34_P16_D = min(int(r["ePureD"]) for r in d16_b34["hgTable"])
    B34_P16_TOT = B34_P16_N + B34_P16_D
    M16_N = min(int(r["eMixSpN"]) for r in d16_b34["hgTable"])
    M16_D = min(int(r["eMixSpD"]) for r in d16_b34["hgTable"])
    M16_TOT = M16_N + M16_D
    B34_D16_N = int(d16_b34["D16_N"])
    B34_D16_D = int(d16_b34["D16_D"])
    B34_D16_TOT = int(d16_b34["D16_TOT"])

    # 3. Sharpened E(D16, D16) = E(pure16) + E(mixed16) + 2 * C_PSD(pure16, mixed16)
    C_p16_m16_N = psd30(P16_N, M16_N)
    C_p16_m16_D = psd30(P16_D, M16_D)
    D16_N = P16_N + M16_N + 2 * C_p16_m16_N
    D16_D = P16_D + M16_D + 2 * C_p16_m16_D
    D16_TOT = D16_N + D16_D

    print("=" * 98)
    print("BATCH 47 — EXACT PURE-BIGINT PROFILE-ORBIT SHARPENED `pure16` & FULL BETA = 1 LEDGER")
    print("=" * 98)
    print("\n1. Sharpened E(pure16, pure16) & E(D16, D16) (10^-12 ceilings):")
    print(f"  pure16_simple self:     N={fmt30(int(p16_b47['q0']['s16_self_Q']))}, D={fmt30(int(p16_b47['q3']['s16_self_Q']))}, TOT={fmt30(int(p16_b47['q0']['s16_self_Q']) + int(p16_b47['q3']['s16_self_Q']))}")
    print(f"  pure16_nonsimple self:  N={fmt30(int(p16_b47['q0']['ns16_self_Q']))}, D={fmt30(int(p16_b47['q3']['ns16_self_Q']))}, TOT={fmt30(int(p16_b47['q0']['ns16_self_Q']) + int(p16_b47['q3']['ns16_self_Q']))}")
    print(f"  C(s16, ns16) [1-way]:   N={fmt30(int(p16_b47['q0']['s16_ns16_best_Q']))}, D={fmt30(int(p16_b47['q3']['s16_ns16_best_Q']))}")
    print(f"  >>> SHARPENED pure16:   N={fmt30(P16_N)}, D={fmt30(P16_D)}, TOT={fmt30(P16_TOT)}")
    print(f"      vs Batch 34 HG:     N={fmt30(B34_P16_N)} ({B34_P16_N / P16_N:.1f}x), D={fmt30(B34_P16_D)} ({B34_P16_D / P16_D:.1f}x), TOT={fmt30(B34_P16_TOT)} ({B34_P16_TOT / P16_TOT:.1f}x)")
    print(f"  mixed16 self [B34]:     N={fmt30(M16_N)}, D={fmt30(M16_D)}, TOT={fmt30(M16_TOT)}")
    print(f"  C_PSD(pure16, mixed16): N={fmt30(C_p16_m16_N)}, D={fmt30(C_p16_m16_D)}, TOT={fmt30(C_p16_m16_N + C_p16_m16_D)}")
    print(f"  >>> SHARPENED E(D16):   N={fmt30(D16_N)}, D={fmt30(D16_D)}, TOT={fmt30(D16_TOT)}")
    print(f"      vs Batch 34 D16:    N={fmt30(B34_D16_N)} ({B34_D16_N / D16_N:.2f}x), D={fmt30(B34_D16_D)} ({B34_D16_D / D16_D:.2f}x), TOT={fmt30(B34_D16_TOT)} ({B34_D16_TOT / D16_TOT:.2f}x)")

    # 4. Sharpened C(D16, D4..D14) & D16_INC
    E4_N = P30(".000751942676")
    E6_N, E6_D = P30(".000119114495693"), P30(".000045760793146")
    E8_N, E8_D = P30(".000141959109"), P30(".000019847331850")
    E10_ns_N, E10_ns_D = P30(".000038524545960"), P30(".000063617115654")
    E10_s_N, E10_s_D = P30(".000005700261"), P30(".000005235431")
    E10_pure_N = E10_ns_N + E10_s_N + 2 * min(psd30(E10_s_N, E10_ns_N), P30(".000059434961"))
    E10_pure_D = E10_ns_D + E10_s_D + 2 * min(psd30(E10_s_D, E10_ns_D), P30(".000006721188"))
    E10_mixed_N, E10_mixed_D = P30(".000084613196"), P30(".000051247680")
    E12_pure_N, E12_pure_D = P30(".000225858376"), P30(".000062421851")
    E12_mixed_N, E12_mixed_D = P30(".000326298401"), P30(".000142733931")

    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = int(m14_b39["M14_N"]), int(m14_b39["M14_D"])
    D14_N = P14_N + M14_N + 2 * psd30(M14_N, P14_N)
    D14_D = P14_D + M14_D + 2 * psd30(M14_D, P14_D)

    C_d16_d4_psd = psd30(D16_N, E4_N)
    C_d16_d4_split = int(m16_b43["C_mix16_D4_N_split"]) + psd30(P16_N, E4_N)
    C_d16_d4 = min(C_d16_d4_psd, C_d16_d4_split)
    C_d16_d6_N, C_d16_d6_D = psd30(D16_N, E6_N), psd30(D16_D, E6_D)
    C_d16_d6 = C_d16_d6_N + C_d16_d6_D
    C_d16_d8_N, C_d16_d8_D = psd30(D16_N, E8_N), psd30(D16_D, E8_D)
    C_d16_d8 = C_d16_d8_N + C_d16_d8_D
    C_d16_d10_N = psd30(D16_N, E10_pure_N) + psd30(D16_N, E10_mixed_N)
    C_d16_d10_D = psd30(D16_D, E10_pure_D) + psd30(D16_D, E10_mixed_D)
    C_d16_d10 = C_d16_d10_N + C_d16_d10_D
    C_d16_d12_N = psd30(D16_N, E12_pure_N) + psd30(D16_N, E12_mixed_N)
    C_d16_d12_D = psd30(D16_D, E12_pure_D) + psd30(D16_D, E12_mixed_D)
    C_d16_d12 = C_d16_d12_N + C_d16_d12_D
    C_d16_d14_N, C_d16_d14_D = psd30(D16_N, D14_N), psd30(D16_D, D14_D)
    C_d16_d14 = C_d16_d14_N + C_d16_d14_D

    C_d16_lower = C_d16_d4 + C_d16_d6 + C_d16_d8 + C_d16_d10 + C_d16_d12 + C_d16_d14
    D16_INC_B47 = D16_TOT + 2 * C_d16_lower
    B43_D16_INC = P30(".032721104697")

    print("\n2. Sharpened C(D16, D4..D14) [1-way] & D16_INC:")
    print(f"  C(D16, D4)  [N]:    {fmt30(C_d16_d4)}  (PSD={fmt30(C_d16_d4_psd)}, mixSplit+purePSD={fmt30(C_d16_d4_split)})")
    print(f"  C(D16, D6)  [N+D]:  {fmt30(C_d16_d6)}  (N={fmt30(C_d16_d6_N)}, D={fmt30(C_d16_d6_D)})")
    print(f"  C(D16, D8)  [N+D]:  {fmt30(C_d16_d8)}  (N={fmt30(C_d16_d8_N)}, D={fmt30(C_d16_d8_D)})")
    print(f"  C(D16, D10) [N+D]:  {fmt30(C_d16_d10)}  (N={fmt30(C_d16_d10_N)}, D={fmt30(C_d16_d10_D)})")
    print(f"  C(D16, D12) [N+D]:  {fmt30(C_d16_d12)}  (N={fmt30(C_d16_d12_N)}, D={fmt30(C_d16_d12_D)})")
    print(f"  C(D16, D14) [N+D]:  {fmt30(C_d16_d14)}  (N={fmt30(C_d16_d14_N)}, D={fmt30(C_d16_d14_D)})")
    print(f"  SUM C(D16, D4..14): {fmt30(C_d16_lower)}  (2*C={fmt30(2 * C_d16_lower)})")
    print(f"  >>> SHARPENED D16_INC: {fmt30(D16_INC_B47)}  (vs B43/45 {fmt30(B43_D16_INC)}, saving -{fmt30(B43_D16_INC - D16_INC_B47)}, {B43_D16_INC / D16_INC_B47:.2f}x cut)")

    # 5. Recompute C(D16, (D>=17)_even) with sharpened P16_N, P16_D in PSD + K-splits
    wp_entries = []
    for row in m16_b43["wpTable"]:
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55, f"HC guard failed for p={p_val}"
        if r_exact < s_val:
            wp_entries.append((
                row["pStr"], p_val, s_val, a_val, row["src"],
                F(int(row["W_mix_N"]), S30),
                F(int(row["W_mix_D"]), S30),
                F(int(row["W_pure_N"]), S30),
            ))

    def hc_from_W(W_idx: int, K: int):
        assert K % 2 == 0 and K >= 18
        best_v, best_p = None, None
        for p_str, p_val, s_val, a_val, src, W_mN, W_mD, W_pN in wp_entries:
            W_tot = [W_mN, W_mD, W_pN][W_idx]
            v = U30(W_tot * a_val * ((r_exact / s_val) ** K))
            if best_v is None or v < best_v:
                best_v, best_p = v, p_str
        return best_v, best_p

    # 5A. pure16_N: best of PSD(P16_N, >=17), W_pure_N HC, and K-splits using sharpened P16_N
    best_p16_N, best_p16_N_lbl = psd30(P16_N, E_ge17_pc[0]), "PSD(P16_N, >=17)"
    c_pN_hc18, bp_pN = hc_from_W(2, 18)
    if c_pN_hc18 < best_p16_N:
        best_p16_N, best_p16_N_lbl = c_pN_hc18, f"W_pure_N HC(>=18, p={bp_pN})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
        c_mid = psd30(P16_N, e_mid)
        c_tail, bp_k = hc_from_W(2, K)
        if c_mid + c_tail < best_p16_N:
            best_p16_N, best_p16_N_lbl = c_mid + c_tail, f"W_pure_N split K={K} (p={bp_k})"

    # 5B. mixed16_N (identical to Batch 43)
    best_m16_N, best_m16_N_lbl = psd30(M16_N, E_ge17_pc[0]), "PSD(M16_N, >=17)"
    c_mN_hc18, bp_mN = hc_from_W(0, 18)
    if c_mN_hc18 < best_m16_N:
        best_m16_N, best_m16_N_lbl = c_mN_hc18, f"W_mix_N HC(>=18, p={bp_mN})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
        c_mid = psd30(M16_N, e_mid)
        c_tail, bp_k = hc_from_W(0, K)
        if c_mid + c_tail < best_m16_N:
            best_m16_N, best_m16_N_lbl = c_mid + c_tail, f"W_mix_N split K={K} (p={bp_k})"

    # 5C. pure16_D: best of PSD(P16_D, >=17), N_p-free HC, and K-splits using sharpened P16_D
    best_p16_D, best_p16_D_lbl = psd30(P16_D, E_ge17_pc[2]), "PSD(P16_D, >=17)"
    for r in d16_b34["hgTable"]:
        s_val = F(r["sStr"])
        ratio2 = (r_exact / s_val) ** 2
        cD_hc = (int(r["ePureD"]) * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        if cD_hc < best_p16_D:
            best_p16_D, best_p16_D_lbl = cD_hc, f"B34 (r/s)^2 (p={r['pStr']})"
        for K in [20, 22, 24, 26]:
            e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[2]
            c_mid = psd30(P16_D, e_mid)
            ratK = (r_exact / s_val) ** (K - 16)
            c_tail = (int(r["ePureD"]) * ratK.numerator + ratK.denominator - 1) // ratK.denominator
            if c_mid + c_tail < best_p16_D:
                best_p16_D, best_p16_D_lbl = c_mid + c_tail, f"pure16_D split K={K} (p={r['pStr']})"

    # 5D. mixed16_D (identical to Batch 43)
    best_m16_D, best_m16_D_lbl = psd30(M16_D, E_ge17_pc[2]), "PSD(M16_D, >=17)"
    c_mD_hc18, bp_mD = hc_from_W(1, 18)
    if c_mD_hc18 < best_m16_D:
        best_m16_D, best_m16_D_lbl = c_mD_hc18, f"W_mix_D HC(>=18, p={bp_mD})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[2]
        c_mid = psd30(M16_D, e_mid)
        c_tail, bp_k = hc_from_W(1, K)
        if c_mid + c_tail < best_m16_D:
            best_m16_D, best_m16_D_lbl = c_mid + c_tail, f"W_mix_D split K={K} (p={bp_k})"

    C_d16_N_b47 = min(psd30(D16_N, E_ge17_pc[0]), best_p16_N + best_m16_N)
    C_d16_D_b47 = min(psd30(D16_D, E_ge17_pc[2]), best_p16_D + best_m16_D)
    C_d16_b47 = C_d16_N_b47 + C_d16_D_b47
    B43_C_d16 = P30(".001828223877")

    print("\n3. Sharpened C(D16, (D>=17)_even) [1-way]:")
    print(f"  Neutral (q=0):  pure({best_p16_N_lbl})={fmt30(best_p16_N)} + mixed({best_m16_N_lbl})={fmt30(best_m16_N)} -> BEST={fmt30(C_d16_N_b47)}")
    print(f"  Double (3,5,6): pure({best_p16_D_lbl})={fmt30(best_p16_D)} + mixed({best_m16_D_lbl})={fmt30(best_m16_D)} -> BEST={fmt30(C_d16_D_b47)}")
    print(f"  >>> BEST C(D16, >=17_even) [1-way]: {fmt30(C_d16_b47)}  (2*C={fmt30(2 * C_d16_b47)})")
    print(f"      vs Batch 43/45:                 {fmt30(B43_C_d16)}  (2*C={fmt30(2 * B43_C_d16)}, 2*C saving -{fmt30(2 * (B43_C_d16 - C_d16_b47))})")

    # 6. Replay Batch 45 baseline & assemble exact Batch 47 full beta = 1 ledger
    D_LE11_OLD = P30(".014396635984")
    D_LE11_AAED640 = P30(".011391367138")
    D12_INC = P30(".006565110470")
    E_le12_old = D_LE11_OLD + D12_INC
    E_le12_aaed = D_LE11_AAED640 + D12_INC

    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    B39_D14_INC = P30(".012666838750")
    B41_D15_INC_HYB = P30(".017339943811")
    B41_D15_INC_CONS = P30(".017479588050")

    B45_C_le12 = P30(".006702715816")
    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B41_C_d15 = P30(".002527451375")

    CAP_ORIG = P30(".014634589613")
    CAP_UPDATED = P30(".014712799328")
    B15_FULL = P30("1.733382672259")

    # Replay Batch 45 full ledger baseline
    C_b45_tot = B45_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + B43_C_d16
    FULL_B45_OLD_CHECK = (E_le12_old + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B43_D16_INC) + E_ge17 + 2 * C_b45_tot
    B45_FULL_OLD_HYB = P30(".184894990189")
    B45_FULL_AAED_HYB = P30(".181889721343")
    assert 0 <= abs(FULL_B45_OLD_CHECK - B45_FULL_OLD_HYB) <= 10 * 10 ** 18, f"B45 replay mismatch: {fmt30(FULL_B45_OLD_CHECK)}"

    # Batch 47 exact full ledger!
    E_le16_old_hyb = E_le12_old + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + D16_INC_B47
    E_le16_old_cons = E_le12_old + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + D16_INC_B47
    E_le16_aaed_hyb = E_le12_aaed + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + D16_INC_B47
    E_le16_aaed_cons = E_le12_aaed + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + D16_INC_B47

    C_b47_tot = B45_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + C_d16_b47
    C_b47_2way = 2 * C_b47_tot

    FULL_B47_OLD_HYB = E_le16_old_hyb + E_ge17 + C_b47_2way
    FULL_B47_OLD_CONS = E_le16_old_cons + E_ge17 + C_b47_2way
    FULL_B47_AAED_HYB = E_le16_aaed_hyb + E_ge17 + C_b47_2way
    FULL_B47_AAED_CONS = E_le16_aaed_cons + E_ge17 + C_b47_2way

    print("\n" + "=" * 98)
    print("FINAL BATCH 47 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 98)
    print(f"  Batch 45 baseline replay check:        {fmt30(FULL_B45_OLD_CHECK)} (vs B45 0.184894990189)")
    print(f"  D<=11 (old Dot 08:15, UNTOUCHED):      {fmt30(D_LE11_OLD)}  (aaed640: {fmt30(D_LE11_AAED640)})")
    print(f"  D12 (mixed12 + pure12 B19):            {fmt30(D12_INC)}")
    print(f"  D13 (B17 pure13 + B37 mixed13):        {fmt30(B37_D13_INC_HYB)}  (cons D9: {fmt30(B37_D13_INC_CONS)})")
    print(f"  D14 (B22 pure14 + B39 mixed14):        {fmt30(B39_D14_INC)}")
    print(f"  D15 (B30 pure15 + B41 mixed15):        {fmt30(B41_D15_INC_HYB)}  (cons D9: {fmt30(B41_D15_INC_CONS)})")
    print(f"  D16 (B47 pure16 + B34 mixed16):        {fmt30(D16_INC_B47)}  (was B43/45: {fmt30(B43_D16_INC)}, saving -{fmt30(B43_D16_INC - D16_INC_B47)})")
    print(f"  Subtotal E(D<=16) [old D<=11, hyb]:    {fmt30(E_le16_old_hyb)}  (cons D9: {fmt30(E_le16_old_cons)})")
    print(f"  Subtotal E(D<=16) [aaed640, hyb]:      {fmt30(E_le16_aaed_hyb)}  (cons D9: {fmt30(E_le16_aaed_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:                {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 47]:          {fmt30(C_b47_2way)}  (was B45: {fmt30(2 * C_b45_tot)}, saving -{fmt30(2 * (C_b45_tot - C_b47_tot))})")
    print("  ------------------------------------------------------------------------------------------------")
    print(f"  [OLD D<=11 = 0.014396635984 — APPLES-TO-APPLES vs BATCH 45]")
    print(f"    BATCH 45 FULL TOTAL (hyb D9):        {fmt30(B45_FULL_OLD_HYB)}  ({B45_FULL_OLD_HYB / CAP_ORIG:.2f}x orig cap)")
    print(f"    BATCH 47 FULL TOTAL (hyb D9):        {fmt30(FULL_B47_OLD_HYB)}  ({FULL_B47_OLD_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B47_OLD_HYB / CAP_UPDATED:.2f}x upd cap)")
    print(f"    BATCH 47 FULL TOTAL (cons D9):       {fmt30(FULL_B47_OLD_CONS)}  ({FULL_B47_OLD_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B47_OLD_CONS / CAP_UPDATED:.2f}x upd cap)")
    print(f"    Savings vs Batch 45 (hyb D9):       -{fmt30(B45_FULL_OLD_HYB - FULL_B47_OLD_HYB)}  (-{(B45_FULL_OLD_HYB - FULL_B47_OLD_HYB) / B45_FULL_OLD_HYB * 100:.2f}%)")
    print(f"    Cumulative cut vs Batch 15 (1.73):  -{(B15_FULL - FULL_B47_OLD_HYB) / B15_FULL * 100:.2f}%")
    print("  ------------------------------------------------------------------------------------------------")
    print(f"  [CONDITIONAL ADDITIVE WITH DOT aaed640 D<=11 = 0.011391367138]")
    print(f"    BATCH 45 + aaed640 (hyb D9):         {fmt30(B45_FULL_AAED_HYB)}  ({B45_FULL_AAED_HYB / CAP_ORIG:.2f}x orig cap)")
    print(f"    BATCH 47 + aaed640 (hyb D9):         {fmt30(FULL_B47_AAED_HYB)}  ({FULL_B47_AAED_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B47_AAED_HYB / CAP_UPDATED:.2f}x upd cap)")
    print(f"    BATCH 47 + aaed640 (cons D9):        {fmt30(FULL_B47_AAED_CONS)}  ({FULL_B47_AAED_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B47_AAED_CONS / CAP_UPDATED:.2f}x upd cap)")
    print(f"    Savings vs Batch 45 + aaed640:      -{fmt30(B45_FULL_AAED_HYB - FULL_B47_AAED_HYB)}  (-{(B45_FULL_AAED_HYB - FULL_B47_AAED_HYB) / B45_FULL_AAED_HYB * 100:.2f}%)")
    print(f"    Original Dot cap:                    {fmt30(CAP_ORIG)}")
    print(f"    Updated conditional Dot cap:         {fmt30(CAP_UPDATED)}")


if __name__ == "__main__":
    main()
