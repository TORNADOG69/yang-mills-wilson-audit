#!/usr/bin/env python3
"""
Batch 18 — Direct Hypercontractive Low x High Cross Bound for D<=12 x D>=22 (and D>=K).

Clean-room exact directed-rounding (fractions.Fraction + integer ceil_isqrt) script that:
  1. Independently replays Dot's check_high_simple_hc_cross.py on raw mitm-mask-audit.out
     (D19..D27 simple high x disjoint high) and checks exact bit-for-bit match against
     high-simple-hc-cross.json (plus checks D13..D18 P2 table from high-simple-hc-cross.json
     and evaluates full 08:15 HG-grid tightening on D19..D27).
  2. Independently replays Dot's check_actual_low_far_hypercontractive.py on
     actual-low-pin.json.out + stratified-low-far.json, verifying exact bit-for-bit match
     against low-far-hypercontractive.json.
  3. Computes direct hypercontractive (HC) cross bounds C_HC(D<=12, D>=K) for
     K in {13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28} using:
       (a) Dot's 07:45 3-point grid {1.42, 1.6, 1.7} (r = 0.240194), and
       (b) Full 08:15 certified HG-grid + HG-direct-grid (109 points, p in [1.01, 2.0])
           with per-charge-sector q optimization and exact Bessel r_1(1) upper bound.
  4. Breaks down D<=12 x D>=22 (and D>=20, 24, 26) by individual low degrees D3..D12
     (including D4, D6, D8, D10, D12 separately) and by center charge sector q.
  5. Compares directly against Batch 15's exact directed-rounding pure-PSD bounds
     (both C_PSD(D<=12, D>=K) and C_PSD(cap, D>=K)), identifies the exact crossover K
     where HC beats PSD, and computes the exact savings and updated full beta=1 ledger.
"""
from fractions import Fraction as F
from collections import defaultdict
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

# Scales
Q_SQRT = 10 ** 42   # Exact rational sqrt ceiling precision (matching Dot's Q=10^42)
S18 = 10 ** 18      # Dot's JSON scale
S30 = 10 ** 30      # Batch 15 internal scale


def ceil_isqrt(n: int) -> int:
    r = isqrt(n)
    return r + (1 if r * r < n else 0)


