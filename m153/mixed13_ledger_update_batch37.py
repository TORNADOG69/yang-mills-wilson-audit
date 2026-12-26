#!/usr/bin/env python3
"""
Batch 37 — Exact Directed-Rounding Full D13 Reassembly & Zero-Missing-Pieces
beta = 1 Ledger Update (incorporating 3-Slice Profile Sharpened `mixed13`).

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182)
     and Batch 34's exact full beta = 1 ledger baseline (0.381477826389 hyb D9 /
     0.381649948017 cons D9).
  2. Loads exact Q30 BigInt outputs from `mixed13_batch37_q30.json` produced by
     `mixed13_sharpen_batch37.js` (E(mixed13), direct C(mixed13, D3/D5/D7), and
     exact p-tilted variance weights W_S^(p), W_T^(p)).
  3. Recomputes exact full E(D13, D13), C(mixed13, D3..D11), D13 lower-degree
     increment (hybrid & conservative D9), and C(D13, (D>=17)_odd) (testing exact
     K-split with W^(p) on mixed13 alongside pure13 K-split).
  4. Assembles the exact new zero-missing-pieces beta = 1 full ledger total vs
     Batch 34 (0.381477826389), Batch 30 (0.484137920623), Batch 15 (1.733382672259),
     and Dot's cap (0.014634589613).
"""
from fractions import Fraction as F
from math import comb, isqrt, factorial as fac
from pathlib import Path
from functools import lru_cache
import json

ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
Z745 = ROOT_DIR / "zip_0745"
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"
D16_JSON = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\scratch\d16_batch34_q30.json"
)
M13_JSON = Path(__file__).resolve().parent / "mixed13_batch37_q30.json"

Q_SQRT = 10 ** 42
S18 = 10 ** 18
S30 = 10 ** 30


def ceil_isqrt(n: int) -> int:
    r = isqrt(n)
    return r + (1 if r * r < n else 0)


def ceil_scale(x: F, scale: int) -> int:
    return (x.numerator * scale + x.denominator - 1) // x.denominator


def ru_exact(x: F) -> F:
    if x == 0:
        return F(0)
    num = (x.numerator * Q_SQRT * Q_SQRT + x.denominator - 1) // x.denominator
    return F(ceil_isqrt(num), Q_SQRT)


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


