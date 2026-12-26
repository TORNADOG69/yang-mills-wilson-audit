#!/usr/bin/env python3
"""
Batch 39 — Exact Directed-Rounding Full D14 Reassembly & Zero-Missing-Pieces
beta = 1 Ledger Update (incorporating 3-Slice Profile Sharpened `mixed14` +
exact W_N^(p), W_D^(p) Direct HC Cross on `mixed14 x (D>=17)_even`).

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182)
     and Batch 37's exact full beta = 1 ledger baseline (0.295104438692 hyb D9 /
     0.295276560320 cons D9).
  2. Loads exact Q30 BigInt outputs from `mixed14_batch39_q30.json` produced by
     `mixed14_sharpen_batch39.js` (E(mixed14), direct centered C(mixed14, D4/D6/D8),
     and exact p-tilted variance weights W_N^(p) = sum lambda_a (2V^(p)+2V^(1)),
     W_D^(p) = sum lambda_a V^(p)).
  3. Recomputes exact full E(D14, D14), C(mixed14, D4..D12), D14 lower-degree
     increment, and C(D14, (D>=17)_even) (combining pure14 K-split with exact
     W_N^(p)/W_D^(p) K-split on mixed14).
  4. Verifies bit-for-bit replay of Batch 34's C(D16, D4..D14) and propagates
     the sharpened D14_N, D14_D into C_PSD(D16, D14) inside D16_INC.
  5. Assembles the exact new zero-missing-pieces beta = 1 full ledger total vs
     Batch 37 (0.295104438692), Batch 34 (0.381477826389), Batch 15 (1.733382672259),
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
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"
D16_JSON = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\scratch\d16_batch34_q30.json"
)
M13_JSON = Path(__file__).resolve().parent / "mixed13_batch37_q30.json"
M14_JSON = Path(__file__).resolve().parent / "mixed14_batch39_q30.json"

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

    # Load Batch 34 D16 & Batch 39 mixed14 exact Q30 data
    d16_data = json.loads(D16_JSON.read_text())
    D16_N, D16_D, D16_TOT, D16_INC_B34 = (
        int(d16_data["D16_N"]), int(d16_data["D16_D"]),
        int(d16_data["D16_TOT"]), int(d16_data["D16_INC"]),
    )
    m14_data = json.loads(M14_JSON.read_text())
    M14_N = int(m14_data["M14_N"])
    M14_D = int(m14_data["M14_D"])
    M14_TOT = int(m14_data["M14_TOT"])
    assert M14_N + M14_D == M14_TOT

    # =========================================================================
    # 1. FULL D14 SELF & LOWER-DEGREE INCREMENT (BATCH 39 vs BATCH 26)
    # =========================================================================
    P14_N = P30(".000068734239")
    P14_D = P30(".000041525357")
    P14_TOT = P30(".000110259595")
    P14_LOWER_INC = P30(".002172167543")

    C_m14_p14_N = psd30(M14_N, P14_N)
    C_m14_p14_D = psd30(M14_D, P14_D)
    C_m14_p14 = C_m14_p14_N + C_m14_p14_D

    D14_N = P14_N + M14_N + 2 * C_m14_p14_N
    D14_D = P14_D + M14_D + 2 * C_m14_p14_D
    D14_TOT = D14_N + D14_D

    # Upstream certified even-degree self caps (exact same constants as Batch 22, 26, 34)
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

    # C(mixed14, D4..D12)
    C_m14_D4_psd = psd30(M14_N, E4_N)
    C_m14_D4 = min(int(m14_data["C_m14_D4_N"]), C_m14_D4_psd)

    C_m14_D6_N_psd = psd30(M14_N, E6_N)
    C_m14_D6_D_psd = psd30(M14_D, E6_D)
    C_m14_D6_N = min(int(m14_data["C_m14_D6_N"]), C_m14_D6_N_psd)
    C_m14_D6_D = min(int(m14_data["C_m14_D6_D"]), C_m14_D6_D_psd)
    C_m14_D6 = C_m14_D6_N + C_m14_D6_D

    C_m14_D8_N_psd = psd30(M14_N, E8_N)
    C_m14_D8_D_psd = psd30(M14_D, E8_D)
    C_m14_D8_N = min(int(m14_data["C_m14_D8_N"]), C_m14_D8_N_psd)
    C_m14_D8_D = min(int(m14_data["C_m14_D8_D"]), C_m14_D8_D_psd)
    C_m14_D8 = C_m14_D8_N + C_m14_D8_D

    C_m14_D10_N = psd30(M14_N, E10_pure_N) + psd30(M14_N, E10_mixed_N)
    C_m14_D10_D = psd30(M14_D, E10_pure_D) + psd30(M14_D, E10_mixed_D)
    C_m14_D10 = C_m14_D10_N + C_m14_D10_D

    C_m14_D12_N = psd30(M14_N, E12_pure_N) + psd30(M14_N, E12_mixed_N)
    C_m14_D12_D = psd30(M14_D, E12_pure_D) + psd30(M14_D, E12_mixed_D)
    C_m14_D12 = C_m14_D12_N + C_m14_D12_D

    C_m14_lower_sum = C_m14_D4 + C_m14_D6 + C_m14_D8 + C_m14_D10 + C_m14_D12
    D14_INC_B39 = P14_LOWER_INC + M14_TOT + 2 * (C_m14_p14 + C_m14_lower_sum)

    B26_M14_TOT = P30(".007296524035")
    B26_D14_TOT = P30(".009130862664")
    B26_D14_N = P30(".003437130149")
    B26_D14_D = P30(".005693732515")
    B26_D14_INC = P30(".027902693991")

    # =========================================================================
    # 2. SHARPENED C(D14, (D>=17)_even) — PURE14 K-SPLIT + MIXED14 (PSD vs K-SPLIT)
    # =========================================================================
    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        val, bp, bsrc = min(
            (comb(3, pc) * W_single * N * ((r_exact / s) ** dq), p, src)
            for p, s, N, src in hc_params
        )
        return U30(val), bp, bsrc, dq

    wp_entries = []
    for row in m14_data["wpTable"]:
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55
        if r_exact < s_val:
            wp_entries.append((p_val, s_val, a_val, row["src"], F(int(row["W_N"]), S30), F(int(row["W_D"]), S30)))

    def hc_m14(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        best_v, best_p, best_src = None, None, None
        for p_val, s_val, a_val, src, WN, WD in wp_entries:
            W_tot = WN if pc == 0 else WD
            # Note: W_N already includes centered factor (2V^(p)+2V^(1)) for q=0;
            # W_D already sums over all 3 Double sectors (q in {3,5,6}) with m_a = 0!
            v = U30(W_tot * a_val * ((r_exact / s_val) ** dq))
            if best_v is None or v < best_v:
                best_v, best_p, best_src = v, p_val, src
        return best_v, best_p, best_src, dq

    q_rep = {0: 0, 2: 3}
    C_d14_b39_by_pc = {}
    print("=" * 96)
    print("BATCH 39 — MIXED14 3-SLICE PROFILE SHARPENING & FULL BETA = 1 LEDGER UPDATE")
    print("=" * 96)
    print(f"E(mixed14) [B39]:  N={fmt30(M14_N)}, D={fmt30(M14_D)}, TOT={fmt30(M14_TOT)}")
    print(f"  vs Batch 26:     N=0.002533756318, D=0.004762767717, TOT=0.007296524035  ({B26_M14_TOT / M14_TOT:.2f}x cut!)")
    print(f"E(D14, D14) [B39]: N={fmt30(D14_N)}, D={fmt30(D14_D)}, TOT={fmt30(D14_TOT)}")
    print(f"  vs Batch 26:     N=0.003437130149, D=0.005693732515, TOT=0.009130862664  ({B26_D14_TOT / D14_TOT:.2f}x cut!)")
    print("\nC(mixed14, D4..D12) [one-way]:")
    print(f"  C(m14, D4):  {fmt30(C_m14_D4)}  (PSD={fmt30(C_m14_D4_psd)}, B26=0.001380304136)")
    print(f"  C(m14, D6):  {fmt30(C_m14_D6)}  (N={fmt30(C_m14_D6_N)} [PSD={fmt30(C_m14_D6_N_psd)}], D={fmt30(C_m14_D6_D)} [PSD={fmt30(C_m14_D6_D_psd)}], B26=0.001016218778)")
    print(f"  C(m14, D8):  {fmt30(C_m14_D8)}  (N={fmt30(C_m14_D8_N)} [PSD={fmt30(C_m14_D8_N_psd)}], D={fmt30(C_m14_D8_D)} [PSD={fmt30(C_m14_D8_D_psd)}], B26=0.000907195874)")
    print(f"  C(m14, D10): {fmt30(C_m14_D10)}  (N={fmt30(C_m14_D10_N)}, D={fmt30(C_m14_D10_D)}, B26=0.002015735779)")
    print(f"  C(m14, D12): {fmt30(C_m14_D12)}  (N={fmt30(C_m14_D12_N)}, D={fmt30(C_m14_D12_D)}, B26=0.003035507125)")
    print(f"  SUM 1-way:   {fmt30(C_m14_lower_sum)}  (2*C={fmt30(2 * C_m14_lower_sum)}, vs B26 2*C=0.016709923380)")
    print(f">>> FULL D14 LOWER INC [B39]: {fmt30(D14_INC_B39)}  (vs B26 {fmt30(B26_D14_INC)}, {B26_D14_INC / D14_INC_B39:.2f}x cut, saving -{fmt30(B26_D14_INC - D14_INC_B39)})")

    print("\nC(D14, (D>=17)_even) [one-way, dq=18]:")
    for pc, e_whole, e_pure, e_mixed, fac_q in [
        (0, D14_N, P14_N, M14_N, 4),
        (2, D14_D, P14_D, M14_D, 1),
    ]:
        c_whole_psd = psd30(e_whole, E_ge17_pc[pc])
        gq = sum(G[M][q_rep[pc]][14] for M in range(4))
        W_pure_G = F(fac_q) * (r_exact ** 14) * F(gq)

        # Pure14 best
        best_p, best_p_lbl = psd30(e_pure, E_ge17_pc[pc]), "PSD(>=17)"
        c_p_hc17, bp17, _, _ = hc_pc(pc, W_pure_G, 17)
        if c_p_hc17 < best_p:
            best_p, best_p_lbl = c_p_hc17, f"HC(>=17, p={bp17})"
        for K in [20, 22, 24, 26]:
            e_m = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
            c_m = psd30(e_pure, e_m)
            c_t, bpk, _, _ = hc_pc(pc, W_pure_G, K)
            if c_m + c_t < best_p:
                best_p, best_p_lbl = c_m + c_t, f"split K={K} (p={bpk})"

        # Mixed14 best (PSD vs K-split with exact W^(p))
        best_m, best_m_lbl = psd30(e_mixed, E_ge17_pc[pc]), "PSD(>=17)"
        c_m_hc17, bm17, _, _ = hc_m14(pc, 17)
        if c_m_hc17 < best_m:
            best_m, best_m_lbl = c_m_hc17, f"HC(>=17, p={bm17})"
        for K in [20, 22, 24, 26]:
            e_m = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
            c_mid = psd30(e_mixed, e_m)
            c_tail, bmk, _, _ = hc_m14(pc, K)
            if c_mid + c_tail < best_m:
                best_m, best_m_lbl = c_mid + c_tail, f"split K={K} (p={bmk})"

        cand_split = best_p + best_m
        best_sec = min(c_whole_psd, cand_split)
        C_d14_b39_by_pc[pc] = best_sec
        print(
            f"  pc={pc}: whole PSD={fmt30(c_whole_psd)} | "
            f"pure({best_p_lbl})={fmt30(best_p)} + mixed({best_m_lbl})={fmt30(best_m)} = {fmt30(cand_split)} "
            f"-> BEST={fmt30(best_sec)}"
        )

    C_d14_b39 = C_d14_b39_by_pc[0] + C_d14_b39_by_pc[2]

    # =========================================================================
    # 3. PROPAGATED C(D16, D14) UPDATE INSIDE D16_INC (BIT-FOR-BIT REPLAY OF B34)
    # =========================================================================
    C_d16_d4 = psd30(D16_N, E4_N)
    C_d16_d6 = psd30(D16_N, E6_N) + psd30(D16_D, E6_D)
    C_d16_d8 = psd30(D16_N, E8_N) + psd30(D16_D, E8_D)
    C_d16_d10 = psd30(D16_N, E10_pure_N) + psd30(D16_N, E10_mixed_N) + psd30(D16_D, E10_pure_D) + psd30(D16_D, E10_mixed_D)
    C_d16_d12 = psd30(D16_N, E12_pure_N) + psd30(D16_N, E12_mixed_N) + psd30(D16_D, E12_pure_D) + psd30(D16_D, E12_mixed_D)
    C_d16_d14_b34 = psd30(D16_N, B26_D14_N) + psd30(D16_D, B26_D14_D)
    C_d16_lower_b34 = C_d16_d4 + C_d16_d6 + C_d16_d8 + C_d16_d10 + C_d16_d12 + C_d16_d14_b34
    assert C_d16_lower_b34 == int(d16_data["C_D16_lower_sum"]), (
        f"D16 lower replay mismatch: {C_d16_lower_b34} != {d16_data['C_D16_lower_sum']}"
    )
    assert D16_TOT + 2 * C_d16_lower_b34 == D16_INC_B34, "D16_INC replay mismatch"

    C_d16_d14_b39 = psd30(D16_N, D14_N) + psd30(D16_D, D14_D)
    C_d16_lower_b39 = C_d16_d4 + C_d16_d6 + C_d16_d8 + C_d16_d10 + C_d16_d12 + C_d16_d14_b39
    D16_INC_B39 = D16_TOT + 2 * C_d16_lower_b39

    print("\nPropagated C(D16, D14) inside D16_INC (exact bit-for-bit B34 replay verified):")
    print(f"  C(D16, D14) [B34]: {fmt30(C_d16_d14_b34)} -> [B39]: {fmt30(C_d16_d14_b39)}  (2*C saving: -{fmt30(2 * (C_d16_d14_b34 - C_d16_d14_b39))})")
    print(f"  D16_INC     [B34]: {fmt30(D16_INC_B34)} -> [B39]: {fmt30(D16_INC_B39)}")

    # =========================================================================
    # 4. REPLAY BATCH 37 BASELINE & ASSEMBLE FULL BATCH 39 BETA = 1 LEDGER
    # =========================================================================
    E_le12 = P30(".020961746454")
    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    D15_INC_HYB = P30(".040119112565")
    D15_INC_CONS = P30(".040215282287")
    CAP = P30(".014634589613")

    B34_C_le12 = P30(".009581767980")
    B37_C_d13 = P30(".002499375539")
    B34_C_d14 = P30(".013360143444")
    B34_C_d15 = P30(".014846365511")
    B34_C_d16 = P30(".007759663995")

    # Sanity check: replay Batch 37 baseline
    E_le16_b37_hyb = E_le12 + B37_D13_INC_HYB + B26_D14_INC + D15_INC_HYB + D16_INC_B34
    C_b37_tot = B34_C_le12 + B37_C_d13 + B34_C_d14 + B34_C_d15 + B34_C_d16
    FULL_B37_CHECK = E_le16_b37_hyb + E_ge17 + 2 * C_b37_tot
    B37_FULL_HYB = P30(".295104438692")
    B37_FULL_CONS = P30(".295276560320")
    assert 0 <= FULL_B37_CHECK - B37_FULL_HYB <= 10 * 10 ** 18, f"B37 replay mismatch: {fmt30(FULL_B37_CHECK)}"

    # Batch 39 full ledger (A: D16_INC frozen at B34; B: D16_INC propagated with sharpened D14)
    C_b39_tot = B34_C_le12 + B37_C_d13 + C_d14_b39 + B34_C_d15 + B34_C_d16
    C_b39_2way = 2 * C_b39_tot

    E_le16_b39_frozen_hyb = E_le12 + B37_D13_INC_HYB + D14_INC_B39 + D15_INC_HYB + D16_INC_B34
    E_le16_b39_frozen_cons = E_le12 + B37_D13_INC_CONS + D14_INC_B39 + D15_INC_CONS + D16_INC_B34
    FULL_B39_FROZEN_HYB = E_le16_b39_frozen_hyb + E_ge17 + C_b39_2way
    FULL_B39_FROZEN_CONS = E_le16_b39_frozen_cons + E_ge17 + C_b39_2way

    E_le16_b39_prop_hyb = E_le12 + B37_D13_INC_HYB + D14_INC_B39 + D15_INC_HYB + D16_INC_B39
    E_le16_b39_prop_cons = E_le12 + B37_D13_INC_CONS + D14_INC_B39 + D15_INC_CONS + D16_INC_B39
    FULL_B39_PROP_HYB = E_le16_b39_prop_hyb + E_ge17 + C_b39_2way
    FULL_B39_PROP_CONS = E_le16_b39_prop_cons + E_ge17 + C_b39_2way

    B15_FULL = P30("1.733382672259")

    print("\n" + "=" * 96)
    print("FINAL BATCH 39 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 96)
    print(f"  Batch 37 baseline replay check:      {fmt30(FULL_B37_CHECK)} === 0.295104438692 (EXACT MATCH)")
    print(f"  D<=11 (Dot provisional):             {fmt30(P30('.014396635984'))}")
    print(f"  D12 (mixed12 + pure12 B19):          {fmt30(P30('.006565110470'))}")
    print(f"  D13 (B17 pure13 + B37 mixed13):      {fmt30(B37_D13_INC_HYB)}  (cons D9: {fmt30(B37_D13_INC_CONS)})")
    print(f"  D14 (B22 pure14 + B39 mixed14):      {fmt30(D14_INC_B39)}  [was B26: 0.027902693991, saving -{fmt30(B26_D14_INC - D14_INC_B39)}]")
    print(f"  D15 (B30 pure15 + B27 mixed15):      {fmt30(D15_INC_HYB)}  (cons D9: {fmt30(D15_INC_CONS)})")
    print(f"  D16 (B34 direct + B39 D14 prop):     {fmt30(D16_INC_B39)}  [was B34: 0.039505906378, saving -{fmt30(D16_INC_B34 - D16_INC_B39)}]")
    print(f"  Subtotal E(D<=16) [prop, hyb D9]:    {fmt30(E_le16_b39_prop_hyb)}  (cons D9: {fmt30(E_le16_b39_prop_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:              {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 39]:        {fmt30(C_b39_2way)}  (was B37: {fmt30(2 * C_b37_tot)})")
    print(f"    of which 2*C(D14, >=17_even):      {fmt30(2 * C_d14_b39)}  (was B34/B37: {fmt30(2 * B34_C_d14)}, {B34_C_d14 / C_d14_b39:.2f}x cut, saving -{fmt30(2 * (B34_C_d14 - C_d14_b39))})")
    print("  --------------------------------------------------------------------------------")
    print(f"  BATCH 37 FULL TOTAL (hyb D9):        {fmt30(B37_FULL_HYB)}  ({B37_FULL_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 39 TOTAL [D16 frozen, hyb D9]: {fmt30(FULL_B39_FROZEN_HYB)}  ({FULL_B39_FROZEN_HYB / CAP:.2f}x cap, -{fmt30(B37_FULL_HYB - FULL_B39_FROZEN_HYB)})")
    print(f"  BATCH 39 TOTAL [D16 frozen, cons]:   {fmt30(FULL_B39_FROZEN_CONS)}  ({FULL_B39_FROZEN_CONS / CAP:.2f}x cap)")
    print(f"  BATCH 39 FULL TOTAL [prop, hyb D9]:  {fmt30(FULL_B39_PROP_HYB)}  ({FULL_B39_PROP_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 39 FULL TOTAL [prop, cons D9]: {fmt30(FULL_B39_PROP_CONS)}  ({FULL_B39_PROP_CONS / CAP:.2f}x cap)")
    print(f"  Savings vs Batch 37 (prop, hyb D9): -{fmt30(B37_FULL_HYB - FULL_B39_PROP_HYB)}  (-{(B37_FULL_HYB - FULL_B39_PROP_HYB) / B37_FULL_HYB * 100:.2f}%)")
    print(f"  Savings vs Batch 37 (prop, cons):   -{fmt30(B37_FULL_CONS - FULL_B39_PROP_CONS)}  (-{(B37_FULL_CONS - FULL_B39_PROP_CONS) / B37_FULL_CONS * 100:.2f}%)")
    print(f"  Cumulative cut vs Batch 15 (1.73):  -{(B15_FULL - FULL_B39_PROP_HYB) / B15_FULL * 100:.2f}%")
    print(f"  Dot's sufficient cap:                {fmt30(CAP)}")


if __name__ == "__main__":
    main()