def ru_dot(x: F) -> F:
    """Dot's exact upper rational sqrt at precision Q = 10^42."""
    return F(isqrt((x.numerator * Q_SQRT * Q_SQRT + x.denominator - 1) // x.denominator) + 1, Q_SQRT)


def ru_exact(x: F) -> F:
    """Tight exact upper rational sqrt at precision Q = 10^42."""
    if x == 0:
        return F(0)
    num = (x.numerator * Q_SQRT * Q_SQRT + x.denominator - 1) // x.denominator
    return F(ceil_isqrt(num), Q_SQRT)


def ceil_scale(x: F, scale: int) -> int:
    return (x.numerator * scale + x.denominator - 1) // x.denominator


def to12_from_S30(x_S: int) -> int:
    return (x_S + 10 ** 18 - 1) // (10 ** 18)


def to12_from_F(x: F) -> int:
    return ceil_scale(x, 10 ** 12)


def fmt12(x12: int) -> str:
    s = str(x12).rjust(13, "0")
    return s[:-12] + "." + s[-12:]


def fmt18(x18: int) -> str:
    s = str(x18).rjust(19, "0")
    return s[:-18] + "." + s[-18:]


def U30(x: F) -> int:
    return ceil_scale(x, S30)


def rt30(x: int) -> int:
    return ceil_isqrt(x * S30)


def sq30(x: int) -> int:
    return (x * x + S30 - 1) // S30


@lru_cache(None)
def bessel_I_bounds(n: int, b: F):
    """Exact lower and upper rational bounds for modified Bessel I_n(b)."""
    x = b / 2
    z = sum(x ** (n + 2 * k) / F(fac(k) * fac(n + k)) for k in range(41))
    u = x ** (n + 82) / F(fac(41) * fac(n + 41))
    assert x * x / F(42 * (42 + n)) < F(1, 2)
    return z, z + 2 * u


def load_hg_params():
    """Load 07:45 3-point grid and full 08:15 certified HG-grid + HG-direct-grid."""
    params_3 = [
        (F("1.42"), F(".5545"), F(3500), "0745-direct"),
        (F("1.6"), F(".7069"), F(157835), "0745-direct"),
        (F("1.7"), F(".7849"), F(1215745), "0745-direct"),
    ]
    params_full = list(params_3) + [
        (F(2), F(1), F("3490246064.539"), "beta2-exact"),
    ]
    for p, s, a in json.loads((R815 / "HG-grid.json").read_text()):
        params_full.append((F(p), F(s), F(a), "0815-interp"))
    for p, s, a in json.loads((R815 / "HG-direct-grid.json").read_text()):
        params_full.append((F(p), F(s), F(a), "0815-direct"))

    for p, s, N, src in params_full:
        assert s ** 81 <= (p - 1) ** 55, f"Hypercontractive condition failed for p={p}, s={s} ({src})"
    return params_3, params_full


def build_batch15_eval(params_full):
    """Exact Batch 15 HG/density-mark self evaluator (for PSD comparison at all cutoffs K)."""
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

    def eval_degree_set(deg_list, include_tail=False):
        sec_E = [0] * 8
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old = {}
            hg = {}
            for M in ms:
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U30(dens[M] * mult * tail(r_b15 * r_b15)) if include_tail else 0
                for d in deg_list:
                    tot_old += U30(dens[M] * mult * G[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (p, s, a, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_list:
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
        return sec_E

    return eval_degree_set, N_deg


def replay_high_simple_hc_cross(params_3, params_full):
    """Part 1: Independent exact replay of Dot's check_high_simple_hc_cross.py."""
    print("=" * 84)
    print("PART 1: INDEPENDENT EXACT REPLAY OF DOT'S check_high_simple_hc_cross.py")
    print("=" * 84)

    r2_8 = bessel_I_bounds(3, F(8))[1] / bessel_I_bounds(1, F(8))[0]
    r1_4 = bessel_I_bounds(2, F(4))[1] / bessel_I_bounds(1, F(4))[0]
    r_dot = F(".240194")
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    assert r_exact < F(240193723871, 10 ** 12) < r_dot

    h = defaultdict(int)
    raw_lines = 0
    for line in (Z745 / "mitm-mask-audit.out").read_text().splitlines():
        if line.startswith("H "):
            _, d, q, k, n = line.split()
            d, q, k, n = map(int, (d, q, k, n))
            assert 19 <= d <= 27
            h[d, q, k] += n
            raw_lines += 1

    P2 = defaultdict(F)
    A = defaultdict(F)
    cnt = defaultdict(int)
    for (d, q, k), n in h.items():
        c = q.bit_count()
        m = F(n * 81, d * comb(3, c))
        cnt[d, c] += n
        P2[d, c] += m * (r_dot ** d) * (1 + 3 * (r2_8 ** k))
        if c == 0:
            A[d, c] += m * (r_dot ** d) * 4 * (r1_4 ** (2 * k))

    # Verify exact owner census counts for D19..D27
    expected_counts = {
        19: (573484752, 597463776),
        20: (1077308748, 1110407508),
        21: (1850327928, 1893101112),
        22: (2693401308, 2745835740),
        23: (3375266544, 3432154032),
        24: (3375318114, 3416308632),
        25: (2590062912, 2608249248),
        26: (1323015768, 1326701376),
        27: (339326640, 339397920),
    }
    for d, (a, b) in expected_counts.items():
        for c, x in ([(1, a), (3, b)] if d % 2 else [(0, a), (2, b)]):
            assert F(cnt[d, c] * 81, d * comb(3, c)) == x

    ref = json.loads((Z745 / "high-simple-hc-cross.json").read_text())
    assert int(ref["scale"]) == S18
    for d in range(19, 28):
        got = [ceil_scale(P2[d, q], S18) for q in range(4)]
        assert got == ref["P2"][str(d)], f"P2[{d}] mismatch: {got} != {ref['P2'][str(d)]}"

    pp_19_27 = [sum(P2[d, q] for d in range(19, 28)) for q in range(4)]
    aa_19_27 = sum(A[d, 0] for d in range(19, 28))
    W_19_27 = [
        pp_19_27[q] + aa_19_27 + 2 * ru_dot(pp_19_27[q] * aa_19_27) if q == 0 else pp_19_27[q]
        for q in range(4)
    ]

    print(f"Raw mitm-mask-audit.out lines parsed: {raw_lines} (D19..D27)")
    print("  All 9 degree charge counts (D19..D27): EXACT MATCH")
    print("  All 9 degree P2[d,q] vectors (10^-18): EXACT BIT-FOR-BIT MATCH with high-simple-hc-cross.json")
    print(f"  Neutral A(D19..D27) = {fmt18(ceil_scale(aa_19_27, S18))}")
    print("\nD19..D27 pure-simple x disjoint D>=K (one-way, 10^-18 ceilings):")
    print(f"  {'K':>2s} | {'Dot 3-param (exact match)':>24s} | {'Full 08:15 grid (per-q)':>24s} | {'Ratio':>7s}")
    for cutoff in range(20, 33, 2):
        v3 = min(
            sum(comb(3, q) * W_19_27[q] * N * (r_dot / s) ** (cutoff + (cutoff % 2 != q % 2)) for q in range(4))
            for p, s, N, _ in params_3
        )
        v3_18 = ceil_scale(v3, S18)
        assert v3_18 == ref["bound"][f"19-27,{cutoff}"], f"19-27,{cutoff} mismatch"

        vfull = F(0)
        for q in range(4):
            dq = cutoff + (cutoff % 2 != q % 2)
            vfull += min(comb(3, q) * W_19_27[q] * N * (r_exact / s) ** dq for p, s, N, _ in params_full)
        vfull_18 = ceil_scale(vfull, S18)
        print(f"  {cutoff:2d} | {fmt18(v3_18):>24s} | {fmt18(vfull_18):>24s} | {v3_18 / vfull_18:6.3f}x")

    # Note on D13..D18: raw 0645 census file not bundled in dot_r7_0815; verify consistency from JSON P2 table
    print("\nNote on D13..D18: raw 0645 rooted census file is not bundled in dot_r7_0815/;")
    print("checking D13..D18 P2-only (A=0 lower check) vs high-simple-hc-cross.json:")
    P2_13_18 = [sum(F(ref["P2"][str(d)][q], S18) for d in range(13, 19)) for q in range(4)]
    for cutoff in [20, 22, 24, 26, 28]:
        v_noA = min(
            sum(comb(3, q) * P2_13_18[q] * N * (r_dot / s) ** (cutoff + (cutoff % 2 != q % 2)) for q in range(4))
            for p, s, N, _ in params_3
        )
        v_ref = ref["bound"][f"13-18,{cutoff}"]
        v_noA_18 = ceil_scale(v_noA, S18)
        diff = v_ref - v_noA_18
        assert diff >= 0
        print(f"  13-18, K={cutoff:2d}: JSON={fmt18(v_ref)} | P2-only={fmt18(v_noA_18)} | neutral A-term={fmt18(diff)}")


def replay_and_extend_low_high_hc(params_3, params_full, eval_degree_set, N_deg):
    """Parts 2-5: Replay Dot's low-far HC, extend to full 08:15 grid, compare vs Batch 15 PSD."""
    print("\n" + "=" * 84)
    print("PART 2: INDEPENDENT EXACT REPLAY OF DOT'S check_actual_low_far_hypercontractive.py")
    print("=" * 84)

    j_pin = json.loads((Z745 / "actual-low-pin.json.out").read_text().splitlines()[-1])
    assert int(j_pin["scale"]) == S18
    P2 = {(int(d), q): F(x, S18) for d, v in j_pin["P2"].items() for q, x in enumerate(v)}
    A_lo = F(".117410")
    r_dot = F(".240194")
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]

    density = json.loads((Z745 / "stratified-low-far.json").read_text())["result"]
    ref_lf = json.loads((Z745 / "low-far-hypercontractive.json").read_text())["result"]

    matched_keys = 0
    for ell in range(3, 13):
        p2 = [sum(P2.get((d, q), F(0)) for d in range(3, ell + 1)) for q in range(4)]
        W = [p2[q] + A_lo + 2 * ru_dot(p2[q] * A_lo) if q == 0 else p2[q] for q in range(4)]
        for d in range(max(ell + 1, 14), 33, 2):
            vals, middle, mix = [], [], []
            for p, s, N, _ in params_3:
                w = [comb(3, q) * W[q] * N * (r_dot / s) ** (d + (d % 2 != q % 2)) for q in range(4)]
                vals.append(sum(w))
                middle.append(
                    sum(comb(3, q) * W[q] * N * (r_dot / s) ** max(d + (d % 2 != q % 2), 18 - 3 * q) for q in range(4))
                )
                g = F(".7") * ru_dot(ru_dot(s))
                mix.append(sum(w) * g)
            allcap, m0, mixed = min(vals), min(middle), min(mix)
            k = f"{ell},{d}"
            if k in density:
                ar = [F(x, S18) for x in density[k]["M"]]
                strat = min(m0, ar[0]) + sum(ar[1:])
                cap = min(allcap, strat, sum(ar))
            else:
                cap = allcap
            got = {"hc_all": ceil_scale(allcap, S18), "hc_M0": ceil_scale(m0, S18), "hc_mixed": ceil_scale(mixed, S18), "best": ceil_scale(cap, S18)}
            assert got == ref_lf[k], f"Mismatch at {k}: {got} != {ref_lf[k]}"
            matched_keys += 1

    print(f"Verified ALL {matched_keys} (ell, cutoff) entries against low-far-hypercontractive.json: EXACT BIT-FOR-BIT MATCH!")

    # Part 3: Direct HC cross for D<=12 x D>=K vs Batch 15 PSD (K = 13..28)
    print("\n" + "=" * 84)
    print("PART 3: DIRECT HC CROSS C_HC(D<=12, D>=K) VS BATCH 15 PSD (K = 13..28)")
    print("=" * 84)

    p2_12 = [sum(P2.get((d, q), F(0)) for d in range(3, 13)) for q in range(4)]
    W_12 = [p2_12[q] + A_lo + 2 * ru_exact(p2_12[q] * A_lo) if q == 0 else p2_12[q] for q in range(4)]

    # Batch 15 exact constants (in S30)
    E_le11 = 14396635984 * (10 ** 18)
    E_m12 = 3401670976 * (10 ** 18)
    E_p12 = 3445823476 * (10 ** 18)
    E_le12 = E_le11 + E_m12 + E_p12
    CAP_S30 = 14634589613 * (10 ** 18)

    def hc_full_per_q(W_vec, K, r_val):
        tot = F(0)
        per_q = []
        best_p = []
        for q in range(4):
            dq = K + (K % 2 != q % 2)
            val, bp, bsrc = min(
                (comb(3, q) * W_vec[q] * N * (r_val / s) ** dq, p, src)
                for p, s, N, src in params_full
            )
            tot += val
            per_q.append(val)
            best_p.append((str(bp), bsrc))
        return tot, per_q, best_p

    def hc_3param(W_vec, K, r_val):
        return min(
            sum(comb(3, q) * W_vec[q] * N * (r_val / s) ** (K + (K % 2 != q % 2)) for q in range(4))
            for p, s, N, _ in params_3
        )

    print(
        f"{'K':>2s} | {'C_PSD(D<=12,>=K)':>16s} | {'C_PSD(cap,>=K)':>16s} | "
        f"{'C_HC_3p(<=12)':>16s} | {'C_HC_full(<=12)':>16s} | {'PSD/HC':>8s} | {'cap/HC':>8s} | {'Opt p (e/o)'}"
    )
    print("-" * 118)
    hc_results = {}
    psd_results = {}
    for K in [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28]:
        sec_K = eval_degree_set(list(range(K, N_deg)), include_tail=True)
        eK = sum(sec_K)
        c_psd_12 = ceil_isqrt(E_le12 * eK)
        c_psd_cap = ceil_isqrt(CAP_S30 * eK)
        c_hc3 = hc_3param(W_12, K, r_dot)
        c_hcf, per_q, best_p = hc_full_per_q(W_12, K, r_exact)

        c_psd_12_12 = to12_from_S30(c_psd_12)
        c_psd_cap_12 = to12_from_S30(c_psd_cap)
        c_hc3_12 = to12_from_F(c_hc3)
        c_hcf_12 = to12_from_F(c_hcf)

        hc_results[K] = (c_hcf, c_hc3, per_q, best_p)
        psd_results[K] = (eK, c_psd_12, c_psd_cap)

        ratio_12 = c_psd_12_12 / c_hcf_12
        ratio_cap = c_psd_cap_12 / c_hcf_12
        pe, po = best_p[0][0], best_p[1][0]
        print(
            f"{K:2d} | {fmt12(c_psd_12_12):>16s} | {fmt12(c_psd_cap_12):>16s} | "
            f"{fmt12(c_hc3_12):>16s} | {fmt12(c_hcf_12):>16s} | {ratio_12:7.2f}x | {ratio_cap:7.2f}x | {pe} / {po}"
        )

    # Verify exact Batch 15 numbers at K=22
    assert to12_from_S30(psd_results[22][1]) == 4126365836
    assert to12_from_S30(psd_results[22][2]) == 3424826093
    assert to12_from_S30(2 * psd_results[22][1]) == 8252731672
    assert to12_from_S30(2 * psd_results[22][2]) == 6849652186

    # Part 4: Per-degree breakdown of D<=12 x D>=22 (and D>=20, 24, 26)
    print("\n" + "=" * 84)
    print("PART 4: INDIVIDUAL LOW DEGREES D3..D12 AGAINST D>=20, D>=22, D>=24, D>=26")
    print("=" * 84)
    print("Note: Odd degrees (D3,5,7,9,11) have zero neutral sector (A=0 exact).")
    print("      Even degrees (D4,6,8,10,12) are shown both P2-only (A=0) and with full A_tot=0.117410")
    print("      conservatively assigned to that single degree; combined D<=12 assigns A_tot ONCE.")
    print(f"{'Low':>6s} | {'D>=20 (full HC)':>16s} | {'D>=22 (full HC)':>16s} | {'D>=24 (full HC)':>16s} | {'D>=26 (full HC)':>16s}")
    print("-" * 82)
    for d in range(3, 13):
        p2_d = [P2.get((d, q), F(0)) for q in range(4)]
        vals_noA = [to12_from_F(hc_full_per_q(p2_d, K, r_exact)[0]) for K in [20, 22, 24, 26]]
        tag = f"D{d}" + ("*" if d % 2 == 0 else " ")
        print(
            f"{tag:>6s} | {fmt12(vals_noA[0]):>16s} | {fmt12(vals_noA[1]):>16s} | "
            f"{fmt12(vals_noA[2]):>16s} | {fmt12(vals_noA[3]):>16s}"
        )
        if d % 2 == 0:
            W_d_cons = [p2_d[q] + A_lo + 2 * ru_exact(p2_d[q] * A_lo) if q == 0 else p2_d[q] for q in range(4)]
            vals_wA = [to12_from_F(hc_full_per_q(W_d_cons, K, r_exact)[0]) for K in [20, 22, 24, 26]]
            print(
                f"{f'D{d}+A':>6s} | {fmt12(vals_wA[0]):>16s} | {fmt12(vals_wA[1]):>16s} | "
                f"{fmt12(vals_wA[2]):>16s} | {fmt12(vals_wA[3]):>16s}"
            )
    vals_all = [to12_from_F(hc_results[K][0]) for K in [20, 22, 24, 26]]
    print("-" * 82)
    print(
        f"{'D<=12':>6s} | {fmt12(vals_all[0]):>16s} | {fmt12(vals_all[1]):>16s} | "
        f"{fmt12(vals_all[2]):>16s} | {fmt12(vals_all[3]):>16s}"
    )

    # Sector-by-sector breakdown of D<=12 x D>=22
    c_hcf_22, c_hc3_22, per_q_22, best_p_22 = hc_results[22]
    print("\nSector breakdown of C_HC_full(D<=12, D>=22):")
    sec_names = ["Neutral (q=0, mult 1)", "Single  (q=1,2,4, mult 3)", "Double  (q=3,5,6, mult 3)", "Triple  (q=7, mult 1)"]
    for q in range(4):
        print(f"  {sec_names[q]:<26s}: {fmt18(ceil_scale(per_q_22[q], S18))}  (opt p={best_p_22[q][0]}, {best_p_22[q][1]})")
    print(f"  {'TOTAL one-way':<26s}: {fmt18(ceil_scale(c_hcf_22, S18))}  (ceil12: {fmt12(to12_from_F(c_hcf_22))})")
    print(f"  {'TOTAL two-way (2*C)':<26s}: {fmt18(ceil_scale(2 * c_hcf_22, S18))}  (ceil12: {fmt12(to12_from_F(2 * c_hcf_22))})")

    # Part 5: Exact savings and updated full beta = 1 ledger
    print("\n" + "=" * 84)
    print("PART 5: EXACT SAVINGS AND UPDATED BATCH 15 -> BATCH 18 BETA = 1 LEDGER")
    print("=" * 84)

    sec_13_21 = eval_degree_set(list(range(13, 22)), include_tail=False)
    E_13_21 = sum(sec_13_21)
    sec_ge22 = eval_degree_set(list(range(22, N_deg)), include_tail=True)
    E_ge22 = sum(sec_ge22)
    sec_ge13 = eval_degree_set(list(range(13, N_deg)), include_tail=True)
    E_ge13 = sum(sec_ge13)

    C_le12_1321_psd = ceil_isqrt(E_le12 * E_13_21)
    C_le12_ge22_psd = ceil_isqrt(E_le12 * E_ge22)
    C_1321_ge22_psd = sum(ceil_isqrt(sec_13_21[q] * sec_ge22[q]) for q in range(8))
    C_le12_ge13_psd = ceil_isqrt(E_le12 * E_ge13)

    # Batch 15 totals
    B15_SPLIT = E_le12 + E_13_21 + E_ge22 + 2 * (C_le12_1321_psd + C_le12_ge22_psd + C_1321_ge22_psd)
    B15_UNIFIED = E_le12 + E_ge13 + 2 * C_le12_ge13_psd
    assert to12_from_S30(B15_SPLIT) == 1800465710591
    assert to12_from_S30(B15_UNIFIED) == 1733382672259

    # Batch 18A: Replace ONLY C_PSD(D<=12, D>=22) with C_HC_full(D<=12, D>=22) in Method A
    C_le12_ge22_hc_S30 = U30(c_hcf_22)
    B18_SPLIT = E_le12 + E_13_21 + E_ge22 + 2 * (C_le12_1321_psd + C_le12_ge22_hc_S30 + C_1321_ge22_psd)
    savings_ge22_2way = 2 * C_le12_ge22_psd - 2 * C_le12_ge22_hc_S30

    # Batch 18B: Best hybrid split of C(D<=12, D>=13) = C_PSD(D<=12, D13..K-1) + C_HC(D<=12, D>=K)
    # Keeping unified E(D>=13) for self + internal crosses of D>=13!
    # Wait: by linearity of cross in the right-hand block:
    # C(D<=12, D>=13) = C(D<=12, D13..K-1) + C(D<=12, D>=K) <= C_PSD(D<=12, D13..K-1) + C_HC(D<=12, D>=K)!
    print("Hybrid C(D<=12, D>=13) = C_PSD(D<=12, D13..K-1) + C_HC_full(D<=12, D>=K):")
    best_hybrid_C = C_le12_ge13_psd
    best_K = None
    for K in [14, 15, 16, 17, 18, 19, 20, 22]:
        sec_lo_hi = eval_degree_set(list(range(13, K)), include_tail=False)
        E_lo_hi = sum(sec_lo_hi)
        c_psd_part = ceil_isqrt(E_le12 * E_lo_hi)
        c_hc_part = U30(hc_results[K][0])
        c_tot = c_psd_part + c_hc_part
        print(
            f"  Split at K={K:2d}: C_PSD(<=12, 13..{K-1})={fmt12(to12_from_S30(c_psd_part))} + "
            f"C_HC(<=12, >={K})={fmt12(to12_from_S30(c_hc_part))} = {fmt12(to12_from_S30(c_tot))}"
        )
        if c_tot < best_hybrid_C:
            best_hybrid_C = c_tot
            best_K = K

    B18_UNIFIED_HYBRID = E_le12 + E_ge13 + 2 * best_hybrid_C

    print("\nSummary of Direct HC Cross Impact on D<=12 x D>=22:")
    print(f"  Batch 15 C_PSD(D<=12, D>=22):           {fmt12(to12_from_S30(C_le12_ge22_psd))}  (2*C = {fmt12(to12_from_S30(2 * C_le12_ge22_psd))})")
    print(f"  Batch 15 C_PSD(cap,   D>=22):           {fmt12(to12_from_S30(psd_results[22][2]))}  (2*C = {fmt12(to12_from_S30(2 * psd_results[22][2]))})")
    print(f"  Batch 18 C_HC_3p(D<=12, D>=22):         {fmt12(to12_from_F(c_hc3_22))}  (2*C = {fmt12(to12_from_F(2 * c_hc3_22))})")
    print(f"  Batch 18 C_HC_full(D<=12, D>=22):       {fmt12(to12_from_F(c_hcf_22))}  (2*C = {fmt12(to12_from_F(2 * c_hcf_22))})")
    print(f"  Improvement factor vs PSD(D<=12):       {C_le12_ge22_psd / C_le12_ge22_hc_S30:.2f}x")
    print(f"  Improvement factor vs PSD(cap):         {psd_results[22][2] / C_le12_ge22_hc_S30:.2f}x")
    print(f"  Exact 2*C savings on D<=12 x D>=22:    -{fmt12(to12_from_S30(savings_ge22_2way))} ({to12_from_S30(savings_ge22_2way) / 14634589613 * 100:.1f}% of Dot's cap!)")

    print("\nUpdated Complete beta = 1 Full Ledger (ZERO missing pieces):")
    print(f"  Batch 15 Method A (split 13..21 / >=22):   {fmt12(to12_from_S30(B15_SPLIT))}")
    print(f"  Batch 18 Method A (HC on <=12 x >=22):     {fmt12(to12_from_S30(B18_SPLIT))}  (saved {fmt12(to12_from_S30(B15_SPLIT - B18_SPLIT))})")
    print(f"  Batch 15 Method B (unified D>=13 PSD):     {fmt12(to12_from_S30(B15_UNIFIED))}")
    print(f"  Batch 18 Method B (hybrid split K={best_K}):     {fmt12(to12_from_S30(B18_UNIFIED_HYBRID))}  (saved {fmt12(to12_from_S30(B15_UNIFIED - B18_UNIFIED_HYBRID))})")
    print(f"  Dot's sufficient cap:                      {fmt12(14634589613)}")

    # Idealized D>=K tail budget: E(D>=K) + 2*C_HC(D<=12, D>=K) vs Batch 15's E(D>=K) + 2*C_PSD(cap, D>=K)
    print("\nIdealized High-Tail Budget for D<=12 vs D>=K (E(D>=K) + 2*C):")
    print(f"  {'K':>2s} | {'E(D>=K)':>14s} | {'B15: E+2*PSD(cap)':>18s} | {'B18: E+2*HC(<=12)':>18s} | {'B18 % of cap':>12s}")
    for K in [18, 20, 22, 24, 26]:
        eK = psd_results[K][0]
        b15_tot = eK + 2 * psd_results[K][2]
        b18_tot = eK + 2 * U30(hc_results[K][0])
        pct = to12_from_S30(b18_tot) / 14634589613 * 100
        print(
            f"  {K:2d} | {fmt12(to12_from_S30(eK)):>14s} | {fmt12(to12_from_S30(b15_tot)):>18s} | "
            f"{fmt12(to12_from_S30(b18_tot)):>18s} | {pct:11.2f}%"
        )


def main():
    params_3, params_full = load_hg_params()
    eval_degree_set, N_deg = build_batch15_eval(params_full)
    replay_high_simple_hc_cross(params_3, params_full)
    replay_and_extend_low_high_hc(params_3, params_full, eval_degree_set, N_deg)


if __name__ == "__main__":
    main()
