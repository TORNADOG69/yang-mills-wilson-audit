#!/usr/bin/env python3
"""
Batch 41 — Exact Directed-Rounding Full D15 Reassembly & Zero-Missing-Pieces
beta = 1 Ledger Update (incorporating 3-Slice Profile Sharpened `mixed15` +
exact W_S^(p), W_T^(p) Direct HC Cross on `mixed15 x (D>=17)_odd` +
propagated Batch 37 `D13` into `C(D15, D13)`).

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182)
     and Batch 39's exact full beta = 1 ledger baseline (0.249932972032 hyb D9 /
     0.250105093660 cons D9).
  2. Loads exact Q30 BigInt outputs from `mixed15_batch41_q30.json` produced by
     `mixed15_sharpen_batch41.js` (E(mixed15), direct C(mixed15, D3/D5/D7), and
     exact p-tilted variance weights W_S^(p), W_T^(p)).
  3. Loads Batch 37's sharpened `D13` (S & T) from `mixed13_batch37_q30.json`
     (verifying exact match with 0.001461029241) and combines with Batch 30's
     sharpened `pure15` to recompute exact full E(D15, D15), C(D15, D3..D13),
     D15 lower-degree increment (hybrid & conservative D9), and C(D15, (D>=17)_odd).
  4. Assembles the exact new zero-missing-pieces beta = 1 full ledger total vs
     Batch 39 (0.249932972032), Batch 37 (0.295104438692), Batch 34 (0.381477826389),
     Batch 15 (1.733382672259), and Dot's cap (0.014634589613).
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
M13_JSON = Path(__file__).resolve().parent / "mixed13_batch37_q30.json"
M15_JSON = Path(__file__).resolve().parent / "mixed15_batch41_q30.json"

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

    # Load Batch 37 D13 & Batch 41 mixed15 exact Q30 data
    m13_data = json.loads(M13_JSON.read_text())
    M13_S, M13_T = int(m13_data["M13_S"]), int(m13_data["M13_T"])
    P13_S, P13_T = P30(".000083750556"), P30(".000012279079")
    D13_S = P13_S + M13_S + 2 * psd30(M13_S, P13_S)
    D13_T = P13_T + M13_T + 2 * psd30(M13_T, P13_T)
    assert fmt30(D13_S + D13_T) == "0.001461029241", f"D13 B37 replay mismatch: {fmt30(D13_S + D13_T)}"

    m15_data = json.loads(M15_JSON.read_text())
    M15_S_prof = int(m15_data["M15_S"])
    M15_T_prof = int(m15_data["M15_T"])
    M15_TOT_prof = int(m15_data["M15_TOT"])
    assert M15_S_prof + M15_T_prof == M15_TOT_prof

    # Sector-by-sector best of Batch 41 3-slice profile vs Batch 27 HG(V^(3/2))
    B27_M15_S = P30(".003232402871")
    B27_M15_T = P30(".000740486831")
    M15_S = min(M15_S_prof, B27_M15_S)
    M15_T = min(M15_T_prof, B27_M15_T)
    M15_TOT = M15_S + M15_T

    # =========================================================================
    # 1. FULL D15 SELF & LOWER-DEGREE INCREMENT (BATCH 41 vs BATCH 30 / 27)
    # =========================================================================
    P15_S = P30(".000047649092")
    P15_T = P30(".000010191468")
    P15_TOT = P15_S + P15_T

    C_m15_p15_S = psd30(M15_S, P15_S)
    C_m15_p15_T = psd30(M15_T, P15_T)
    C_m15_p15 = C_m15_p15_S + C_m15_p15_T

    D15_S = P15_S + M15_S + 2 * C_m15_p15_S
    D15_T = P15_T + M15_T + 2 * C_m15_p15_T
    D15_TOT = D15_S + D15_T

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

    # Batch 30 certified pure15 lower crosses (1-way directed ceilings)
    C_p15_D3 = P30(".000041482896")
    C_p15_D5 = P30(".000023263383")
    C_p15_D7 = P30(".000079334131")
    C_p15_D9_hyb = P30(".000079484950")
    C_p15_D11 = P30(".000126524181")

    # Batch 41 mixed15 lower crosses (1-way)
    C_m15_D3_psd = psd30(M15_S, E3_S)
    C_m15_D5_psd = psd30(M15_S, E5_S)
    C_m15_D7_psd = psd30(M15_S, E7_S)
    C_m15_D3 = min(int(m15_data["C_m15_D3"]), C_m15_D3_psd)
    C_m15_D5 = min(int(m15_data["C_m15_D5"]), C_m15_D5_psd)
    C_m15_D7 = min(int(m15_data["C_m15_D7"]), C_m15_D7_psd)
    C_m15_D9_S = psd30(M15_S, E9_S)
    C_m15_D9_T = psd30(M15_T, E9_T)
    C_m15_D9 = C_m15_D9_S + C_m15_D9_T
    C_m15_D11_S = psd30(M15_S, E11_pure_S) + psd30(M15_S, E11_mixed_S)
    C_m15_D11_T = psd30(M15_T, E11_pure_T) + psd30(M15_T, E11_mixed_T)
    C_m15_D11 = C_m15_D11_S + C_m15_D11_T

    # Combined D15 x D3..D13 (1-way)
    C_D15_D3 = min(C_p15_D3 + C_m15_D3, psd30(D15_S, E3_S))
    C_D15_D5 = min(C_p15_D5 + C_m15_D5, psd30(D15_S, E5_S))
    C_D15_D7 = min(C_p15_D7 + C_m15_D7, psd30(D15_S, E7_S))
    C_D15_D9_psd = psd30(D15_S, E9_S) + psd30(D15_T, E9_T)
    C_D15_D9_hyb = min(C_p15_D9_hyb + C_m15_D9, C_D15_D9_psd)
    C_D15_D9_cons = C_D15_D9_psd
    C_D15_D11_psd = (
        psd30(D15_S, E11_pure_S) + psd30(D15_S, E11_mixed_S)
        + psd30(D15_T, E11_pure_T) + psd30(D15_T, E11_mixed_T)
    )
    C_D15_D11 = min(C_p15_D11 + C_m15_D11, C_D15_D11_psd)

    # C(D15, D13) using Batch 37 sharpened D13_S, D13_T
    C_D15_D13_S = psd30(D15_S, D13_S)
    C_D15_D13_T = psd30(D15_T, D13_T)
    C_D15_D13 = C_D15_D13_S + C_D15_D13_T

    C_D15_lower_hyb = C_D15_D3 + C_D15_D5 + C_D15_D7 + C_D15_D9_hyb + C_D15_D11 + C_D15_D13
    C_D15_lower_cons = C_D15_D3 + C_D15_D5 + C_D15_D7 + C_D15_D9_cons + C_D15_D11 + C_D15_D13

    D15_INC_HYB = D15_TOT + 2 * C_D15_lower_hyb
    D15_INC_CONS = D15_TOT + 2 * C_D15_lower_cons

    B27_M15_TOT = P30(".003972889701")
    B30_D15_TOT = P30(".004989383483")
    B30_D15_INC_HYB = P30(".040119112565")
    B30_D15_INC_CONS = P30(".040215282287")

    # =========================================================================
    # 2. SHARPENED C(D15, (D>=17)_odd) — PURE15 K-SPLIT + MIXED15 (PSD vs K-SPLIT)
    # =========================================================================
    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        val, bp, bsrc = min(
            (comb(3, pc) * W_single * N * ((r_exact / s) ** dq), p, src)
            for p, s, N, src in hc_params
        )
        return U30(val), bp, bsrc, dq

    wp_entries = []
    for row in m15_data["wpTable"]:
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55
        if r_exact < s_val:
            wp_entries.append((p_val, s_val, a_val, row["src"], F(int(row["W_S"]), S30), F(int(row["W_T"]), S30)))

    def hc_m15(pc: int, K: int):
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
    C_d15_b41_by_pc = {}
    print("=" * 96)
    print("BATCH 41 — MIXED15 3-SLICE PROFILE SHARPENING & FULL BETA = 1 LEDGER UPDATE")
    print("=" * 96)
    print(f"E(mixed15) [B41 prof]: S={fmt30(M15_S_prof)}, T={fmt30(M15_T_prof)}, TOT={fmt30(M15_TOT_prof)}")
    print(f"E(mixed15) [B41 best]: S={fmt30(M15_S)} (prof), T={fmt30(M15_T)} (B27 HG), TOT={fmt30(M15_TOT)}")
    print(f"  vs Batch 27:         S=0.003232402871, T=0.000740486831, TOT=0.003972889701  ({B27_M15_TOT / M15_TOT:.2f}x cut!)")
    print(f"E(D15, D15) [B41]: S={fmt30(D15_S)}, T={fmt30(D15_T)}, TOT={fmt30(D15_TOT)}")
    print(f"  vs Batch 30:     S=0.004064962304, T=0.000924421179, TOT=0.004989383483  ({B30_D15_TOT / D15_TOT:.2f}x cut!)")
    print("\nC(D15, D3..D13) [one-way]:")
    print(f"  C(D15, D3):  {fmt30(C_D15_D3)}  (p15={fmt30(C_p15_D3)}, m15={fmt30(C_m15_D3)} [PSD={fmt30(C_m15_D3_psd)}], B30=0.004141935412)")
    print(f"  C(D15, D5):  {fmt30(C_D15_D5)}  (p15={fmt30(C_p15_D5)}, m15={fmt30(C_m15_D5)} [PSD={fmt30(C_m15_D5_psd)}], B30=0.000925614670)")
    print(f"  C(D15, D7):  {fmt30(C_D15_D7)}  (p15={fmt30(C_p15_D7)}, m15={fmt30(C_m15_D7)} [PSD={fmt30(C_m15_D7_psd)}], B30=0.001201596045)")
    print(f"  C(D15, D9):  hyb={fmt30(C_D15_D9_hyb)}, cons={fmt30(C_D15_D9_cons)}  (m15={fmt30(C_m15_D9)}, B30 hyb=0.001316568856)")
    print(f"  C(D15, D11): {fmt30(C_D15_D11)}  (p15={fmt30(C_p15_D11)}, m15={fmt30(C_m15_D11)}, B30=0.001451160784)")
    print(f"  C(D15, D13): {fmt30(C_D15_D13)}  (S={fmt30(C_D15_D13_S)}, T={fmt30(C_D15_D13_T)}, B30=0.008527988777 [used B21 D13])")
    print(f"  SUM 1-way:   hyb={fmt30(C_D15_lower_hyb)} (2*C={fmt30(2 * C_D15_lower_hyb)}), cons={fmt30(C_D15_lower_cons)}")
    print(f">>> FULL D15 LOWER INC (hyb D9):  {fmt30(D15_INC_HYB)}  (vs B30 {fmt30(B30_D15_INC_HYB)}, {B30_D15_INC_HYB / D15_INC_HYB:.2f}x cut, saving -{fmt30(B30_D15_INC_HYB - D15_INC_HYB)})")
    print(f">>> FULL D15 LOWER INC (cons D9): {fmt30(D15_INC_CONS)}  (vs B30 {fmt30(B30_D15_INC_CONS)}, {B30_D15_INC_CONS / D15_INC_CONS:.2f}x cut, saving -{fmt30(B30_D15_INC_CONS - D15_INC_CONS)})")

    print("\nC(D15, (D>=17)_odd) [one-way, dq=17]:")
    for pc, e_whole, e_pure, e_mixed in [
        (1, D15_S, P15_S, M15_S),
        (3, D15_T, P15_T, M15_T),
    ]:
        c_whole_psd = psd30(e_whole, E_ge17_pc[pc])
        gq = sum(G[M][q_rep[pc]][15] for M in range(4))
        W_pure_G = (r_exact ** 15) * F(gq)

        # Pure15 best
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

        # Mixed15 best (PSD vs K-split with exact W^(p))
        best_m, best_m_lbl = psd30(e_mixed, E_ge17_pc[pc]), "PSD(>=17)"
        c_m_hc17, bm17, _, _ = hc_m15(pc, 17)
        if c_m_hc17 < best_m:
            best_m, best_m_lbl = c_m_hc17, f"HC(>=17, p={bm17})"
        for K in [19, 21, 23, 25]:
            e_m = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
            c_mid = psd30(e_mixed, e_m)
            c_tail, bmk, _, _ = hc_m15(pc, K)
            if c_mid + c_tail < best_m:
                best_m, best_m_lbl = c_mid + c_tail, f"split K={K} (p={bmk})"

        cand_split = best_p + best_m
        best_sec = min(c_whole_psd, cand_split)
        C_d15_b41_by_pc[pc] = best_sec
        print(
            f"  pc={pc}: whole PSD={fmt30(c_whole_psd)} | "
            f"pure({best_p_lbl})={fmt30(best_p)} + mixed({best_m_lbl})={fmt30(best_m)} = {fmt30(cand_split)} "
            f"-> BEST={fmt30(best_sec)}"
        )

    C_d15_b41 = C_d15_b41_by_pc[1] + C_d15_b41_by_pc[3]

    # =========================================================================
    # 3. REPLAY BATCH 39 BASELINE & ASSEMBLE FULL BATCH 41 BETA = 1 LEDGER
    # =========================================================================
    E_le12 = P30(".020961746454")
    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    B39_D14_INC = P30(".012666838750")
    B39_D16_INC = P30(".032721104951")
    CAP = P30(".014634589613")

    B34_C_le12 = P30(".009581767980")
    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B34_C_d15 = P30(".014846365511")
    B34_C_d16 = P30(".007759663995")

    # Sanity check: replay Batch 39 baseline
    E_le16_b39_hyb = E_le12 + B37_D13_INC_HYB + B39_D14_INC + B30_D15_INC_HYB + B39_D16_INC
    C_b39_tot = B34_C_le12 + B37_C_d13 + B39_C_d14 + B34_C_d15 + B34_C_d16
    FULL_B39_CHECK = E_le16_b39_hyb + E_ge17 + 2 * C_b39_tot
    B39_FULL_HYB = P30(".249932972032")
    B39_FULL_CONS = P30(".250105093660")
    assert 0 <= FULL_B39_CHECK - B39_FULL_HYB <= 10 * 10 ** 18, f"B39 replay mismatch: {fmt30(FULL_B39_CHECK)}"

    # Batch 41 exact full ledger!
    E_le16_b41_hyb = E_le12 + B37_D13_INC_HYB + B39_D14_INC + D15_INC_HYB + B39_D16_INC
    E_le16_b41_cons = E_le12 + B37_D13_INC_CONS + B39_D14_INC + D15_INC_CONS + B39_D16_INC
    C_b41_tot = B34_C_le12 + B37_C_d13 + B39_C_d14 + C_d15_b41 + B34_C_d16
    C_b41_2way = 2 * C_b41_tot

    FULL_B41_HYB = E_le16_b41_hyb + E_ge17 + C_b41_2way
    FULL_B41_CONS = E_le16_b41_cons + E_ge17 + C_b41_2way

    B15_FULL = P30("1.733382672259")

    print("\n" + "=" * 96)
    print("FINAL BATCH 41 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 96)
    print(f"  Batch 39 baseline replay check:      {fmt30(FULL_B39_CHECK)} (vs B39 0.249932972032, diff=+{fmt30(FULL_B39_CHECK - B39_FULL_HYB)})")
    print(f"  D<=11 (Dot provisional):             {fmt30(P30('.014396635984'))}")
    print(f"  D12 (mixed12 + pure12 B19):          {fmt30(P30('.006565110470'))}")
    print(f"  D13 (B17 pure13 + B37 mixed13):      {fmt30(B37_D13_INC_HYB)}  (cons D9: {fmt30(B37_D13_INC_CONS)})")
    print(f"  D14 (B22 pure14 + B39 mixed14):      {fmt30(B39_D14_INC)}")
    print(f"  D15 (B30 pure15 + B41 mixed15):      {fmt30(D15_INC_HYB)}  (cons D9: {fmt30(D15_INC_CONS)}) [was B30: 0.040119112565]")
    print(f"  D16 (B34 direct + B39 D14 prop):     {fmt30(B39_D16_INC)}")
    print(f"  Subtotal E(D<=16) [hyb D9]:          {fmt30(E_le16_b41_hyb)}  (cons D9: {fmt30(E_le16_b41_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:              {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 41]:        {fmt30(C_b41_2way)}  (was B39: {fmt30(2 * C_b39_tot)})")
    print(f"    of which 2*C(D15, >=17_odd):       {fmt30(2 * C_d15_b41)}  (was B34/B39: {fmt30(2 * B34_C_d15)}, {B34_C_d15 / C_d15_b41:.2f}x cut, saving -{fmt30(2 * (B34_C_d15 - C_d15_b41))})")
    print("  --------------------------------------------------------------------------------")
    print(f"  BATCH 39 FULL TOTAL (hyb D9):        {fmt30(B39_FULL_HYB)}  ({B39_FULL_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 41 FULL TOTAL (hyb D9):        {fmt30(FULL_B41_HYB)}  ({FULL_B41_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 41 FULL TOTAL (cons D9):       {fmt30(FULL_B41_CONS)}  ({FULL_B41_CONS / CAP:.2f}x cap)")
    print(f"  Savings vs Batch 39 (hyb D9):       -{fmt30(B39_FULL_HYB - FULL_B41_HYB)}  (-{(B39_FULL_HYB - FULL_B41_HYB) / B39_FULL_HYB * 100:.2f}%)")
    print(f"  Savings vs Batch 39 (cons D9):      -{fmt30(B39_FULL_CONS - FULL_B41_CONS)}  (-{(B39_FULL_CONS - FULL_B41_CONS) / B39_FULL_CONS * 100:.2f}%)")
    print(f"  Cumulative cut vs Batch 15 (1.73):  -{(B15_FULL - FULL_B41_HYB) / B15_FULL * 100:.2f}%")
    print(f"  Dot's sufficient cap:                {fmt30(CAP)}")


if __name__ == "__main__":
    main()
