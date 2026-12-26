#!/usr/bin/env python3
"""
Batch 43 — Exact Directed-Rounding D16 Centered W_N^(p)/W_D^(p) Direct HC Cross
(`mixed16 x (D>=17)_even` + `pure16_N x (D>=17)_even`) + Unified `D16_N x D4`
Lower-Cross Tightening & Zero-Missing-Pieces beta = 1 Full Ledger Update.

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182),
     Batch 34/39's D16_INC (0.032721104951), and Batch 41's full beta = 1 ledger
     baseline (0.202515975005 hyb D9 / 0.202731571150 cons D9).
  2. Loads exact Q30 BigInt outputs from `mixed16_batch43_q30.json` produced by
     `mixed16_wp_hc_batch43.js`, asserting exact bit-for-bit regression against
     Batch 34's `d16_batch34_q30.json` and exact integer HC guards s^81 <= (p-1)^55.
  3. Recomputes exact `C(D16, (D>=17)_even)` using exact centered W_mix_N^(p),
     W_mix_D^(p), and W_pure_N^(p) across all 9 direct pressure-certified points
     + K-splits (K in {20, 22, 24, 26}), plus exact N_p-free HC + K-split on pure16_D.
  4. Recomputes exact `D16_INC` replacing coarse `C_PSD(D16_N, D4)` with the
     unified `D16_N x D4` pairwise + greedy row-partition PSD bound.
  5. Assembles the exact new zero-missing-pieces beta = 1 full ledger total vs
     Batch 41 (0.202515975005), Batch 39 (0.249932972032), Batch 37 (0.295104438692),
     Batch 34 (0.381477826389), Batch 15 (1.733382672259), and Dot's cap (0.014634589613).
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
D16_B34_JSON = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\scratch\d16_batch34_q30.json"
)
M14_B39_JSON = Path(__file__).resolve().parent / "mixed14_batch39_q30.json"
M16_B43_JSON = Path(__file__).resolve().parent / "mixed16_batch43_q30.json"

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

    # 2. Load Batch 34 D16, Batch 39 D14, and Batch 43 mixed16/pure16_N exact Q30 data
    d16_b34 = json.loads(D16_B34_JSON.read_text())
    m14_b39 = json.loads(M14_B39_JSON.read_text())
    m16_b43 = json.loads(M16_B43_JSON.read_text())

    D16_N = int(d16_b34["D16_N"])
    D16_D = int(d16_b34["D16_D"])
    D16_TOT = int(d16_b34["D16_TOT"])
    D16_INC_B34 = int(d16_b34["D16_INC"])
    assert D16_N + D16_D == D16_TOT

    # Assert exact bit-for-bit Batch 34 regression in Batch 43 JSON
    reg = m16_b43["b34RegressionP32"]
    row32 = [r for r in d16_b34["hgTable"] if r["pStr"] == "3/2"][0]
    assert int(reg["eMixSpN"]) == int(row32["eMixSpN"])
    assert int(reg["eMixSpD"]) == int(row32["eMixSpD"])
    assert int(reg["ePureSimN"]) == int(row32["ePureSimN"])
    assert int(reg["ePureNsN"]) == int(row32["ePureNsN"])
    assert int(reg["D16_N"]) == D16_N

    best_p16_N_self = min(int(r["ePureN"]) for r in d16_b34["hgTable"])
    best_p16_D_self = min(int(r["ePureD"]) for r in d16_b34["hgTable"])
    best_m16_N_self = min(int(r["eMixSpN"]) for r in d16_b34["hgTable"])
    best_m16_D_self = min(int(r["eMixSpD"]) for r in d16_b34["hgTable"])

    # Load and verify all 9 direct pressure-certified wpTable entries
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
        # Even sector: dq = K (K is even >= 18)
        assert K % 2 == 0 and K >= 18
        best_v, best_p, best_src = None, None, None
        for p_str, p_val, s_val, a_val, src, W_mN, W_mD, W_pN in wp_entries:
            W_tot = [W_mN, W_mD, W_pN][W_idx]
            v = U30(W_tot * a_val * ((r_exact / s_val) ** K))
            if best_v is None or v < best_v:
                best_v, best_p, best_src = v, p_str, src
        return best_v, best_p, best_src

    # =========================================================================
    # 3. SHARPENED C(D16, (D>=17)_even) — EXACT CENTERED W_N^(p), W_D^(p) HC!
    # =========================================================================
    print("=" * 96)
    print("BATCH 43 — D16 CENTERED W_N^(p)/W_D^(p) DIRECT HC CROSS & D16_N x D4 TIGHTENING")
    print("=" * 96)
    print("\n1. C(D16, (D>=17)_even) [one-way, d_q = 18]:")

    c_d16_whole_N = psd30(D16_N, E_ge17_pc[0])
    c_d16_whole_D = psd30(D16_D, E_ge17_pc[2])

    # 3A. pure16_N: best of PSD, Batch 34 4*(r/s)^2*ePureN, and Batch 43 exact centered W_pure_N^(p) (+ K-splits)
    best_p16_N, best_p16_N_lbl = psd30(best_p16_N_self, E_ge17_pc[0]), "PSD(>=17)"
    for r in d16_b34["hgTable"]:
        s_val = F(r["sStr"])
        ratio2 = (r_exact / s_val) ** 2
        cN_b34 = (4 * int(r["ePureN"]) * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        if cN_b34 < best_p16_N:
            best_p16_N, best_p16_N_lbl = cN_b34, f"B34 4*(r/s)^2 (p={r['pStr']})"
    c_p16_N_hc18, bp_pN, _ = hc_from_W(2, 18)
    if c_p16_N_hc18 < best_p16_N:
        best_p16_N, best_p16_N_lbl = c_p16_N_hc18, f"W_pure_N HC(>=18, p={bp_pN})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
        c_mid = psd30(best_p16_N_self, e_mid)
        c_tail, bp_k, _ = hc_from_W(2, K)
        if c_mid + c_tail < best_p16_N:
            best_p16_N, best_p16_N_lbl = c_mid + c_tail, f"W_pure_N split K={K} (p={bp_k})"

    # 3B. mixed16_N: best of PSD and Batch 43 exact centered W_mix_N^(p) (+ K-splits)
    c_m16_N_psd = psd30(best_m16_N_self, E_ge17_pc[0])
    best_m16_N, best_m16_N_lbl = c_m16_N_psd, "PSD(>=17)"
    c_m16_N_hc18, bp_mN, _ = hc_from_W(0, 18)
    if c_m16_N_hc18 < best_m16_N:
        best_m16_N, best_m16_N_lbl = c_m16_N_hc18, f"W_mix_N HC(>=18, p={bp_mN})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
        c_mid = psd30(best_m16_N_self, e_mid)
        c_tail, bp_k, _ = hc_from_W(0, K)
        if c_mid + c_tail < best_m16_N:
            best_m16_N, best_m16_N_lbl = c_mid + c_tail, f"W_mix_N split K={K} (p={bp_k})"

    # 3C. pure16_D: best of PSD and exact N_p-free HC (r/s)^(K-16) * ePureD (+ K-splits)
    best_p16_D, best_p16_D_lbl = psd30(best_p16_D_self, E_ge17_pc[2]), "PSD(>=17)"
    for r in d16_b34["hgTable"]:
        s_val = F(r["sStr"])
        ratio2 = (r_exact / s_val) ** 2
        cD_b34 = (int(r["ePureD"]) * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        if cD_b34 < best_p16_D:
            best_p16_D, best_p16_D_lbl = cD_b34, f"B34 (r/s)^2 (p={r['pStr']})"
        for K in [20, 22, 24, 26]:
            e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[2]
            c_mid = psd30(best_p16_D_self, e_mid)
            ratK = (r_exact / s_val) ** (K - 16)
            c_tail = (int(r["ePureD"]) * ratK.numerator + ratK.denominator - 1) // ratK.denominator
            if c_mid + c_tail < best_p16_D:
                best_p16_D, best_p16_D_lbl = c_mid + c_tail, f"pure16_D split K={K} (p={r['pStr']})"

    # 3D. mixed16_D: best of PSD and Batch 43 exact W_mix_D^(p) (+ K-splits)
    c_m16_D_psd = psd30(best_m16_D_self, E_ge17_pc[2])
    best_m16_D, best_m16_D_lbl = c_m16_D_psd, "PSD(>=17)"
    c_m16_D_hc18, bp_mD, _ = hc_from_W(1, 18)
    if c_m16_D_hc18 < best_m16_D:
        best_m16_D, best_m16_D_lbl = c_m16_D_hc18, f"W_mix_D HC(>=18, p={bp_mD})"
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[2]
        c_mid = psd30(best_m16_D_self, e_mid)
        c_tail, bp_k, _ = hc_from_W(1, K)
        if c_mid + c_tail < best_m16_D:
            best_m16_D, best_m16_D_lbl = c_mid + c_tail, f"W_mix_D split K={K} (p={bp_k})"

    C_d16_N_b43 = min(c_d16_whole_N, best_p16_N + best_m16_N)
    C_d16_D_b43 = min(c_d16_whole_D, best_p16_D + best_m16_D)
    C_d16_b43 = C_d16_N_b43 + C_d16_D_b43
    B34_C_d16 = P30(".007759663995")

    print(f"  Neutral (q=0):  whole PSD={fmt30(c_d16_whole_N)} | pure({best_p16_N_lbl})={fmt30(best_p16_N)} + mixed({best_m16_N_lbl})={fmt30(best_m16_N)} = {fmt30(best_p16_N + best_m16_N)} -> BEST={fmt30(C_d16_N_b43)}")
    print(f"    (mixed16_N was PSD {fmt30(c_m16_N_psd)} -> {fmt30(best_m16_N)}, {c_m16_N_psd / best_m16_N:.2f}x cut!)")
    print(f"  Double (3,5,6): whole PSD={fmt30(c_d16_whole_D)} | pure({best_p16_D_lbl})={fmt30(best_p16_D)} + mixed({best_m16_D_lbl})={fmt30(best_m16_D)} = {fmt30(best_p16_D + best_m16_D)} -> BEST={fmt30(C_d16_D_b43)}")
    print(f"    (mixed16_D was PSD {fmt30(c_m16_D_psd)} -> {fmt30(best_m16_D)}, {c_m16_D_psd / best_m16_D:.2f}x cut!)")
    print(f"  >>> BEST C(D16, (D>=17)_even) [1-way]: {fmt30(C_d16_b43)}  (2*C = {fmt30(2 * C_d16_b43)})")
    print(f"      vs Batch 34/41:                    {fmt30(B34_C_d16)}  (2*C = {fmt30(2 * B34_C_d16)}, {B34_C_d16 / C_d16_b43:.2f}x cut, 2*C saving -{fmt30(2 * (B34_C_d16 - C_d16_b43))})")

    # =========================================================================
    # 4. REPLAY D16_INC_B39 & APPLY UNIFIED D16_N x D4 TIGHTENING
    # =========================================================================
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

    # Reconstruct Batch 39 D14_N, D14_D exactly
    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = int(m14_b39["M14_N"]), int(m14_b39["M14_D"])
    D14_N = P14_N + M14_N + 2 * psd30(M14_N, P14_N)
    D14_D = P14_D + M14_D + 2 * psd30(M14_D, P14_D)

    C_d16_d4_psd = psd30(D16_N, E4_N)
    assert C_d16_d4_psd == int(m16_b43["C_D16_D4_N_psd"]), "C_D16_D4_N_psd replay mismatch"
    C_d16_d6 = psd30(D16_N, E6_N) + psd30(D16_D, E6_D)
    C_d16_d8 = psd30(D16_N, E8_N) + psd30(D16_D, E8_D)
    C_d16_d10 = psd30(D16_N, E10_pure_N) + psd30(D16_N, E10_mixed_N) + psd30(D16_D, E10_pure_D) + psd30(D16_D, E10_mixed_D)
    C_d16_d12 = psd30(D16_N, E12_pure_N) + psd30(D16_N, E12_mixed_N) + psd30(D16_D, E12_pure_D) + psd30(D16_D, E12_mixed_D)
    C_d16_d14_b39 = psd30(D16_N, D14_N) + psd30(D16_D, D14_D)

    C_d16_lower_b39 = C_d16_d4_psd + C_d16_d6 + C_d16_d8 + C_d16_d10 + C_d16_d12 + C_d16_d14_b39
    D16_INC_B39 = D16_TOT + 2 * C_d16_lower_b39
    assert fmt30(D16_INC_B39) == "0.032721104951", f"D16_INC_B39 replay mismatch: {fmt30(D16_INC_B39)}"

    C_d16_d4_b43 = min(int(m16_b43["C_D16_D4_N_best"]), C_d16_d4_psd)
    C_d16_lower_b43 = C_d16_d4_b43 + C_d16_d6 + C_d16_d8 + C_d16_d10 + C_d16_d12 + C_d16_d14_b39
    D16_INC_B43 = D16_TOT + 2 * C_d16_lower_b43

    print("\n2. D16 Lower-Degree Increment (Unified D16_N x D4 Tightening):")
    print(f"  C(D16_N, D4) [1-way]: PSD={fmt30(C_d16_d4_psd)} -> B43={fmt30(C_d16_d4_b43)}  (2*C saving: -{fmt30(2 * (C_d16_d4_psd - C_d16_d4_b43))})")
    print(f"  D16_INC      [B39]:   {fmt30(D16_INC_B39)} -> [B43]: {fmt30(D16_INC_B43)}")

    # =========================================================================
    # 5. REPLAY BATCH 41 BASELINE & ASSEMBLE FULL BATCH 43 BETA = 1 LEDGER
    # =========================================================================
    E_le12 = P30(".020961746454")
    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    B39_D14_INC = P30(".012666838750")
    B41_D15_INC_HYB = P30(".017339943811")
    B41_D15_INC_CONS = P30(".017479588050")
    CAP = P30(".014634589613")

    B34_C_le12 = P30(".009581767980")
    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B41_C_d15 = P30(".002527451375")

    # Sanity check: replay Batch 41 baseline
    E_le16_b41_hyb = E_le12 + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + D16_INC_B39
    C_b41_tot = B34_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + B34_C_d16
    FULL_B41_CHECK = E_le16_b41_hyb + E_ge17 + 2 * C_b41_tot
    B41_FULL_HYB = P30(".202515975005")
    B41_FULL_CONS = P30(".202731571150")
    assert 0 <= abs(FULL_B41_CHECK - B41_FULL_HYB) <= 10 * 10 ** 18, f"B41 replay mismatch: {fmt30(FULL_B41_CHECK)}"

    # Batch 43 exact full ledger!
    E_le16_b43_hyb = E_le12 + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + D16_INC_B43
    E_le16_b43_cons = E_le12 + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + D16_INC_B43
    C_b43_tot = B34_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + C_d16_b43
    C_b43_2way = 2 * C_b43_tot

    FULL_B43_HYB = E_le16_b43_hyb + E_ge17 + C_b43_2way
    FULL_B43_CONS = E_le16_b43_cons + E_ge17 + C_b43_2way

    B15_FULL = P30("1.733382672259")

    print("\n" + "=" * 96)
    print("FINAL BATCH 43 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 96)
    print(f"  Batch 41 baseline replay check:      {fmt30(FULL_B41_CHECK)} (vs B41 0.202515975005)")
    print(f"  D<=11 (Dot provisional):             {fmt30(P30('.014396635984'))}")
    print(f"  D12 (mixed12 + pure12 B19):          {fmt30(P30('.006565110470'))}")
    print(f"  D13 (B17 pure13 + B37 mixed13):      {fmt30(B37_D13_INC_HYB)}  (cons D9: {fmt30(B37_D13_INC_CONS)})")
    print(f"  D14 (B22 pure14 + B39 mixed14):      {fmt30(B39_D14_INC)}")
    print(f"  D15 (B30 pure15 + B41 mixed15):      {fmt30(B41_D15_INC_HYB)}  (cons D9: {fmt30(B41_D15_INC_CONS)})")
    print(f"  D16 (B34+B39 + B43 D4 direct):       {fmt30(D16_INC_B43)}  [was B39/B41: {fmt30(D16_INC_B39)}, saving -{fmt30(D16_INC_B39 - D16_INC_B43)}]")
    print(f"  Subtotal E(D<=16) [hyb D9]:          {fmt30(E_le16_b43_hyb)}  (cons D9: {fmt30(E_le16_b43_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:              {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 43]:        {fmt30(C_b43_2way)}  (was B41: {fmt30(2 * C_b41_tot)})")
    print(f"    of which 2*C(D16, >=17_even):      {fmt30(2 * C_d16_b43)}  (was B34/B41: {fmt30(2 * B34_C_d16)}, {B34_C_d16 / C_d16_b43:.2f}x cut, saving -{fmt30(2 * (B34_C_d16 - C_d16_b43))})")
    print("  --------------------------------------------------------------------------------")
    print(f"  BATCH 41 FULL TOTAL (hyb D9):        {fmt30(B41_FULL_HYB)}  ({B41_FULL_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 43 FULL TOTAL (hyb D9):        {fmt30(FULL_B43_HYB)}  ({FULL_B43_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 43 FULL TOTAL (cons D9):       {fmt30(FULL_B43_CONS)}  ({FULL_B43_CONS / CAP:.2f}x cap)")
    print(f"  Savings vs Batch 41 (hyb D9):       -{fmt30(B41_FULL_HYB - FULL_B43_HYB)}  (-{(B41_FULL_HYB - FULL_B43_HYB) / B41_FULL_HYB * 100:.2f}%)")
    print(f"  Savings vs Batch 41 (cons D9):      -{fmt30(B41_FULL_CONS - FULL_B43_CONS)}  (-{(B41_FULL_CONS - FULL_B43_CONS) / B41_FULL_CONS * 100:.2f}%)")
    print(f"  Cumulative cut vs Batch 15 (1.73):  -{(B15_FULL - FULL_B43_HYB) / B15_FULL * 100:.2f}%")
    print(f"  Dot's sufficient cap:                {fmt30(CAP)}")


if __name__ == "__main__":
    main()