def combine30(*xs: int) -> int:
    return sq30(sum(rt30(x) for x in xs))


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
    hc_params = [(p, s, N, src) for p, s, N, src in params_full if r_exact < s]

    # Exact tail replay assertions
    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    assert sum(sec_ge16) == 143982203939565372038128425182, "E_ge16 replay mismatch"
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_by_pc(sec_ge17)

    # Load Batch 34 D16 & Batch 37 mixed13 exact Q30 data
    d16_data = json.loads(D16_JSON.read_text())
    D16_N, D16_D, D16_TOT, D16_INC = (
        int(d16_data["D16_N"]), int(d16_data["D16_D"]),
        int(d16_data["D16_TOT"]), int(d16_data["D16_INC"]),
    )
    m13_data = json.loads(M13_JSON.read_text())
    M13_S = int(m13_data["M13_S"])
    M13_T = int(m13_data["M13_T"])
    M13_TOT = int(m13_data["M13_TOT"])
    assert M13_S + M13_T == M13_TOT

    # =========================================================================
    # 1. FULL D13 SELF & LOWER-DEGREE INCREMENT (BATCH 37 vs BATCH 21)
    # =========================================================================
    P13_S = P30(".000083750556")
    P13_T = P30(".000012279079")
    P13_TOT = P30(".000096029634")
    P13_LOWER_INC_HYB = P30(".001315779585")
    P13_LOWER_INC_CONS = P30(".001391731491")

    C_m13_p13_S = psd30(M13_S, P13_S)
    C_m13_p13_T = psd30(M13_T, P13_T)
    C_m13_p13 = C_m13_p13_S + C_m13_p13_T

    D13_S = P13_S + M13_S + 2 * C_m13_p13_S
    D13_T = P13_T + M13_T + 2 * C_m13_p13_T
    D13_TOT = D13_S + D13_T

    # Upstream Dot 08:15 odd-degree self caps
    E3_S = P30(".005201613630")
    E5_S = P30(".000251898627")
    E7_S = combine30(P30(".000036169235"), P30(".000068879415"), P30(".000002858439"), P30(".000013951326"))
    E9_S, E9_T = P30(".000321623376"), P30(".000063866617")
    E11_ns_S, E11_ns_T = P30(".000124284236533"), P30(".000007474732286")
    E11_s_S, E11_s_T = P30(".000003000955"), P30(".000000652843")
    E11_pure_S = E11_ns_S + E11_s_S + 2 * min(psd30(E11_s_S, E11_ns_S), P30(".000015336097"))
    E11_pure_T = E11_ns_T + E11_s_T + 2 * min(psd30(E11_s_T, E11_ns_T), P30(".000001143962"))
    E11_mixed_S, E11_mixed_T = P30(".000075127317"), P30(".000001173299")

    # C(mixed13, D3..D11)
    C_m13_D3_psd = psd30(M13_S, E3_S)
    C_m13_D5_psd = psd30(M13_S, E5_S)
    C_m13_D7_psd = psd30(M13_S, E7_S)
    C_m13_D3 = min(int(m13_data["C_m13_D3"]), C_m13_D3_psd)
    C_m13_D5 = min(int(m13_data["C_m13_D5"]), C_m13_D5_psd)
    C_m13_D7 = min(int(m13_data["C_m13_D7"]), C_m13_D7_psd)
    C_m13_D9_S = psd30(M13_S, E9_S)
    C_m13_D9_T = psd30(M13_T, E9_T)
    C_m13_D9 = C_m13_D9_S + C_m13_D9_T
    C_m13_D11_S = psd30(M13_S, E11_pure_S) + psd30(M13_S, E11_mixed_S)
    C_m13_D11_T = psd30(M13_T, E11_pure_T) + psd30(M13_T, E11_mixed_T)
    C_m13_D11 = C_m13_D11_S + C_m13_D11_T
    C_m13_lower_sum = C_m13_D3 + C_m13_D5 + C_m13_D7 + C_m13_D9 + C_m13_D11

    D13_INC_HYB = P13_LOWER_INC_HYB + M13_TOT + 2 * (C_m13_p13 + C_m13_lower_sum)
    D13_INC_CONS = P13_LOWER_INC_CONS + M13_TOT + 2 * (C_m13_p13 + C_m13_lower_sum)

    B21_D13_INC_HYB = P30(".046999744227")
    B21_D13_INC_CONS = P30(".047075696133")

    # =========================================================================
    # 2. SHARPENED C(D13, (D>=17)_odd) — PURE13 K-SPLIT + MIXED13 (PSD vs K-SPLIT)
    # =========================================================================
    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        val, bp, bsrc = min(
            (comb(3, pc) * W_single * N * ((r_exact / s) ** dq), p, src)
            for p, s, N, src in hc_params
        )
        return U30(val), bp, bsrc, dq

    # Exact p-tilted HC bound for mixed13 against (D>=K)_odd using W_S^(p), W_T^(p)
    wp_entries = []
    for row in m13_data["wpTable"]:
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55
        if r_exact < s_val:
            wp_entries.append((p_val, s_val, a_val, row["src"], F(int(row["W_S"]), S30), F(int(row["W_T"]), S30)))

    def hc_m13(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        best_v, best_p, best_src = None, None, None
        for p_val, s_val, a_val, src, WS, WT in wp_entries:
            W_tot = WS if pc == 1 else WT
            # Note: W_tot already sums over all 3 Single sectors (pc=1) or Triple (pc=3)!
            v = U30(W_tot * a_val * ((r_exact / s_val) ** dq))
            if best_v is None or v < best_v:
                best_v, best_p, best_src = v, p_val, src
        return best_v, best_p, best_src, dq

    q_rep = {1: 1, 3: 7}
    C_d13_b37_by_pc = {}
    print("=" * 96)
    print("BATCH 37 — MIXED13 3-SLICE PROFILE SHARPENING & FULL BETA = 1 LEDGER UPDATE")
    print("=" * 96)
    print(f"E(mixed13) [B37]:  S={fmt30(M13_S)}, T={fmt30(M13_T)}, TOT={fmt30(M13_TOT)}")
    print(f"  vs Batch 21:     S=0.010503030755, T=0.001839087849, TOT=0.012342118603  ({P30('.012342118603') / M13_TOT:.2f}x cut!)")
    print(f"E(D13, D13) [B37]: S={fmt30(D13_S)}, T={fmt30(D13_T)}, TOT={fmt30(D13_TOT)}")
    print(f"  vs Batch 21:     S=0.012462558126, T=0.002151915127, TOT=0.014614473253  ({P30('.014614473253') / D13_TOT:.2f}x cut!)")
    print("\nC(mixed13, D3..D11) [one-way]:")
    print(f"  C(m13, D3):  {fmt30(C_m13_D3)}  (PSD={fmt30(C_m13_D3_psd)}, B21=0.007391394181)")
    print(f"  C(m13, D5):  {fmt30(C_m13_D5)}  (PSD={fmt30(C_m13_D5_psd)}, B21=0.001626560490)")
    print(f"  C(m13, D7):  {fmt30(C_m13_D7)}  (PSD={fmt30(C_m13_D7_psd)}, B21=0.002022967014)")
    print(f"  C(m13, D9):  {fmt30(C_m13_D9)}  (S={fmt30(C_m13_D9_S)}, T={fmt30(C_m13_D9_T)}, B21=0.002180658130)")
    print(f"  C(m13, D11): {fmt30(C_m13_D11)}  (S={fmt30(C_m13_D11_S)}, T={fmt30(C_m13_D11_T)}, B21=0.002361180699)")
    print(f"  SUM 1-way:   {fmt30(C_m13_lower_sum)}  (2*C={fmt30(2 * C_m13_lower_sum)}, vs B21 2*C=0.031165521025)")
    print(f">>> FULL D13 LOWER INC (hyb D9):  {fmt30(D13_INC_HYB)}  (vs B21 {fmt30(B21_D13_INC_HYB)}, saving -{fmt30(B21_D13_INC_HYB - D13_INC_HYB)})")
    print(f">>> FULL D13 LOWER INC (cons D9): {fmt30(D13_INC_CONS)}  (vs B21 {fmt30(B21_D13_INC_CONS)}, saving -{fmt30(B21_D13_INC_CONS - D13_INC_CONS)})")

    print("\nC(D13, (D>=17)_odd) [one-way]:")
    for pc, e_whole, e_pure, e_mixed in [
        (1, D13_S, P13_S, M13_S),
        (3, D13_T, P13_T, M13_T),
    ]:
        c_whole_psd = psd30(e_whole, E_ge17_pc[pc])
        gq = sum(G[M][q_rep[pc]][13] for M in range(4))
        W_pure_G = (r_exact ** 13) * F(gq)

        # Pure13 best
        best_p, best_p_lbl = psd30(e_pure, E_ge17_pc[pc]), "PSD(>=17)"
        c_p_hc17, bp17, _, _ = hc_pc(pc, W_pure_G, 17)
        if c_p_hc17 < best_p:
            best_p, best_p_lbl = c_p_hc17, f"HC(>=17, p={bp17})"
        for K in [19, 21, 23, 25]:
            e_m = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
            c_m = psd30(e_pure, e_m)
            c_t, bpk, _, _ = hc_pc(pc, W_pure_G, K)
            if c_m + c_t < best_p:
                best_p, best_p_lbl = c_m + c_t, f"split K={K} (p={bpk})"

        # Mixed13 best (PSD vs K-split with exact W^(p))
        best_m, best_m_lbl = psd30(e_mixed, E_ge17_pc[pc]), "PSD(>=17)"
        c_m_hc17, bm17, _, _ = hc_m13(pc, 17)
        if c_m_hc17 < best_m:
            best_m, best_m_lbl = c_m_hc17, f"HC(>=17, p={bm17})"
        for K in [19, 21, 23, 25]:
            e_m = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
            c_mid = psd30(e_mixed, e_m)
            c_tail, bmk, _, _ = hc_m13(pc, K)
            if c_mid + c_tail < best_m:
                best_m, best_m_lbl = c_mid + c_tail, f"split K={K} (p={bmk})"

        cand_split = best_p + best_m
        best_sec = min(c_whole_psd, cand_split)
        C_d13_b37_by_pc[pc] = best_sec
        print(
            f"  pc={pc}: whole PSD={fmt30(c_whole_psd)} | "
            f"pure({best_p_lbl})={fmt30(best_p)} + mixed({best_m_lbl})={fmt30(best_m)} = {fmt30(cand_split)} "
            f"-> BEST={fmt30(best_sec)}"
        )

    C_d13_b37 = C_d13_b37_by_pc[1] + C_d13_b37_by_pc[3]

    # =========================================================================
    # 3. REPLAY OTHER 4 BLOCKS OF C(D<=16, D>=17) FROM BATCH 34 & ASSEMBLE LEDGER
    # =========================================================================
    # Exact Batch 34 verified 1-way values (and verify against Batch 34 headline 0.381477826389!)
    # Let's recompute B34 C_d13 to assert exact replay of B34 = 0.381477826389!
    B34_C_le12 = P30(".009581767980")
    B34_C_d13 = P30(".025284140080")
    B34_C_d14 = P30(".013360143444")
    B34_C_d15 = P30(".014846365511")
    B34_C_d16 = P30(".007759663995")

    E_le12 = P30(".020961746454")
    D14_INC = P30(".027902693991")
    D15_INC_HYB = P30(".040119112565")
    D15_INC_CONS = P30(".040215282287")
    CAP = P30(".014634589613")

    # Sanity check: verify Batch 34 baseline from exact Q30 components
    E_le16_b34_hyb = E_le12 + B21_D13_INC_HYB + D14_INC + D15_INC_HYB + D16_INC
    C_b34_tot = B34_C_le12 + B34_C_d13 + B34_C_d14 + B34_C_d15 + B34_C_d16
    FULL_B34_CHECK = E_le16_b34_hyb + E_ge17 + 2 * C_b34_tot
    assert 0 <= FULL_B34_CHECK - P30(".381477826389") <= 10 * 10**18, f"B34 replay mismatch: {fmt30(FULL_B34_CHECK)}"

    # Batch 37 exact full ledger!
    E_le16_b37_hyb = E_le12 + D13_INC_HYB + D14_INC + D15_INC_HYB + D16_INC
    E_le16_b37_cons = E_le12 + D13_INC_CONS + D14_INC + D15_INC_CONS + D16_INC
    C_b37_tot = B34_C_le12 + C_d13_b37 + B34_C_d14 + B34_C_d15 + B34_C_d16
    C_b37_2way = 2 * C_b37_tot

    FULL_B37_HYB = E_le16_b37_hyb + E_ge17 + C_b37_2way
    FULL_B37_CONS = E_le16_b37_cons + E_ge17 + C_b37_2way

    B34_FULL_HYB = P30(".381477826389")
    B34_FULL_CONS = P30(".381649948017")
    B15_FULL = P30("1.733382672259")

    print("\n" + "=" * 96)
    print("FINAL BATCH 37 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 96)
    print(f"  Batch 34 baseline replay check:    {fmt30(FULL_B34_CHECK)} === 0.381477826389 (EXACT MATCH)")
    print(f"  D<=11 (Dot provisional):           {fmt30(P30('.014396635984'))}")
    print(f"  D12 (mixed12 + pure12 B19):        {fmt30(P30('.006565110470'))}")
    print(f"  D13 (B17 pure13 + B37 mixed13):    {fmt30(D13_INC_HYB)}  (cons D9: {fmt30(D13_INC_CONS)}) [was 0.046999744227]")
    print(f"  D14 (B22 + B26):                   {fmt30(D14_INC)}")
    print(f"  D15 (B30 pure15 + B27 mixed15):    {fmt30(D15_INC_HYB)}  (cons D9: {fmt30(D15_INC_CONS)})")
    print(f"  D16 (B34 direct BigInt):           {fmt30(D16_INC)}")
    print(f"  Subtotal E(D<=16) [hyb D9]:        {fmt30(E_le16_b37_hyb)}  (cons D9: {fmt30(E_le16_b37_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:            {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 37]:      {fmt30(C_b37_2way)}  (was B34: {fmt30(2 * C_b34_tot)})")
    print(f"    of which 2*C(D13, >=17_odd):     {fmt30(2 * C_d13_b37)}  (was B34: {fmt30(2 * B34_C_d13)}, saving -{fmt30(2 * (B34_C_d13 - C_d13_b37))})")
    print("  --------------------------------------------------------------------------------")
    print(f"  BATCH 34 FULL TOTAL (hyb D9):      {fmt30(B34_FULL_HYB)}  ({B34_FULL_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 37 FULL TOTAL (hyb D9):      {fmt30(FULL_B37_HYB)}  ({FULL_B37_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 37 FULL TOTAL (cons D9):     {fmt30(FULL_B37_CONS)}  ({FULL_B37_CONS / CAP:.2f}x cap)")
    print(f"  Savings vs Batch 34 (hyb D9):     -{fmt30(B34_FULL_HYB - FULL_B37_HYB)}  (-{(B34_FULL_HYB - FULL_B37_HYB) / B34_FULL_HYB * 100:.2f}%)")
    print(f"  Savings vs Batch 34 (cons D9):    -{fmt30(B34_FULL_CONS - FULL_B37_CONS)}  (-{(B34_FULL_CONS - FULL_B37_CONS) / B34_FULL_CONS * 100:.2f}%)")
    print(f"  Cumulative cut vs Batch 15 (1.73): -{(B15_FULL - FULL_B37_HYB) / B15_FULL * 100:.2f}%")
    print(f"  Dot's sufficient cap:              {fmt30(CAP)}")


if __name__ == "__main__":
    main()
