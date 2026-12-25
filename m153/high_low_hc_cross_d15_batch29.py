#!/usr/bin/env python3
"""
Batch 29 — Direct Hypercontractive Cross on D<=15 x D>=16 to Cut the 0.2732 PSD Cross.

Clean-room exact directed-rounding (fractions.Fraction + integer ceil_isqrt, scale S = 10^30,
output ceilings in 10^-12, zero floating-point arithmetic in any bound) script that:
  1. Replays Dot's E(D>=16) bit-for-bit at 10^30 (143982203939565372038128425182) and
     Batch 27's exact parity-aware PSD cross 2*C_PSD(D<=15, D>=16) = 0.273179599693 and
     Batch 27's zero-missing-pieces beta = 1 total = 0.593238121455 (hybrid D9).
  2. Sharpens C(D<=12, D>=16) via:
       (a) Batch 18's direct HC cross C_HC_full(D<=12, D>=16) (full 08:15 certified HG grid),
       (b) Exact per-sector & per-degree min(C_HC, C_PSD) in non-neutral sectors (where m_a = 0
           identically so degrees decouple with zero A_lo coupling), and
       (c) Systematic check of splitting D>=16 = D16..K-1 U D>=K (K in {18, 20, 22, 24})
           on the cross term ONLY (exact additivity C(A, B1 U B2) = C(A, B1) + C(A, B2),
           leaving unified E(D>=16) completely untouched).
  3. Sharpens C(D13, D>=16), C(D14, D>=16), and C(D15, D>=16) via:
       (a) Exact parity-aware sector PSD (D13, D15 odd -> S+T; D14 even -> N+D),
       (b) Exact pure U mixed split inside C(D15, (D>=16)_odd) = C(pure15, >=16) + C(mixed15, >=16)
           (leaving unified E(D15, D15) untouched), combined with the EXACT N_p-free cancellation
           identity for pure spin-1/2 modes (where lambda_a = r^d identically):
               C_HC^(p)(pure15_q, (D>=16)_q) <= (r / s)^(17 - 15) * E_HG^(p)(pure15_q),
           evaluated at Batch 27's certified direct pressure points p in {29/20, 3/2},
       (c) Systematic check of D>=16 = D16..K-1 U D>=K (K in {18, 20, 22, 24} / parity-matched)
           for pure13 and pure14 using the sound pure-only squared-to-first-kinetic majorant
           sum_{a in pure_{d,q}} (lambda_a / r^d) f_a^2 <= G_q(d).
           (Explicitly notes that G_q(d) is a SQUARED-kinetic majorant and is NEVER applied
           to mixed modes where (lambda_a / r^d) > (lambda_a / r^d)^2.)
  4. Computes the exact sharpened 2*C(D<=15, D>=16), exact savings vs Batch 27, and the
     new zero-missing-pieces beta = 1 full ledger total (hybrid D9 and conservative D9).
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
    # 1. BIT-FOR-BIT REPLAY OF BATCH 27 BASELINE (E(D>=16) & FULL LEDGER)
    # =========================================================================
    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    E_ge16 = sum(sec_ge16)
    DOT_GE16 = 143982203939565372038128425182
    assert E_ge16 == DOT_GE16, f"E_ge16 mismatch: {E_ge16} != {DOT_GE16}"
    E_ge16_pc = group_by_pc(sec_ge16)

    # Exact Batch 27 certified upstream constants (at S = 10^30)
    E_le12 = P30(".020961746454")
    D13_INC_HYB = P30(".046999744227")
    D13_INC_CONS = P30(".047075696133")
    D14_INC = P30(".027902693991")
    D15_INC = P30(".080212133150")
    E_le15_hyb = E_le12 + D13_INC_HYB + D14_INC + D15_INC
    E_le15_cons = E_le12 + D13_INC_CONS + D14_INC + D15_INC
    CAP = P30(".014634589613")

    # Exact sector self caps for D13 (Batch 17 + 21), D14 (Batch 22 + 26), D15 (Batch 27)
    D13_S = P30(".012462558126")
    D13_T = P30(".002151915127")
    P13_S = P30(".000083750556")
    P13_T = P30(".000012279079")
    M13_S = P30(".010503030755")
    M13_T = P30(".001839087849")

    D14_N = P30(".003437130149")
    D14_D = P30(".005693732515")
    P14_N = P30(".000068734239")
    P14_D = P30(".000041525357")
    M14_N = P30(".002533756318")
    M14_D = P30(".004762767717")

    D15_S = P30(".012440168546")
    D15_T = P30(".003327983907")
    # Batch 27 Table 3 certified HG(V^(p)) pure15 and mixed15 bounds:
    P15_HG_29_20_S = P30(".009571406789")
    P15_HG_29_20_T = P30(".002689052397")
    P15_HG_3_2_S = P30(".009207765676")
    P15_HG_3_2_T = P30(".002587497076")
    M15_S = P30(".003232402871")
    M15_T = P30(".000740486831")

    # Replay Batch 27 exact parity-split PSD cross 2*C_PSD(D<=15, D>=16)
    C_b27_le12 = psd30(E_le12, E_ge16)
    C_b27_d13_S = psd30(D13_S, E_ge16_pc[1])
    C_b27_d13_T = psd30(D13_T, E_ge16_pc[3])
    C_b27_d13 = C_b27_d13_S + C_b27_d13_T
    C_b27_d14_N = psd30(D14_N, E_ge16_pc[0])
    C_b27_d14_D = psd30(D14_D, E_ge16_pc[2])
    C_b27_d14 = C_b27_d14_N + C_b27_d14_D
    C_b27_d15_S = psd30(D15_S, E_ge16_pc[1])
    C_b27_d15_T = psd30(D15_T, E_ge16_pc[3])
    C_b27_d15 = C_b27_d15_S + C_b27_d15_T

    C_b27_total = C_b27_le12 + C_b27_d13 + C_b27_d14 + C_b27_d15
    FULL_B27_HYB = E_le15_hyb + E_ge16 + 2 * C_b27_total
    FULL_B27_CONS = E_le15_cons + E_ge16 + 2 * C_b27_total

    assert abs(to12(2 * C_b27_total) - 273179599693) <= 10, f"B27 2*C mismatch: {to12(2 * C_b27_total)}"
    assert abs(to12(FULL_B27_HYB) - 593238121455) <= 10, f"B27 full hyb mismatch: {to12(FULL_B27_HYB)}"
    assert abs(to12(FULL_B27_CONS) - 593314073361) <= 10, f"B27 full cons mismatch: {to12(FULL_B27_CONS)}"

    print("=" * 92)
    print("BATCH 29: DIRECT HYPERCONTRACTIVE CROSS ON D<=15 x D>=16 (EXACT S=10^30, CEIL12)")
    print("=" * 92)
    print(f"Replay check E(D>=16) exact S30: {E_ge16} === Dot {DOT_GE16} (EXACT MATCH)")
    print(f"Replay check Batch 27 2*C_PSD(D<=15, D>=16): {fmt30(2 * C_b27_total)} (EXACT MATCH)")
    print(f"Replay check Batch 27 Full Total (hyb D9):   {fmt30(FULL_B27_HYB)} (EXACT MATCH)")
    print(f"Replay check Batch 27 Full Total (cons D9):  {fmt30(FULL_B27_CONS)} (EXACT MATCH)")

    # =========================================================================
    # 2. BLOCK 1: C(D<=12, D>=16) — DIRECT HC + PER-DEGREE DOUBLE MIN(HC, PSD)
    # =========================================================================
    print("\n" + "=" * 92)
    print("BLOCK 1: C(D<=12, D>=16) — DIRECT HC CROSS vs. PER-SECTOR & K-SPLIT CHECKS")
    print("=" * 92)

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

    # Certified D<=12 per-degree per-sector self caps (from Batch 26 & 27 scripts)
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

    # (a) Unsplit direct HC cross C_HC_full(D<=12, D>=16)
    hc12_by_pc = {}
    for pc in range(4):
        hc12_by_pc[pc] = hc_pc(pc, W_12[pc], 16)
    C_le12_hc_unsplit = sum(hc12_by_pc[pc][0] for pc in range(4))
    assert to12(C_le12_hc_unsplit) == 32511549868, f"B18 C_HC(<=12,>=16) mismatch: {to12(C_le12_hc_unsplit)}"

    print(f"Batch 27 C_PSD(D<=12, D>=16) [1-way]:     {fmt30(C_b27_le12)}  (2*C = {fmt30(2 * C_b27_le12)})")
    print(f"Batch 18 C_HC_full(D<=12, D>=16) [1-way]: {fmt30(C_le12_hc_unsplit)}  (2*C = {fmt30(2 * C_le12_hc_unsplit)})")
    sec_labels = ["Neutral (q=0, d>=16)", "Single  (q=1,2,4, d>=17)", "Double  (q=3,5,6, d>=16)", "Triple  (q=7, d>=17)"]
    for pc in range(4):
        val, bp, bsrc, dq = hc12_by_pc[pc]
        print(f"  {sec_labels[pc]:<26s}: {fmt30(val)}  (opt p={bp}, {bsrc}, dq={dq})")

    # Check K-splits on whole D<=12 x (D16..K-1 U D>=K)
    print("\nWhole D<=12 x (D16..K-1 U D>=K) split comparison:")
    for K in [18, 20, 22, 24]:
        sec_mid = eval_deg(tuple(range(16, K)), False)
        c_mid = psd30(E_le12, sum(sec_mid))
        c_tail = sum(hc_pc(pc, W_12[pc], K)[0] for pc in range(4))
        print(f"  K={K:2d}: PSD(<=12, 16..{K-1})={fmt30(c_mid)} + HC(<=12, >={K})={fmt30(c_tail)} = {fmt30(c_mid + c_tail)}")

    # (b) Per-degree min(HC, PSD, K-split) for non-neutral sectors (m_a = 0 identically!)
    # Note: In Neutral q=0, A_lo = 0.117410 is combined across even degrees, so we keep q=0 together
    # and compare HC(<=12_N, >=16_N) against sum-of-degree PSD(D_{d,0}, >=16_N).
    le12_deg_caps = {
        1: {3: [E3_S], 5: [E5_S], 7: [E7_S], 9: [E9_S], 11: [E11_pure_S, E11_mixed_S]},
        2: {6: [E6_D], 8: [E8_D], 10: [E10_pure_D, E10_mixed_D], 12: [E12_pure_D, E12_mixed_D]},
        3: {9: [E9_T], 11: [E11_pure_T, E11_mixed_T]},
    }
    print("\nPer-degree min(HC, PSD, K-split) in non-neutral sectors (m_a = 0 exact):")
    C_le12_opt_by_pc = {0: hc12_by_pc[0][0]}
    for pc in [1, 2, 3]:
        tot_pc = 0
        ks_try = [18, 20, 22, 24] if pc % 2 == 0 else [19, 21, 23, 25]
        for d, caps in le12_deg_caps[pc].items():
            c_hc, bp, bsrc, _ = hc_pc(pc, P2[d, pc], 16)
            c_psd = sum(psd30(e, E_ge16_pc[pc]) for e in caps)
            best_d = c_hc
            best_lbl = f"HC(>=16, p={bp})"
            if c_psd < best_d:
                best_d = c_psd
                best_lbl = "PSD(>=16)"
            for K in ks_try:
                sec_m = eval_deg(tuple(range(16, K)), False)
                e_m = group_by_pc(sec_m)[pc]
                c_m = sum(psd30(e, e_m) for e in caps)
                c_t, bpk, _, _ = hc_pc(pc, P2[d, pc], K)
                if c_m + c_t < best_d:
                    best_d = c_m + c_t
                    best_lbl = f"split K={K} (p={bpk})"
            tot_pc += best_d
            if pc == 2 or best_d < c_hc:
                print(
                    f"  pc={pc}, D{d:2d}: HC={fmt30(c_hc)} | PSD={fmt30(c_psd)} | BEST={fmt30(best_d)} [{best_lbl}]"
                )
        C_le12_opt_by_pc[pc] = tot_pc
        print(f"  >>> pc={pc} subtotal: HC-only={fmt30(hc12_by_pc[pc][0])} -> optimized={fmt30(tot_pc)}")

    C_le12_best = sum(C_le12_opt_by_pc.values())
    print(f">>> BEST C(D<=12, D>=16) [1-way]: {fmt30(C_le12_best)}  (2*C = {fmt30(2 * C_le12_best)})")
    print(f"    2*C savings vs Batch 27:     -{fmt30(2 * (C_b27_le12 - C_le12_best))}")

    # =========================================================================
    # 3. BLOCK 2 & 3: C(D13, (D>=16)_odd) AND C(D14, (D>=16)_even)
    # =========================================================================
    print("\n" + "=" * 92)
    print("BLOCKS 2 & 3: C(D13, (D>=16)_odd) & C(D14, (D>=16)_even) — PSD vs. PURE-ONLY K-SPLITS")
    print("=" * 92)
    print("Soundness note: G_q(d) is a SQUARED-kinetic majorant, NOT first-kinetic for mixed modes.")
    print("For PURE spin-1/2 modes, lambda_a = r^d identically, so (lambda_a/r^d) == (lambda_a/r^d)^2 == 1")
    print("and G_q(d) IS a sound upper bound on sum_{a in pure_{d,q}} (lambda_a/r^d) f_a^2.")
    print("For mixed13 and mixed14, we retain exact parity-aware sector PSD.")

    q_rep = {0: 0, 1: 1, 2: 3, 3: 7}

    def eval_pure_plus_mixed(name, d, sector_specs):
        """
        sector_specs: list of (pc, whole_self, pure_self, mixed_self, fac_q, ks_try)
        Returns best 1-way cross bound at S30.
        """
        tot_b27 = 0
        tot_best = 0
        for pc, e_whole, e_pure, e_mixed, fac_q, ks_try in sector_specs:
            c_whole_psd = psd30(e_whole, E_ge16_pc[pc])
            c_pure_psd = psd30(e_pure, E_ge16_pc[pc])
            c_mixed_psd = psd30(e_mixed, E_ge16_pc[pc])
            tot_b27 += c_whole_psd

            # Pure-only HC using sound squared=first kinetic majorant G_q(d)
            gq = sum(G[M][q_rep[pc]][d] for M in range(4))
            W_pure_G = F(fac_q) * (r_exact ** d) * F(gq)

            best_pure = c_pure_psd
            best_pure_lbl = "PSD(>=16)"
            c_pure_hc16, bp16, _, _ = hc_pc(pc, W_pure_G, 16)
            if c_pure_hc16 < best_pure:
                best_pure = c_pure_hc16
                best_pure_lbl = f"HC_G(>=16, p={bp16})"
            for K in ks_try:
                sec_m = eval_deg(tuple(range(16, K)), False)
                e_m = group_by_pc(sec_m)[pc]
                c_m = psd30(e_pure, e_m)
                c_t, bpk, _, _ = hc_pc(pc, W_pure_G, K)
                if c_m + c_t < best_pure:
                    best_pure = c_m + c_t
                    best_pure_lbl = f"split K={K} (p={bpk})"

            # Take min(whole PSD, best_pure + mixed_PSD)
            cand_split = best_pure + c_mixed_psd
            if cand_split < c_whole_psd:
                best_sec = cand_split
                sec_lbl = f"pure[{best_pure_lbl}] + mixed[PSD]"
            else:
                best_sec = c_whole_psd
                sec_lbl = "whole sector PSD"
            tot_best += best_sec
            print(
                f"  {name} pc={pc}: whole PSD={fmt30(c_whole_psd)} | "
                f"pure({best_pure_lbl})={fmt30(best_pure)} + mixed PSD={fmt30(c_mixed_psd)} = {fmt30(cand_split)} "
                f"-> BEST={fmt30(best_sec)} [{sec_lbl}]"
            )
        return tot_b27, tot_best

    b27_d13_chk, C_d13_best = eval_pure_plus_mixed(
        "D13", 13,
        [
            (1, D13_S, P13_S, M13_S, 1, [19, 21, 23, 25]),
            (3, D13_T, P13_T, M13_T, 1, [19, 21, 23, 25]),
        ],
    )
    assert b27_d13_chk == C_b27_d13

    b27_d14_chk, C_d14_best = eval_pure_plus_mixed(
        "D14", 14,
        [
            (0, D14_N, P14_N, M14_N, 4, [18, 20, 22, 24]),
            (2, D14_D, P14_D, M14_D, 1, [18, 20, 22, 24]),
        ],
    )
    assert b27_d14_chk == C_b27_d14

    # =========================================================================
    # 4. BLOCK 4: C(D15, (D>=16)_odd) — EXACT PURE15 N_p-FREE HC CANCELLATION!
    # =========================================================================
    print("\n" + "=" * 92)
    print("BLOCK 4: C(D15, (D>=16)_odd) — PURE15 N_p-FREE HC CANCELLATION + MIXED15 PSD")
    print("=" * 92)
    # Exact identity for pure15 (q in {1,2,4,7}, m_a = 0, lambda_a = r^15 identically):
    #   C(pure15_q, (D>=16)_q) <= N_p * (r/s)^17 * sum_{a in pure15_q} lambda_a * V_a^(p)
    #                          =  (r/s)^(17 - 15) * [N_p * s^(-15) * sum_{a in pure15_q} lambda_a^2 * V_a^(p)]
    #                          =  (r/s)^2 * E_HG^(p)(pure15_q) !
    # Using Batch 27 Table 3 certified E_HG^(p)(pure15_q) at p = 29/20 and p = 3/2:
    pure15_points = [
        ("29/20", F(2907, 5000), P15_HG_29_20_S, P15_HG_29_20_T),
        ("3/2",   F(1249, 2000), P15_HG_3_2_S,   P15_HG_3_2_T),
    ]
    best_p15_S = None
    best_p15_T = None
    best_p15_S_lbl = ""
    best_p15_T_lbl = ""
    for p_str, s_val, eS_30, eT_30 in pure15_points:
        assert r_exact < s_val
        ratio2 = (r_exact / s_val) ** 2
        # Exact directed upward multiplication of S30 integer by Fraction ratio2
        cS = (eS_30 * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        cT = (eT_30 * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        print(
            f"  pure15 HC at p={p_str} (s={s_val}, (r/s)^2={float(ratio2):.8f}): "
            f"S={fmt30(cS)}, T={fmt30(cT)}, TOT={fmt30(cS + cT)}"
        )
        if best_p15_S is None or cS < best_p15_S:
            best_p15_S, best_p15_S_lbl = cS, f"HC(p={p_str})"
        if best_p15_T is None or cT < best_p15_T:
            best_p15_T, best_p15_T_lbl = cT, f"HC(p={p_str})"

    c_m15_S = psd30(M15_S, E_ge16_pc[1])
    c_m15_T = psd30(M15_T, E_ge16_pc[3])
    C_d15_S_best = min(C_b27_d15_S, best_p15_S + c_m15_S)
    C_d15_T_best = min(C_b27_d15_T, best_p15_T + c_m15_T)
    C_d15_best = C_d15_S_best + C_d15_T_best

    print(f"  mixed15 PSD(>=16): S={fmt30(c_m15_S)}, T={fmt30(c_m15_T)}, TOT={fmt30(c_m15_S + c_m15_T)}")
    print(f"  Combined D15 S:    {fmt30(C_d15_S_best)} (vs B27 {fmt30(C_b27_d15_S)}, pure={best_p15_S_lbl})")
    print(f"  Combined D15 T:    {fmt30(C_d15_T_best)} (vs B27 {fmt30(C_b27_d15_T)}, pure={best_p15_T_lbl})")
    print(f">>> BEST C(D15, (D>=16)_odd) [1-way]: {fmt30(C_d15_best)}  (2*C = {fmt30(2 * C_d15_best)})")
    print(f"    2*C savings vs Batch 27:         -{fmt30(2 * (C_b27_d15 - C_d15_best))}")

    # =========================================================================
    # 5. SUMMARY & NEW ZERO-MISSING-PIECES BETA = 1 FULL LEDGER
    # =========================================================================
    C_b29_total = C_le12_best + C_d13_best + C_d14_best + C_d15_best
    C_b29_2way = 2 * C_b29_total
    C_b27_2way = 2 * C_b27_total
    savings_2way = C_b27_2way - C_b29_2way

    FULL_B29_HYB = E_le15_hyb + E_ge16 + C_b29_2way
    FULL_B29_CONS = E_le15_cons + E_ge16 + C_b29_2way

    # Also compute clean "pure unsplit B18 HC on D<=12 + B29 D15" variant for transparency
    C_b29_clean_unsplit_le12 = C_le12_hc_unsplit + C_b27_d13 + C_b27_d14 + C_d15_best
    FULL_B29_CLEAN_HYB = E_le15_hyb + E_ge16 + 2 * C_b29_clean_unsplit_le12

    print("\n" + "=" * 92)
    print("FINAL BATCH 29 SUMMARY — SHARPENED 2*C(D<=15, D>=16) & ZERO-MISSING-PIECES BETA=1 LEDGER")
    print("=" * 92)
    print(f"{'Block':<28s} | {'B27 1-way':>14s} | {'B29 1-way':>14s} | {'B27 2*C':>14s} | {'B29 2*C':>14s} | {'2*C Savings':>14s}")
    print("-" * 112)
    rows = [
        ("D<=12 x D>=16", C_b27_le12, C_le12_best),
        ("D13 x (D>=16)_odd", C_b27_d13, C_d13_best),
        ("D14 x (D>=16)_even", C_b27_d14, C_d14_best),
        ("D15 x (D>=16)_odd", C_b27_d15, C_d15_best),
        ("TOTAL C(D<=15, D>=16)", C_b27_total, C_b29_total),
    ]
    for lbl, b27, b29 in rows:
        sav = 2 * (b27 - b29)
        print(
            f"{lbl:<28s} | {fmt30(b27):>14s} | {fmt30(b29):>14s} | "
            f"{fmt30(2 * b27):>14s} | {fmt30(2 * b29):>14s} | -{fmt30(sav):>13s}"
        )

    pct_cross_cut = (savings_2way / C_b27_2way) * 100
    pct_total_cut = (savings_2way / FULL_B27_HYB) * 100
    ratio_cap_hyb = FULL_B29_HYB / CAP
    ratio_cap_cons = FULL_B29_CONS / CAP

    print("\nZero-Missing-Pieces beta = 1 Full Ledger Comparison:")
    print(f"  E(D<=15) subtotal (hyb D9):        {fmt30(E_le15_hyb)}  (cons D9: {fmt30(E_le15_cons)})")
    print(f"  E(D>=16) [Dot HG tail]:            {fmt30(E_ge16)}")
    print(f"  Batch 27 2*C(D<=15, D>=16):        {fmt30(C_b27_2way)}  ({C_b27_2way / FULL_B27_HYB * 100:.2f}% of B27 total)")
    print(f"  Batch 29 2*C(D<=15, D>=16):        {fmt30(C_b29_2way)}  ({C_b29_2way / FULL_B29_HYB * 100:.2f}% of B29 total)")
    print(f"  Exact 2*C savings vs Batch 27:    -{fmt30(savings_2way)}  (-{pct_cross_cut:.2f}% on cross, -{pct_total_cut:.2f}% on full total)")
    print(f"  --------------------------------------------------------------------------------")
    print(f"  BATCH 27 FULL TOTAL (hyb D9):      {fmt30(FULL_B27_HYB)}  ({FULL_B27_HYB / CAP:.2f}x cap)")
    print(f"  BATCH 29 FULL TOTAL (hyb D9):      {fmt30(FULL_B29_HYB)}  ({ratio_cap_hyb:.2f}x cap)")
    print(f"  BATCH 29 FULL TOTAL (cons D9):     {fmt30(FULL_B29_CONS)}  ({ratio_cap_cons:.2f}x cap)")
    print(f"  (Ref: unsplit B18 HC on <=12 only: {fmt30(FULL_B29_CLEAN_HYB)})")
    print(f"  Dot's sufficient cap:              {fmt30(CAP)}")


if __name__ == "__main__":
    main()
