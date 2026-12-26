#!/usr/bin/env python3
"""
Batch 15 (Priority #4) — Exact Directed-Rounding Upper Bounds for:
  1. Individual degrees D13, D14, ..., D21 (self terms by center sector q = 0..7)
  2. Combined middle block D13..D21 (all self terms + all internal crosses 13 <= d < d' <= 21)
  3. Crosses between D<=12 and D13..D21
  4. Crosses between D<=21 and D>=22 (both split D<=12 x D>=22 + D13..21 x D>=22 AND
     combined D>=13 HG block vs D<=12)
  5. Complete, ZERO-MISSING-PIECES full beta = 1 ledger vs Dot's cap 0.014634589613!

Uses exact Python Fractions + integer ceil_isqrt (scale S = 10^30, output ceilings in 10^-12),
replaying Dot's certified HG + density-mark strata G[M][q][d] from far-tail-independent-output.txt
and HG-grid.json / HG-direct-grid.json.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb, isqrt
import json

S = 10 ** 30
ROOT_DIR = Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")


def U(x: F) -> int:
    return (x.numerator * S + x.denominator - 1) // x.denominator


def crt(x: int) -> int:
    r = isqrt(x)
    return r + (1 if r * r < x else 0)


def rt(x: int) -> int:
    return crt(x * S)


def sq(x: int) -> int:
    return (x * x + S - 1) // S


def to12(x_S: int) -> int:
    return (x_S + 10 ** 18 - 1) // (10 ** 18)


def fmt12(x12: int) -> str:
    s = str(x12).rjust(13, "0")
    return s[:-12] + "." + s[-12:]


def main():
    j = json.loads((ROOT_DIR / "r7-dec25-0615-root" / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j["strata"]
    N = 90
    r = F(240193723871, 10 ** 12)
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]
    params = [
        (F("1.42"), F(".5545"), F(3500)),
        (F("1.6"), F(".7069"), F(157835)),
        (F("1.7"), F(".7849"), F(1215745)),
        (F(2), F(1), F("3490246064.539")),
    ]
    params += [(F(p), F(s), F(a)) for p, s, a in json.load(open(ROOT_DIR / "r7-dec25-0815-root" / "HG-grid.json"))]
    dg_path = ROOT_DIR / "r7-dec25-0815-root" / "HG-direct-grid.json"
    if dg_path.exists():
        params += [(F(p), F(s), F(a)) for p, s, a in json.load(open(dg_path))]
    for p, s, a in params:
        assert s ** 81 <= (p - 1) ** 55, f"HG condition failed for p={p}, s={s}"

    u = F(".15")
    det = (1 - u * u) ** 54
    for l, m in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - l * u + 5 * u * u) ** m
    assert det > 0
    gas = 1 / (det ** 2)

    def tail(t: F) -> F:
        assert 0 < t < u
        return (t / u) ** N * gas

    params = [(p, s, a) for p, s, a in params if r * r / s < u]
    par = [(p, s, a, [a * (r * r / s) ** d for d in range(N)], U(a * tail(r * r / s))) for p, s, a in params]
    RR = [r ** (2 * d) for d in range(N)]

    def eval_degree_set(deg_list, include_tail=False):
        """
        Exact directed-rounding HG/density-mark self bound for degree subset deg_list
        (plus optional infinite tail d >= N), broken down by all 8 center sectors q = 0..7.
        Within a fixed subset of M and fixed (p, s, a), the AM-GM HG sum bounds ALL self
        AND internal cross terms across deg_list simultaneously!
        """
        sec_E = [0] * 8
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old = {}
            hg = {}
            for M in ms:
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U(dens[M] * mult * tail(r * r)) if include_tail else 0
                for d in deg_list:
                    tot_old += U(dens[M] * mult * G[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (p, s, a, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_list:
                        tot_hg += U(G[M][q][d] * pw[d])
                    hg[M, i] = tot_hg
            caps = {}
            for bit in range(1, 1 << len(ms)):
                incl = [M for M in ms if (bit >> M) & 1]
                v_hg = min(sum(hg[M, i] for M in incl) for i in range(len(par)))
                v_old = sq(sum(rt(old[M]) for M in incl))
                caps[bit] = min(v_hg, v_old)
            dp = {0: 0}
            for bit in range(1, 1 << len(ms)):
                dp[bit] = rt(caps[bit])
                sub = (bit - 1) & bit
                while sub:
                    v = dp[sub] + dp[bit ^ sub]
                    if v < dp[bit]:
                        dp[bit] = v
                    sub = (sub - 1) & bit
            sec_E[q] = sq(dp[(1 << len(ms)) - 1])
        return sec_E

    # 1. Sanity check: D >= 22 (degrees 22..89 + tail) and D >= 13 match Dot's HG-stratified-far-self-amgm-final.json bit-for-bit!
    dot_hg = json.load(open(ROOT_DIR / "r7-dec25-0815-root" / "HG-stratified-far-self-amgm-final.json"))["result"]
    sec_ge22 = eval_degree_set(list(range(22, N)), include_tail=True)
    E_ge22 = sum(sec_ge22)
    print(f"Sanity check D>=22 self (exact 10^30): {E_ge22} (Dot: {dot_hg['22']['E']}, ceil12: {fmt12(to12(E_ge22))})")
    assert E_ge22 == dot_hg["22"]["E"], f"Mismatch: {E_ge22} != {dot_hg['22']['E']}"

    sec_ge13 = eval_degree_set(list(range(13, N)), include_tail=True)
    E_ge13 = sum(sec_ge13)
    print(f"Sanity check D>=13 self (exact 10^30): {E_ge13} (Dot: {dot_hg['13']['E']}, ceil12: {fmt12(to12(E_ge13))})")
    assert E_ge13 == dot_hg["13"]["E"], f"Mismatch: {E_ge13} != {dot_hg['13']['E']}"

    # 2. Individual degrees D13 .. D21 (self term per degree, by sector class N/S/D/T)
    print("\n=== 1. INDIVIDUAL DEGREE SELF BOUNDS D13..D21 (EXACT DIRECTED HG/DENSITY-MARK) ===")
    print(f"{'Deg':>4s} | {'Neutral(q=0)':>14s} | {'Single(3x)':>14s} | {'Double(3x)':>14s} | {'Triple(q=7)':>14s} | {'TOTAL E(d)':>14s}")
    indiv_sec = {}
    for d in range(13, 22):
        sec = eval_degree_set([d], include_tail=False)
        indiv_sec[d] = sec
        eN = sec[0]
        eS = sec[1] + sec[2] + sec[4]
        eD = sec[3] + sec[5] + sec[6]
        eT = sec[7]
        eTot = sum(sec)
        print(f"D{d:2d}  | {fmt12(to12(eN)):>14s} | {fmt12(to12(eS)):>14s} | {fmt12(to12(eD)):>14s} | {fmt12(to12(eT)):>14s} | {fmt12(to12(eTot)):>14s}")

    # 3. Combined block D13..D21 (self + ALL internal crosses 13 <= d < d' <= 21)
    sec_13_21 = eval_degree_set(list(range(13, 22)), include_tail=False)
    E_13_21 = sum(sec_13_21)
    # Compare with naive pairwise PSD over d=13..21: (sum_d sqrt(E_q(d)))^2
    E_13_21_psd_naive = sum(sq(sum(rt(indiv_sec[d][q]) for d in range(13, 22))) for q in range(8))
    print("\n=== 2. COMBINED D13..D21 BLOCK (SELF + ALL INTERNAL CROSSES) ===")
    print(f"  Combined HG block E(D13..D21):       {fmt12(to12(E_13_21))}")
    print(f"    Neutral (q=0):                     {fmt12(to12(sec_13_21[0]))}")
    print(f"    Single  (q=1,2,4):                 {fmt12(to12(sec_13_21[1]+sec_13_21[2]+sec_13_21[4]))}")
    print(f"    Double  (q=3,5,6):                 {fmt12(to12(sec_13_21[3]+sec_13_21[5]+sec_13_21[6]))}")
    print(f"    Triple  (q=7):                     {fmt12(to12(sec_13_21[7]))}")
    print(f"  (Naive pairwise PSD over D13..D21):  {fmt12(to12(E_13_21_psd_naive))} (combined HG is {E_13_21_psd_naive/E_13_21:.2f}x tighter!)")

    # 4. Crosses: D<=12 x D13..21, D<=12 x D>=22, D13..21 x D>=22, and D<=21 x D>=22
    # Known D<=12 total self bound (all sectors combined):
    #   D<=11 (Dot provisional) = 0.014396635984
    #   D12 mixed12 (08:15)     = 0.003401670976
    #   D12 pure12 (Batch 12)   = 0.003445823476
    #   D<=12 TOTAL             = 0.021244130436
    # Note: by Cauchy-Schwarz across sectors q=0..7, sum_q sqrt(A_q B_q) <= sqrt((sum A_q)(sum B_q)),
    # so using total E(D<=12) with total E(Y) is 100% rigorous (slightly conservative vs per-sector).
    E_le11 = 14396635984 * (10 ** 18)
    E_m12 = 3401670976 * (10 ** 18)
    E_p12 = 3445823476 * (10 ** 18)
    E_le12 = E_le11 + E_m12 + E_p12

    # One-way crosses (exact integer ceil_isqrt in scale S = 10^30):
    def psd_S(a_S, b_S):
        return crt(a_S * b_S)

    C_le12_1321 = psd_S(E_le12, E_13_21)
    C_le12_ge22 = psd_S(E_le12, E_ge22)
    C_1321_ge22_sec = sum(psd_S(sec_13_21[q], sec_ge22[q]) for q in range(8))
    C_le21_ge22_split = C_le12_ge22 + C_1321_ge22_sec

    # Also combined D<=12 x D>=13 (where D>=13 already includes D13..21, D>=22, and 2*C(D13..21, D>=22)!)
    C_le12_ge13 = psd_S(E_le12, E_ge13)

    # Full beta = 1 total (ZERO MISSING PIECES!):
    # Method A (split at 21/22): E(D<=12) + E(D13..21) + E(D>=22) + 2*(C(<=12, 13..21) + C(<=12, >=22) + C(13..21, >=22))
    FULL_SPLIT = E_le12 + E_13_21 + E_ge22 + 2 * (C_le12_1321 + C_le12_ge22 + C_1321_ge22_sec)
    # Method B (single D>=13 HG tail): E(D<=12) + E(D>=13) + 2*C(D<=12, D>=13)
    FULL_COMBINED = E_le12 + E_ge13 + 2 * C_le12_ge13

    print("\n=== 3. CROSS TERMS (ONE-WAY, EXACT DIRECTED 10^-12 CEILINGS) ===")
    print(f"  C(D<=12,   D13..D21) [PSD]:                  {fmt12(to12(C_le12_1321))}")
    print(f"  C(D<=12,   D>=22)    [PSD]:                  {fmt12(to12(C_le12_ge22))}")
    print(f"  C(D13..21, D>=22)    [sector-by-sector PSD]: {fmt12(to12(C_1321_ge22_sec))}")
    print(f"  >>> C(D<=21, D>=22) TOTAL (one-way):         {fmt12(to12(C_le21_ge22_split))}")
    print(f"  (Compare: C(D<=12, D>=13) combined PSD):     {fmt12(to12(C_le12_ge13))}")

    CAP = 14634589613
    print("\n=== 4. COMPLETE BETA = 1 FULL LEDGER (ZERO MISSING PIECES) VS CAP 0.014634589613 ===")
    print(f"  D <= 11 (Dot provisional):                   {fmt12(to12(E_le11))}")
    print(f"  D12 mixed12 (08:15 assembly):                {fmt12(to12(E_m12))}")
    print(f"  D12 pure12  (Batch 12 directed):             {fmt12(to12(E_p12))}")
    print(f"  D13..D21    (self + internal crosses):       {fmt12(to12(E_13_21))}")
    print(f"  2 * C(D<=12, D13..D21):                      {fmt12(to12(2 * C_le12_1321))}")
    print(f"  D >= 22     (all-label high self):           {fmt12(to12(E_ge22))}")
    print(f"  2 * C(D<=21, D>=22):                         {fmt12(to12(2 * C_le21_ge22_split))}")
    print(f"  ----------------------------------------------------------------")
    print(f"  FULL TOTAL (Method A, split 13..21 / >=22):  {fmt12(to12(FULL_SPLIT))}  ({to12(FULL_SPLIT)/CAP:.2f}x cap)")
    print(f"  FULL TOTAL (Method B, unified D>=13 HG):     {fmt12(to12(FULL_COMBINED))}  ({to12(FULL_COMBINED)/CAP:.2f}x cap)")
    print(f"  Cap:                                         {fmt12(CAP)}")
    print(f"  Overage (Method B - Cap):                   +{fmt12(to12(FULL_COMBINED) - CAP)}")

    # 5. Optimal cutoff sensitivity: what if we could shrink D<=K to Dot's target and use HG for D>=K+1?
    print("\n=== 5. CUTOFF SENSITIVITY: HG TAIL E(D>=K) + 2*sqrt(CAP * E(D>=K)) ===")
    for K in range(18, 28):
        sec_K = eval_degree_set(list(range(K, N)), include_tail=True)
        eK = sum(sec_K)
        cK = psd_S(CAP * (10 ** 18), eK)
        tot_add = eK + 2 * cK
        print(f"  K={K:2d}: E(D>={K})={fmt12(to12(eK))} | 2*C(cap, D>={K})={fmt12(to12(2*cK))} | tail+cross={fmt12(to12(tot_add))}")


if __name__ == "__main__":
    main()
