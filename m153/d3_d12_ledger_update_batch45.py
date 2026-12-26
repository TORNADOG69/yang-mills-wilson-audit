#!/usr/bin/env python3
"""
Batch 45 — 100% Pure Fraction / BigInt Centered W^(p) Direct Gauge-Tree HC Cross
on D3..D12 x D>=17 & Zero-Missing-Pieces beta = 1 Full Ledger Update.

Clean-room exact directed-rounding arithmetic (fractions.Fraction + integer ceil_isqrt,
scale S = 10^30, output ceilings in 10^-12, zero floating-point arithmetic in any bound):
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182),
     E(D>=17) (0.064324460759), and Batch 43's full beta = 1 ledger baseline
     (0.190653094516 hyb D9 / 0.190868690661 cons D9).
  2. Loads exact Q30 BigInt outputs from `d3_d12_batch45_q30.json` produced by
     `d3_d12_wp_hc_batch45.js`, asserting exact integer HC guards s^81 <= (p - 1)^55
     on all 9 direct pressure-certified points.
  3. Recomputes exact C(D3..D12, D>=17) across all 4 center sectors:
       - Single (pc=1, D3,5,7,9,11), Double (pc=2, D6,8,10,12), Triple (pc=3, D9,11):
         exact zero mean m_a = 0 by Z_2^3 center symmetry -> per-degree
         min(W_{d,pc}^(p) HC, sector PSD, K-split).
       - Neutral (pc=0, D4,6,8,10,12): compares
         (A) Exact W_{N,raw}^(p) + Dot certified A_lo = 0.117410 Cauchy-Schwarz
             W_N^(p,CS) = W_raw^(p) + A_lo + 2*sqrt(W_raw^(p) * A_lo) (+ K-splits),
         (B) Self-contained per-degree Minkowski-centered W_{d,0}^(p,mink)
             = sum lambda_a (sqrt(V_a^(p)) + mu_a)^2 (+ PSD / K-splits),
         (C) Per-degree standard centered W_{d,0}^(p,std)
             = sum lambda_a (2 V_a^(p) + 2 V_a^(1)) (+ PSD / K-splits),
         (D) Batch 34 baseline (0.002000162336).
  4. Keeps D<=11 strictly untouched and reports BOTH:
       - Full total with old D<=11 = 0.014396635984 (apples-to-apples vs Batch 43), AND
       - Conditional additive reassembly with Dot's aaed640 D<=11 = 0.011391367138
         vs both original cap 0.014634589613 and updated conditional cap 0.014712799328
         (hybrid D9 and conservative D9).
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
D3_D12_B45_JSON = Path(__file__).resolve().parent / "d3_d12_batch45_q30.json"

Q_SQRT = 10 ** 42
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

    # 1. Exact tail replay assertions
    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    assert sum(sec_ge16) == 143982203939565372038128425182, "E_ge16 replay mismatch"
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_by_pc(sec_ge17)

    # 2. Load Batch 45 exact Q30 BigInt D3..D12 W^(p) data & verify all HC guards
    b45 = json.loads(D3_D12_B45_JSON.read_text())
    assert b45["scale"] == "10^30"
    grid = []
    for idx, row in enumerate(b45["evalGrid"]):
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55, f"HC guard failed for p={p_val}"
        assert r_exact < s_val, f"r_exact >= s for p={p_val}"
        grid.append((idx, row["pStr"], p_val, s_val, a_val, row["src"]))

    by_deg = b45["byDegree"]

    # Upstream certified D<=12 per-degree per-sector self caps (identical to Batch 34)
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

    deg_caps = {
        0: {4: [E4_N], 6: [E6_N], 8: [E8_N], 10: [E10_pure_N, E10_mixed_N], 12: [E12_pure_N, E12_mixed_N]},
        1: {3: [E3_S], 5: [E5_S], 7: [E7_S], 9: [E9_S], 11: [E11_pure_S, E11_mixed_S]},
        2: {6: [E6_D], 8: [E8_D], 10: [E10_pure_D, E10_mixed_D], 12: [E12_pure_D, E12_mixed_D]},
        3: {9: [E9_T], 11: [E11_pure_T, E11_mixed_T]},
    }

    def hc_from_vec(w_vec_str, pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        best_v, best_p, best_src = None, None, None
        for idx, p_str, p_val, s_val, a_val, src in grid:
            W_val = F(int(w_vec_str[idx]), S30)
            v = U30(W_val * a_val * ((r_exact / s_val) ** dq))
            if best_v is None or v < best_v:
                best_v, best_p, best_src = v, p_str, src
        return best_v, best_p, best_src, dq

    print("=" * 98)
    print("BATCH 45 — EXACT PURE-BIGINT/FRACTION CENTERED W^(p) HC CROSS ON D3..D12 x D>=17")
    print("=" * 98)

    # =========================================================================
    # 3. NON-NEUTRAL SECTORS (pc = 1, 2, 3): PER-DEGREE min(W^(p) HC, PSD, K-SPLIT)
    # =========================================================================
    sec_names = {0: "Neutral (q=0)", 1: "Single (q=1,2,4)", 2: "Double (q=3,5,6)", 3: "Triple (q=7)"}
    b34_by_pc = {
        0: P30(".002000162336"),
        1: P30(".005766891921"),
        2: P30(".001424679358"),
        3: P30(".000390034367"),
    }
    C_b45_by_pc = {}

    for pc in [1, 2, 3]:
        print(f"\nSector pc={pc} — {sec_names[pc]} (exact zero mean m_a = 0):")
        ks_try = [20, 22, 24, 26] if pc % 2 == 0 else [19, 21, 23, 25]
        tot_pc = 0
        for d, caps in deg_caps[pc].items():
            row = by_deg[str(d)][str(pc)]
            c_hc17, bp, _, dq = hc_from_vec(row["wStd"], pc, 17)
            c_psd = sum(psd30(e, E_ge17_pc[pc]) for e in caps)
            best_d, best_lbl = c_hc17, f"W^(p) HC(dq={dq}, p={bp})"
            if c_psd < best_d:
                best_d, best_lbl = c_psd, "PSD(>=17)"
            for K in ks_try:
                e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[pc]
                c_mid = sum(psd30(e, e_mid) for e in caps)
                c_tail, bpk, _, dqk = hc_from_vec(row["wStd"], pc, K)
                if c_mid + c_tail < best_d:
                    best_d, best_lbl = c_mid + c_tail, f"split K={K} (dq={dqk}, p={bpk})"
            tot_pc += best_d
            print(f"  D{d:2d}: W^(p) HC={fmt30(c_hc17)} | PSD={fmt30(c_psd)} | BEST={fmt30(best_d)} [{best_lbl}]")
        C_b45_by_pc[pc] = tot_pc
        print(f"  >>> Sector pc={pc} TOTAL [1-way]: {fmt30(tot_pc)}  (vs B34 {fmt30(b34_by_pc[pc])}, {b34_by_pc[pc] / tot_pc:.2f}x cut)")

    # =========================================================================
    # 4. NEUTRAL SECTOR (pc = 0, D4..D12): COMPARE ALL 4 RIGOROUS CENTERED BOUNDS
    # =========================================================================
    print(f"\nSector pc=0 — {sec_names[0]} (comparing all 4 rigorous centered bounds):")
    A_lo = F(".117410")  # Exact certified sum_{a in D<=12,0} lambda_a m_a^2 from Batch 34 / zip_0745

    # (A) Exact W_{N,raw}^(p) + certified A_lo Cauchy-Schwarz across D4..D12
    #     W_N^(p,CS) = W_raw^(p) + A_lo + 2*sqrt(W_raw^(p) * A_lo)
    w_raw_sum_N = [
        sum(int(by_deg[str(d)]["0"]["wRaw"][idx]) for d in [4, 6, 8, 10, 12])
        for idx in range(len(grid))
    ]
    w_cs_vec_N = []
    for idx in range(len(grid)):
        w_raw_f = F(w_raw_sum_N[idx], S30)
        w_cs_f = w_raw_f + A_lo + 2 * ru_exact(w_raw_f * A_lo)
        w_cs_vec_N.append(str(U30(w_cs_f)))
    c_N_cs18, bp_cs, _, _ = hc_from_vec(w_cs_vec_N, 0, 18)
    best_N_cs, best_N_cs_lbl = c_N_cs18, f"W_raw+A_lo CS HC(dq=18, p={bp_cs})"
    all_N_caps = [e for caps in deg_caps[0].values() for e in caps]
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
        c_mid = sum(psd30(e, e_mid) for e in all_N_caps)
        c_tail, bpk, _, _ = hc_from_vec(w_cs_vec_N, 0, K)
        if c_mid + c_tail < best_N_cs:
            best_N_cs, best_N_cs_lbl = c_mid + c_tail, f"W_raw+A_lo CS split K={K} (p={bpk})"

    # (B) Self-contained per-degree Minkowski-centered W_{d,0}^(p,mink)
    tot_N_mink = 0
    for d, caps in deg_caps[0].items():
        row = by_deg[str(d)]["0"]
        c_hc18, bp, _, _ = hc_from_vec(row["wMink"], 0, 18)
        c_psd = sum(psd30(e, E_ge17_pc[0]) for e in caps)
        best_d = min(c_hc18, c_psd)
        for K in [20, 22, 24, 26]:
            e_mid = group_by_pc(eval_deg(tuple(range(17, K)), False))[0]
            c_mid = sum(psd30(e, e_mid) for e in caps)
            c_tail, _, _, _ = hc_from_vec(row["wMink"], 0, K)
            if c_mid + c_tail < best_d:
                best_d = c_mid + c_tail
        tot_N_mink += best_d
        print(f"  D{d:2d} (self-contained): W_mink HC={fmt30(c_hc18)} (p={bp}) | PSD={fmt30(c_psd)} | best={fmt30(best_d)}")

    # (C) Per-degree standard centered W_{d,0}^(p,std) = sum lambda_a (2V^(p) + 2V^(1))
    tot_N_std = 0
    for d, caps in deg_caps[0].items():
        row = by_deg[str(d)]["0"]
        c_hc18, _, _, _ = hc_from_vec(row["wStd"], 0, 18)
        c_psd = sum(psd30(e, E_ge17_pc[0]) for e in caps)
        tot_N_std += min(c_hc18, c_psd)

    C_N_best = min(best_N_cs, tot_N_mink, tot_N_std, b34_by_pc[0])
    C_b45_by_pc[0] = C_N_best
    print(f"  (A) W_raw^(p) + A_lo CS:     {fmt30(best_N_cs)} [{best_N_cs_lbl}]")
    print(f"  (B) Per-deg W_mink^(p):      {fmt30(tot_N_mink)} [zero A_lo dependence]")
    print(f"  (C) Per-deg W_std^(p):       {fmt30(tot_N_std)} [2V^(p)+2V^(1)]")
    print(f"  (D) Batch 34 baseline:       {fmt30(b34_by_pc[0])}")
    print(f"  >>> Sector pc=0 TOTAL [1-way]: {fmt30(C_N_best)}  (vs B34 {fmt30(b34_by_pc[0])}, {b34_by_pc[0] / C_N_best:.2f}x cut)")

    C_le12_b45 = sum(C_b45_by_pc.values())
    C_le12_b45_self = tot_N_mink + C_b45_by_pc[1] + C_b45_by_pc[2] + C_b45_by_pc[3]
    B34_C_le12 = P30(".009581767980")

    print("\n" + "-" * 98)
    print(f"BEST C(D<=12, D>=17) [1-way, with A_lo CS]:  {fmt30(C_le12_b45)}  (2*C = {fmt30(2 * C_le12_b45)})")
    print(f"Self-contained C(D<=12, D>=17) [Mink only]:  {fmt30(C_le12_b45_self)}  (2*C = {fmt30(2 * C_le12_b45_self)})")
    print(f"Batch 34/43 C(D<=12, D>=17) [1-way]:         {fmt30(B34_C_le12)}  (2*C = {fmt30(2 * B34_C_le12)})")
    print(f"Reduction on D<=12 x D>=17:                  {B34_C_le12 / C_le12_b45:.2f}x cut, 2*C saving = -{fmt30(2 * (B34_C_le12 - C_le12_b45))}")

    # =========================================================================
    # 5. REPLAY BATCH 43 BASELINE & ASSEMBLE FULL BATCH 45 BETA = 1 LEDGER
    # =========================================================================
    # D<=11 kept STRICTLY UNTOUCHED!
    D_LE11_OLD = P30(".014396635984")
    D_LE11_AAED640 = P30(".011391367138")
    D12_INC = P30(".006565110470")
    E_le12_old = D_LE11_OLD + D12_INC
    assert E_le12_old == P30(".020961746454")
    E_le12_aaed = D_LE11_AAED640 + D12_INC

    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    B39_D14_INC = P30(".012666838750")
    B41_D15_INC_HYB = P30(".017339943811")
    B41_D15_INC_CONS = P30(".017479588050")
    B43_D16_INC = P30(".032721104697")

    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B41_C_d15 = P30(".002527451375")
    B43_C_d16 = P30(".001828223877")

    CAP_ORIG = P30(".014634589613")
    CAP_UPDATED = P30(".014712799328")
    B15_FULL = P30("1.733382672259")

    # Replay Batch 43 full ledger baseline
    E_le16_old_hyb = E_le12_old + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B43_D16_INC
    E_le16_old_cons = E_le12_old + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + B43_D16_INC
    E_le16_aaed_hyb = E_le12_aaed + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B43_D16_INC
    E_le16_aaed_cons = E_le12_aaed + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + B43_D16_INC

    C_b43_tot = B34_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + B43_C_d16
    FULL_B43_CHECK = E_le16_old_hyb + E_ge17 + 2 * C_b43_tot
    B43_FULL_HYB = P30(".190653094516")
    B43_FULL_CONS = P30(".190868690661")
    assert 0 <= abs(FULL_B43_CHECK - B43_FULL_HYB) <= 10 * 10 ** 18, f"B43 replay mismatch: {fmt30(FULL_B43_CHECK)}"

    # Batch 45 exact full ledger!
    C_b45_tot = C_le12_b45 + B37_C_d13 + B39_C_d14 + B41_C_d15 + B43_C_d16
    C_b45_2way = 2 * C_b45_tot

    FULL_B45_OLD_HYB = E_le16_old_hyb + E_ge17 + C_b45_2way
    FULL_B45_OLD_CONS = E_le16_old_cons + E_ge17 + C_b45_2way
    FULL_B45_AAED_HYB = E_le16_aaed_hyb + E_ge17 + C_b45_2way
    FULL_B45_AAED_CONS = E_le16_aaed_cons + E_ge17 + C_b45_2way

    # Also report self-contained (zero A_lo) totals
    C_b45_self_tot = C_le12_b45_self + B37_C_d13 + B39_C_d14 + B41_C_d15 + B43_C_d16
    FULL_B45_SELF_OLD_HYB = E_le16_old_hyb + E_ge17 + 2 * C_b45_self_tot
    FULL_B45_SELF_AAED_HYB = E_le16_aaed_hyb + E_ge17 + 2 * C_b45_self_tot

    print("\n" + "=" * 98)
    print("FINAL BATCH 45 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 98)
    print(f"  Batch 43 baseline replay check:        {fmt30(FULL_B43_CHECK)} (vs B43 0.190653094516)")
    print(f"  D<=11 (old Dot 08:15, UNTOUCHED):      {fmt30(D_LE11_OLD)}  (aaed640: {fmt30(D_LE11_AAED640)})")
    print(f"  D12 (mixed12 + pure12 B19):            {fmt30(D12_INC)}")
    print(f"  D13 (B17 pure13 + B37 mixed13):        {fmt30(B37_D13_INC_HYB)}  (cons D9: {fmt30(B37_D13_INC_CONS)})")
    print(f"  D14 (B22 pure14 + B39 mixed14):        {fmt30(B39_D14_INC)}")
    print(f"  D15 (B30 pure15 + B41 mixed15):        {fmt30(B41_D15_INC_HYB)}  (cons D9: {fmt30(B41_D15_INC_CONS)})")
    print(f"  D16 (B34+B39 + B43 D4 direct):         {fmt30(B43_D16_INC)}")
    print(f"  Subtotal E(D<=16) [old D<=11, hyb]:    {fmt30(E_le16_old_hyb)}  (cons D9: {fmt30(E_le16_old_cons)})")
    print(f"  Subtotal E(D<=16) [aaed640, hyb]:      {fmt30(E_le16_aaed_hyb)}  (cons D9: {fmt30(E_le16_aaed_cons)})")
    print(f"  E(D>=17) [Dot HG tail]:                {fmt30(E_ge17)}")
    print(f"  2*C(D<=16, D>=17) [Batch 45]:          {fmt30(C_b45_2way)}  (was B43: {fmt30(2 * C_b43_tot)}, saving -{fmt30(2 * (C_b43_tot - C_b45_tot))})")
    print(f"    - 2*C(D<=12, D>=17) [Batch 45]:      {fmt30(2 * C_le12_b45)}  (was B34/43: {fmt30(2 * B34_C_le12)}, {B34_C_le12 / C_le12_b45:.2f}x cut)")
    print(f"    - 2*C(D13, >=17_odd) [Batch 37]:     {fmt30(2 * B37_C_d13)}")
    print(f"    - 2*C(D14, >=17_even) [Batch 39]:    {fmt30(2 * B39_C_d14)}")
    print(f"    - 2*C(D15, >=17_odd) [Batch 41]:     {fmt30(2 * B41_C_d15)}")
    print(f"    - 2*C(D16, >=17_even) [Batch 43]:    {fmt30(2 * B43_C_d16)}")
    print("  ------------------------------------------------------------------------------------------------")
    print(f"  [OLD D<=11 = 0.014396635984 — APPLES-TO-APPLES vs BATCH 43]")
    print(f"    BATCH 43 FULL TOTAL (hyb D9):        {fmt30(B43_FULL_HYB)}  ({B43_FULL_HYB / CAP_ORIG:.2f}x orig cap)")
    print(f"    BATCH 45 FULL TOTAL (hyb D9):        {fmt30(FULL_B45_OLD_HYB)}  ({FULL_B45_OLD_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B45_OLD_HYB / CAP_UPDATED:.2f}x upd cap)")
    print(f"    BATCH 45 FULL TOTAL (cons D9):       {fmt30(FULL_B45_OLD_CONS)}  ({FULL_B45_OLD_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B45_OLD_CONS / CAP_UPDATED:.2f}x upd cap)")
    print(f"    Savings vs Batch 43 (hyb D9):       -{fmt30(B43_FULL_HYB - FULL_B45_OLD_HYB)}  (-{(B43_FULL_HYB - FULL_B45_OLD_HYB) / B43_FULL_HYB * 100:.2f}%)")
    print(f"    Cumulative cut vs Batch 15 (1.73):  -{(B15_FULL - FULL_B45_OLD_HYB) / B15_FULL * 100:.2f}%")
    print(f"    (Self-contained Minkowski, hyb D9):  {fmt30(FULL_B45_SELF_OLD_HYB)}")
    print("  ------------------------------------------------------------------------------------------------")
    print(f"  [CONDITIONAL ADDITIVE WITH DOT aaed640 D<=11 = 0.011391367138]")
    print(f"    BATCH 45 + aaed640 (hyb D9):         {fmt30(FULL_B45_AAED_HYB)}  ({FULL_B45_AAED_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B45_AAED_HYB / CAP_UPDATED:.2f}x upd cap)")
    print(f"    BATCH 45 + aaed640 (cons D9):        {fmt30(FULL_B45_AAED_CONS)}  ({FULL_B45_AAED_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B45_AAED_CONS / CAP_UPDATED:.2f}x upd cap)")
    print(f"    (Self-contained Minkowski, hyb D9):  {fmt30(FULL_B45_SELF_AAED_HYB)}")
    print(f"    Original Dot cap:                    {fmt30(CAP_ORIG)}")
    print(f"    Updated conditional Dot cap:         {fmt30(CAP_UPDATED)}")


if __name__ == "__main__":
    main()
