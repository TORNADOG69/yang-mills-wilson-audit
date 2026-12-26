#!/usr/bin/env python3
"""
Batch 34 — Direct Hypercontractive Cross on D<=16 x D>=17 + Complete Zero-Missing-Pieces
beta = 1 Ledger Assembly (incorporating Direct BigInt D16 Bound).

Clean-room exact directed-rounding (fractions.Fraction + integer ceil_isqrt, scale S = 10^30,
output ceilings in 10^-12, zero floating-point arithmetic in any bound) script that:
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182),
     computes exact E(D>=17) and HG(D16) by center sector, and replays the exact
     Batch 29 + Batch 30 combined baseline (0.484137920623 hyb D9 / 0.484310042251 cons D9).
  2. Loads the exact Q30 BigInt D16 bounds produced by `d16_directed_bound_batch34.js`
     (unified E(D16, D16), pure16/mixed16 breakdown across direct pressure points, and
     D16 lower-degree increment D16_INC = E(D16, D16) + 2*C(D16, D4..D14)).
  3. Sharpens C(D<=16, D>=17) across all 5 blocks:
       - Block 1: C(D<=12, D>=17) via direct HC (d_q = 18 even, d_q = 17 odd) + per-degree
                  min(HC, PSD, K-split) in non-neutral sectors (m_a = 0 identically).
       - Block 2: C(D13, (D>=17)_odd) via pure13 K-split + mixed13 sector PSD.
       - Block 3: C(D14, (D>=17)_even) via pure14 K-split + mixed14 sector PSD (now crossing
                  the 5.0x smaller (D>=18)_even tail).
       - Block 4: C(D15, (D>=17)_odd) using Batch 30 sharpened pure15 + Batch 27 mixed15.
       - Block 5: C(D16, (D>=17)_even) comparing whole sector PSD against exact pure16 U mixed16
                  split with exact N_p-free HC cancellation on pure16:
                    Double (q=3,5,6, m_a=0):  C_HC^(p)(pure16_D, >=18_D) <= (r/s)^2 * E_HG^(p)(pure16_D),
                    Neutral (q=0, fac=4):     C_HC^(p)(pure16_N, >=18_N) <= 4*(r/s)^2 * E_HG^(p)(pure16_N).
  4. Outputs the exact new zero-missing-pieces beta = 1 full ledger total (hybrid D9 and
     conservative D9) vs. Batch 30 (0.484137920623) and Dot's cap (0.014634589613).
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

Q_SQRT = 10 ** 42   # Exact rational sqrt ceiling precision
S18 = 10 ** 18      # Dot's JSON scale
S30 = 10 ** 30      # Exact internal directed-rounding scale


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
    """Exact lower and upper rational bounds for modified Bessel I_n(b)."""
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
        assert s ** 81 <= (p - 1) ** 55, f"HC guard failed for p={p}, s={s} ({src})"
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

    # =========================================================================
    # 1. REPLAY DOT E(D>=16), COMPUTE E(D>=17) & HG(D16), LOAD EXACT D16 Q30
    # =========================================================================
    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    E_ge16 = sum(sec_ge16)
    DOT_GE16 = 143982203939565372038128425182
    assert E_ge16 == DOT_GE16, f"E_ge16 mismatch: {E_ge16} != {DOT_GE16}"
    E_ge16_pc = group_by_pc(sec_ge16)

    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_by_pc(sec_ge17)
    assert E_ge17_pc[1] == E_ge16_pc[1] and E_ge17_pc[3] == E_ge16_pc[3], "odd tail invariance failed"

    sec_hg_d16 = eval_deg((16,), False)
    HG_D16_pc = group_by_pc(sec_hg_d16)
    HG_D16_TOT = sum(sec_hg_d16)

    d16_data = json.loads(D16_JSON.read_text())
    D16_N = int(d16_data["D16_N"])
    D16_D = int(d16_data["D16_D"])
    D16_TOT = int(d16_data["D16_TOT"])
    D16_INC = int(d16_data["D16_INC"])
    assert D16_N + D16_D == D16_TOT

    # Upstream certified constants (at S = 10^30)
    E_le12 = P30(".020961746454")
    D13_INC_HYB = P30(".046999744227")
    D13_INC_CONS = P30(".047075696133")
    D14_INC = P30(".027902693991")
    # Batch 30 sharpened D15 increment
    D15_INC_HYB = P30(".040119112565")
    D15_INC_CONS = P30(".040215282287")

    E_le15_hyb = E_le12 + D13_INC_HYB + D14_INC + D15_INC_HYB
    E_le15_cons = E_le12 + D13_INC_CONS + D14_INC + D15_INC_CONS
    E_le16_hyb = E_le15_hyb + D16_INC
    E_le16_cons = E_le15_cons + D16_INC
    CAP = P30(".014634589613")

    # Upstream sector self caps
    D13_S, D13_T = P30(".012462558126"), P30(".002151915127")
    P13_S, P13_T = P30(".000083750556"), P30(".000012279079")
    M13_S, M13_T = P30(".010503030755"), P30(".001839087849")

    D14_N, D14_D = P30(".003437130149"), P30(".005693732515")
    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = P30(".002533756318"), P30(".004762767717")

    # Batch 30 sharpened D15 & pure15 + Batch 27 mixed15
    D15_S, D15_T = P30(".004064962304"), P30(".000924421179")
    P15_S, P15_T = P30(".000047649092"), P30(".000010191468")
    M15_S, M15_T = P30(".003232402871"), P30(".000740486831")

    B30_FULL_HYB = P30(".484137920623")
    B30_FULL_CONS = P30(".484310042251")
    B30_CROSS_2WAY = P30(".204172419446")

    print("=" * 96)
    print("BATCH 34: DIRECT D16 BOUND + DIRECT HC CROSS ON D<=16 x D>=17 (EXACT S=10^30, CEIL12)")
    print("=" * 96)
    print(f"Replay check E(D>=16) exact S30: {E_ge16} === Dot {DOT_GE16} (EXACT MATCH)")
    print(f"Exact E(D>=17):                  {fmt30(E_ge17)}  (N={fmt30(E_ge17_pc[0])}, S={fmt30(E_ge17_pc[1])}, D={fmt30(E_ge17_pc[2])}, T={fmt30(E_ge17_pc[3])})")
    print(f"Tail drop E(D>=16) -> E(D>=17): -{fmt30(E_ge16 - E_ge17)}  (even tail: {fmt30(E_ge16_pc[0]+E_ge16_pc[2])} -> {fmt30(E_ge17_pc[0]+E_ge17_pc[2])}, {(E_ge16_pc[0]+E_ge16_pc[2])/(E_ge17_pc[0]+E_ge17_pc[2]):.2f}x drop)")
    print(f"Coarse HG(D16):                  {fmt30(HG_D16_TOT)}  (N={fmt30(HG_D16_pc[0])}, D={fmt30(HG_D16_pc[2])})")
    print(f"Direct BigInt E(D16, D16):       {fmt30(D16_TOT)}  (N={fmt30(D16_N)}, D={fmt30(D16_D)})  [{HG_D16_TOT / D16_TOT:.2f}x smaller than HG(D16)!]")
    print(f"Direct BigInt D16_INC:           {fmt30(D16_INC)}  (self={fmt30(D16_TOT)} + 2*C_lower={fmt30(D16_INC - D16_TOT)})")

    # =========================================================================
    # 2. BLOCK 1: C(D<=12, D>=17) — DIRECT HC + PER-DEGREE MIN(HC, PSD, K-SPLIT)
    # =========================================================================
    print("\n" + "=" * 96)
    print("BLOCK 1: C(D<=12, D>=17) — DIRECT HC (d_q=18 EVEN, d_q=17 ODD) + PER-DEGREE K-SPLITS")
    print("=" * 96)

    j_pin = json.loads((Z745 / "actual-low-pin.json.out").read_text().splitlines()[-1])
    assert int(j_pin["scale"]) == S18
    P2 = {(int(d), q): F(x, S18) for d, v in j_pin["P2"].items() for q, x in enumerate(v)}
    A_lo = F(".117410")

    p2_12 = [sum(P2.get((d, q), F(0)) for d in range(3, 13)) for q in range(4)]
    W_12 = [p2_12[q] + A_lo + 2 * ru_exact(p2_12[q] * A_lo) if q == 0 else p2_12[q] for q in range(4)]

    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        val, bp, bsrc = min(
            (comb(3, pc) * W_single * N * ((r_exact / s) ** dq), p, src)
            for p, s, N, src in hc_params
        )
        return U30(val), bp, bsrc, dq

    # Certified D<=12 per-degree per-sector self caps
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

    E3_S = P30(".005201613630")
    E5_S = P30(".000251898627")
    E7_S = combine30(P30(".000036169235"), P30(".000068879415"), P30(".000002858439"), P30(".000013951326"))
    E9_S, E9_T = P30(".000321623376"), P30(".000063866617")
    E11_ns_S, E11_ns_T = P30(".000124284236533"), P30(".000007474732286")
    E11_s_S, E11_s_T = P30(".000003000955"), P30(".000000652843")
    E11_pure_S = E11_ns_S + E11_s_S + 2 * min(psd30(E11_s_S, E11_ns_S), P30(".000015336097"))
    E11_pure_T = E11_ns_T + E11_s_T + 2 * min(psd30(E11_s_T, E11_ns_T), P30(".000001143962"))
    E11_mixed_S, E11_mixed_T = P30(".000075127317"), P30(".000001173299")

    hc12_by_pc = {pc: hc_pc(pc, W_12[pc], 17) for pc in range(4)}
    C_le12_hc_unsplit = sum(hc12_by_pc[pc][0] for pc in range(4))
    C_le12_psd_whole = psd30(E_le12, E_ge17)
    print(f"Whole PSD(D<=12, D>=17) [1-way]:          {fmt30(C_le12_psd_whole)}  (2*C = {fmt30(2 * C_le12_psd_whole)})")
    print(f"Direct HC_full(D<=12, D>=17) [1-way]:     {fmt30(C_le12_hc_unsplit)}  (2*C = {fmt30(2 * C_le12_hc_unsplit)})")
    sec_labels = ["Neutral (q=0, d>=18)", "Single  (q=1,2,4, d>=17)", "Double  (q=3,5,6, d>=18)", "Triple  (q=7, d>=17)"]
    for pc in range(4):
        val, bp, bsrc, dq = hc12_by_pc[pc]
        print(f"  {sec_labels[pc]:<26s}: {fmt30(val)}  (opt p={bp}, {bsrc}, dq={dq})")

    le12_deg_caps = {
        1: {3: [E3_S], 5: [E5_S], 7: [E7_S], 9: [E9_S], 11: [E11_pure_S, E11_mixed_S]},
        2: {6: [E6_D], 8: [E8_D], 10: [E10_pure_D, E10_mixed_D], 12: [E12_pure_D, E12_mixed_D]},
        3: {9: [E9_T], 11: [E11_pure_T, E11_mixed_T]},
    }
    C_le12_opt_by_pc = {0: hc12_by_pc[0][0]}
    for pc in [1, 2, 3]:
        tot_pc = 0
        ks_try = [20, 22, 24, 26] if pc % 2 == 0 else [19, 21, 23, 25]
        for d, caps in le12_deg_caps[pc].items():
            c_hc, bp, _, _ = hc_pc(pc, P2[d, pc], 17)
            c_psd = sum(psd30(e, E_ge17_pc[pc]) for e in caps)
            best_d, best_lbl = c_hc, f"HC(>=17, p={bp})"
            if c_psd < best_d:
                best_d, best_lbl = c_psd, "PSD(>=17)"
            for K in ks_try:
                sec_m = eval_deg(tuple(range(17, K)), False)
                e_m = group_by_pc(sec_m)[pc]
                c_m = sum(psd30(e, e_m) for e in caps)
                c_t, bpk, _, _ = hc_pc(pc, P2[d, pc], K)
                if c_m + c_t < best_d:
                    best_d, best_lbl = c_m + c_t, f"split K={K} (p={bpk})"
            tot_pc += best_d
            if best_d < c_hc:
                print(f"  pc={pc}, D{d:2d}: HC={fmt30(c_hc)} | PSD={fmt30(c_psd)} | BEST={fmt30(best_d)} [{best_lbl}]")
        C_le12_opt_by_pc[pc] = tot_pc
    C_le12_best = sum(C_le12_opt_by_pc.values())
    print(f">>> BEST C(D<=12, D>=17) [1-way]: {fmt30(C_le12_best)}  (2*C = {fmt30(2 * C_le12_best)}, vs B29 0.064053643165)")

    # =========================================================================
    # 3. BLOCKS 2, 3, 4: C(D13, >=17), C(D14, >=17), C(D15, >=17)
    # =========================================================================
    print("\n" + "=" * 96)
    print("BLOCKS 2, 3, 4: C(D13, >=17_odd), C(D14, >=17_even), C(D15, >=17_odd)")
    print("=" * 96)

    q_rep = {0: 0, 1: 1, 2: 3, 3: 7}

    def eval_pure_plus_mixed(name, d, sector_specs):
        tot_psd = 0
        tot_best = 0
        for pc, e_whole, e_pure, e_mixed, fac_q, ks_try in sector_specs:
            c_whole_psd = psd30(e_whole, E_ge17_pc[pc])
            c_pure_psd = psd30(e_pure, E_ge17_pc[pc])
            c_mixed_psd = psd30(e_mixed, E_ge17_pc[pc])
            tot_psd += c_whole_psd

            gq = sum(G[M][q_rep[pc]][d] for M in range(4))
            W_pure_G = F(fac_q) * (r_exact ** d) * F(gq)

            best_pure, best_pure_lbl = c_pure_psd, "PSD(>=17)"
            c_pure_hc17, bp17, _, _ = hc_pc(pc, W_pure_G, 17)
            if c_pure_hc17 < best_pure:
                best_pure, best_pure_lbl = c_pure_hc17, f"HC_G(>=17, p={bp17})"
            for K in ks_try:
                sec_m = eval_deg(tuple(range(17, K)), False)
                e_m = group_by_pc(sec_m)[pc]
                c_m = psd30(e_pure, e_m)
                c_t, bpk, _, _ = hc_pc(pc, W_pure_G, K)
                if c_m + c_t < best_pure:
                    best_pure, best_pure_lbl = c_m + c_t, f"split K={K} (p={bpk})"

            cand_split = best_pure + c_mixed_psd
            if cand_split < c_whole_psd:
                best_sec, sec_lbl = cand_split, f"pure[{best_pure_lbl}] + mixed[PSD]"
            else:
                best_sec, sec_lbl = c_whole_psd, "whole sector PSD"
            tot_best += best_sec
            print(
                f"  {name} pc={pc}: whole PSD={fmt30(c_whole_psd)} | "
                f"pure({best_pure_lbl})={fmt30(best_pure)} + mixed PSD={fmt30(c_mixed_psd)} = {fmt30(cand_split)} "
                f"-> BEST={fmt30(best_sec)} [{sec_lbl}]"
            )
        return tot_psd, tot_best

    _, C_d13_best = eval_pure_plus_mixed(
        "D13", 13,
        [
            (1, D13_S, P13_S, M13_S, 1, [19, 21, 23, 25]),
            (3, D13_T, P13_T, M13_T, 1, [19, 21, 23, 25]),
        ],
    )
    _, C_d14_best = eval_pure_plus_mixed(
        "D14", 14,
        [
            (0, D14_N, P14_N, M14_N, 4, [20, 22, 24, 26]),
            (2, D14_D, P14_D, M14_D, 1, [20, 22, 24, 26]),
        ],
    )
    _, C_d15_best = eval_pure_plus_mixed(
        "D15", 15,
        [
            (1, D15_S, P15_S, M15_S, 1, [19, 21, 23, 25]),
            (3, D15_T, P15_T, M15_T, 1, [19, 21, 23, 25]),
        ],
    )

    # =========================================================================
    # 4. BLOCK 5: C(D16, (D>=17)_even) — EXACT PURE16 N_p-FREE HC CANCELLATION!
    # =========================================================================
    print("\n" + "=" * 96)
    print("BLOCK 5: C(D16, (D>=17)_even) — WHOLE SECTOR PSD vs. PURE16 N_p-FREE HC + MIXED16 PSD")
    print("=" * 96)
    c_d16_whole_N = psd30(D16_N, E_ge17_pc[0])
    c_d16_whole_D = psd30(D16_D, E_ge17_pc[2])
    print(f"  Whole D16 sector PSD(>=17_even): N={fmt30(c_d16_whole_N)}, D={fmt30(c_d16_whole_D)}, TOT={fmt30(c_d16_whole_N + c_d16_whole_D)}")

    best_p16_N, best_p16_N_lbl = None, ""
    best_p16_D, best_p16_D_lbl = None, ""
    best_m16_N = None
    best_m16_D = None
    for row in d16_data["hgTable"]:
        p_str = row["pStr"]
        s_val = F(row["sStr"])
        assert r_exact < s_val
        ePureN = int(row["ePureN"])
        ePureD = int(row["ePureD"])
        eMixN = int(row["eMixSpN"])
        eMixD = int(row["eMixSpD"])
        if best_m16_N is None or eMixN < best_m16_N:
            best_m16_N = eMixN
        if best_m16_D is None or eMixD < best_m16_D:
            best_m16_D = eMixD

        # Exact N_p-free HC cancellation:
        #   Double (q=3,5,6, m_a=0): C(pure16_D, >=18_D) <= (r/s)^2 * E_HG^(p)(pure16_D)
        #   Neutral (q=0, fac=4):    C(pure16_N, >=18_N) <= 4*(r/s)^2 * E_HG^(p)(pure16_N)
        ratio2 = (r_exact / s_val) ** 2
        cN_hc = (4 * ePureN * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        cD_hc = (ePureD * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        cN_psd = psd30(ePureN, E_ge17_pc[0])
        cD_psd = psd30(ePureD, E_ge17_pc[2])
        print(
            f"  p={p_str:<5s} (s={row['sStr']:<9s}, (r/s)^2={float(ratio2):.6f}): "
            f"pure16_N HC={fmt30(cN_hc)} (PSD={fmt30(cN_psd)}) | "
            f"pure16_D HC={fmt30(cD_hc)} (PSD={fmt30(cD_psd)})"
        )
        for cand, lbl in [(cN_hc, f"HC(p={p_str})"), (cN_psd, f"PSD(p={p_str})")]:
            if best_p16_N is None or cand < best_p16_N:
                best_p16_N, best_p16_N_lbl = cand, lbl
        for cand, lbl in [(cD_hc, f"HC(p={p_str})"), (cD_psd, f"PSD(p={p_str})")]:
            if best_p16_D is None or cand < best_p16_D:
                best_p16_D, best_p16_D_lbl = cand, lbl

    c_m16_N = psd30(best_m16_N, E_ge17_pc[0])
    c_m16_D = psd30(best_m16_D, E_ge17_pc[2])
    C_d16_N_best = min(c_d16_whole_N, best_p16_N + c_m16_N)
    C_d16_D_best = min(c_d16_whole_D, best_p16_D + c_m16_D)
    C_d16_best = C_d16_N_best + C_d16_D_best

    print(f"  mixed16 PSD(>=17_even): N={fmt30(c_m16_N)}, D={fmt30(c_m16_D)}, TOT={fmt30(c_m16_N + c_m16_D)}")
    print(f"  Combined D16 N:         {fmt30(C_d16_N_best)} (whole PSD={fmt30(c_d16_whole_N)}, split={fmt30(best_p16_N + c_m16_N)} via {best_p16_N_lbl})")
    print(f"  Combined D16 D:         {fmt30(C_d16_D_best)} (whole PSD={fmt30(c_d16_whole_D)}, split={fmt30(best_p16_D + c_m16_D)} via {best_p16_D_lbl})")
    print(f">>> BEST C(D16, (D>=17)_even) [1-way]: {fmt30(C_d16_best)}  (2*C = {fmt30(2 * C_d16_best)})")

    # =========================================================================
    # 5. COMPLETE ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (BATCH 34)
    # =========================================================================
    C_b34_total = C_le12_best + C_d13_best + C_d14_best + C_d15_best + C_d16_best
    C_b34_2way = 2 * C_b34_total

    FULL_B34_HYB = E_le16_hyb + E_ge17 + C_b34_2way
    FULL_B34_CONS = E_le16_cons + E_ge17 + C_b34_2way

    savings_hyb = B30_FULL_HYB - FULL_B34_HYB
    savings_cons = B30_FULL_CONS - FULL_B34_CONS
    B15_FULL = P30("1.733382672259")

    print("\n" + "=" * 96)
    print("FINAL BATCH 34 SUMMARY — DIRECT D16 + D<=16 x D>=17 HC CROSS (ZERO-MISSING-PIECES LEDGER)")
    print("=" * 96)
    print(f"{'Cross Block':<28s} | {'B34 1-way':>14s} | {'B34 2*C':>14s}")
    print("-" * 64)
    for lbl, val in [
        ("D<=12 x D>=17", C_le12_best),
        ("D13 x (D>=17)_odd", C_d13_best),
        ("D14 x (D>=17)_even", C_d14_best),
        ("D15 x (D>=17)_odd", C_d15_best),
        ("D16 x (D>=17)_even", C_d16_best),
        ("TOTAL C(D<=16, D>=17)", C_b34_total),
    ]:
        print(f"{lbl:<28s} | {fmt30(val):>14s} | {fmt30(2 * val):>14s}")

    print("\nZero-Missing-Pieces beta = 1 Full Ledger (Batch 34 vs. Batch 30):")
    print(f"  D<=11 (Dot provisional):           {fmt30(P30('.014396635984'))}")
    print(f"  D12 (mixed12 + pure12 B19):        {fmt30(P30('.006565110470'))}")
    print(f"  D13 (B17 + B21, hyb D9):           {fmt30(D13_INC_HYB)}  (cons D9: {fmt30(D13_INC_CONS)})")
    print(f"  D14 (B22 + B26):                   {fmt30(D14_INC)}")
    print(f"  D15 (B30 pure15 + B27 mixed15):    {fmt30(D15_INC_HYB)}  (cons D9: {fmt30(D15_INC_CONS)})")
    print(f"  D16 (Batch 34 direct BigInt):      {fmt30(D16_INC)}  (self={fmt30(D16_TOT)}, 2*C_lower={fmt30(D16_INC - D16_TOT)})")
    print(f"  Subtotal E(D<=16) [hyb D9]:        {fmt30(E_le16_hyb)}  (cons D9: {fmt30(E_le16_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:            {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 34]:      {fmt30(C_b34_2way)}  (vs B30 2*C(<=15,>=16) = {fmt30(B30_CROSS_2WAY)})")
    print(f"  --------------------------------------------------------------------------------")
    print(f"  BATCH 30 FULL TOTAL (hyb D9):      {fmt30(B30_FULL_HYB)}  ({B30_FULL_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 34 FULL TOTAL (hyb D9):      {fmt30(FULL_B34_HYB)}  ({FULL_B34_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 34 FULL TOTAL (cons D9):     {fmt30(FULL_B34_CONS)}  ({FULL_B34_CONS / CAP:.2f}x cap)")
    print(f"  Savings vs Batch 30 (hyb D9):     -{fmt30(savings_hyb)}  (-{savings_hyb / B30_FULL_HYB * 100:.2f}%)")
    print(f"  Savings vs Batch 30 (cons D9):    -{fmt30(savings_cons)}  (-{savings_cons / B30_FULL_CONS * 100:.2f}%)")
    print(f"  Cumulative cut vs Batch 15 (1.73): -{(B15_FULL - FULL_B34_HYB) / B15_FULL * 100:.2f}%")
    print(f"  Dot's sufficient cap:              {fmt30(CAP)}")


if __name__ == "__main__":
    main()
