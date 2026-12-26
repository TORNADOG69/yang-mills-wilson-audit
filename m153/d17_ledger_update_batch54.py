#!/usr/bin/env python3
"""
Batch 54 — Exact Directed-Rounding Full D17 Lower Increment + 6-Block Direct Gauge-Tree HC Cross
`2*C(D<=17, D>=18)` + Updated Zero-Missing-Pieces beta = 1 Full Ledger.

Clean-room 100% pure-Fraction / pure-integer directed-rounding arithmetic (scale S = 10^30,
output ceilings in 10^-12, ZERO floating-point arithmetic in any bound, grid certification,
or ledger assembly):

  1. Replays Dot's E(D>=16) (143982203939565372038128425182), Dot's E(D>=17) (0.064324460759),
     Batch 50's E(D>=17) (0.063026420681), Batch 50's E(D>=18) (0.027278928685), and Batch 50's
     full ledger baselines (0.168332438062 old D<=11 hyb D9 / 0.165250574257 additive f6c57a3)
     bit-for-bit at S = 10^30.
  2. Loads exact Q30 BigInt outputs from `d17_batch54_q30.json` produced by
     `d17_directed_bound_batch54.js`, asserting exact integer HC guards s^81 <= (p-1)^55 on
     every certified grid point.
  3. Computes exact full `D17` lower-degree increment:
       D17_INC = E(D17, D17) + 2 * sum_{d in {3,5,7,9,11,13,15}} C_PSD(D17, D_d)
     using Batch 37 sharpened D13 and Batch 41 sharpened D15 sector caps.
  4. Computes exact 6-block `2*C(D<=17, D>=18)` using Batch 50's optimal-(p, s) tail
     `E(D>=18) = 0.027278928685` (odd tail = `E(D>=19)_odd = 0.008176908076`, 5.37x smaller
     than `E(D>=17)_odd`), including the new Block 6 `C(D17, (D>=19)_odd)` via exact
     `W_D17_S^(p), W_D17_T^(p)` direct Gauge-Tree HC cross + K-splits (K in {19, 21, 23, 25, 27})
     + N_p-free pure17 HC cross `(r/s)^(K-17) * E_HG^(p)(pure17)`.
  5. Assembles the updated zero-missing-pieces beta = 1 full ledger for BOTH old
     `D<=11 = 0.014396635984` AND strictly additive Dot `f6c57a3` (`0.011314772179`) /
     `aaed640` (`0.011391367138`), in both hybrid D9 and conservative D9 variants.
"""
from fractions import Fraction as F
from math import comb, isqrt, factorial as fac
from pathlib import Path
from functools import lru_cache
import json

M153_DIR = Path(__file__).resolve().parent
ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"
DRP_B50_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\121c51c8-040f-43a4-9886-5a156fc18de6\scratch\direct_pressure_b50"
)

D16_B34_JSON = M153_DIR / "d16_batch34_q30.json"
M13_B37_JSON = M153_DIR / "mixed13_batch37_q30.json"
M14_B39_JSON = M153_DIR / "mixed14_batch39_q30.json"
M15_B41_JSON = M153_DIR / "mixed15_batch41_q30.json"
M16_B43_JSON = M153_DIR / "mixed16_batch43_q30.json"
D312_B45_JSON = M153_DIR / "d3_d12_batch45_q30.json"
P16_B47_JSON = M153_DIR / "pure16_batch47_q30.json"
B50_JSON = M153_DIR / "dge17_batch50_q30.json"
D17_B54_JSON = M153_DIR / "d17_batch54_q30.json"

Q_SQRT = 10 ** 42
Q_C0 = 10 ** 24
R_S = 10 ** 12
S30 = 10 ** 30


# =============================================================================
# 1. PURE-INTEGER / EXACT FRACTION DIRECTED-ROUNDING PRIMITIVES (ZERO FLOATS)
# =============================================================================
def ceil_isqrt(n: int) -> int:
    r = isqrt(n)
    return r + (1 if r * r < n else 0)


def ceil_scale(x: F, scale: int) -> int:
    return (x.numerator * scale + x.denominator - 1) // x.denominator


def floor_scale(x: F, scale: int) -> int:
    return (x.numerator * scale) // x.denominator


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


def ceil_nth_root_frac(num: int, den: int, k: int) -> int:
    assert num >= 0 and den > 0 and k >= 1
    if num == 0:
        return 0
    if num <= den:
        return 1
    lo, hi = 1, 1
    while (hi ** k) * den < num:
        lo = hi
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if (mid ** k) * den >= num:
            hi = mid
        else:
            lo = mid
    assert (hi ** k) * den >= num and ((hi - 1) ** k) * den < num
    return hi


def cert_s_exact(p: F, R: int = R_S) -> F:
    assert F(1) < p <= F(2)
    if p == F(2):
        return F(1)
    rhs = (p - 1) ** 55
    lo, hi = 0, R
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid, R) ** 81 <= rhs:
            lo = mid
        else:
            hi = mid
    s = F(lo, R)
    assert s ** 81 <= rhs and F(lo + 1, R) ** 81 > rhs
    return s


@lru_cache(None)
def bessel_I_bounds(n: int, b: F):
    x = b / 2
    z = sum((x ** (n + 2 * k) / F(fac(k) * fac(n + k)) for k in range(41)), F(0))
    u = x ** (n + 82) / F(fac(41) * fac(n + 41))
    assert x * x / F(42 * (42 + n)) < F(1, 2)
    return z, z + 2 * u


@lru_cache(None)
def c0_bounds(b: F):
    x = b / 2
    lo = sum((x ** (2 * k) / F(fac(k) * fac(k + 1)) for k in range(41)), F(0))
    t = x ** 82 / F(fac(41) * fac(42))
    assert x * x / F(42 * 43) < F(1, 2)
    return lo, lo + 2 * t


def cert_N_from_Z3(p: F, z3_int: int) -> int:
    l1_raw, _ = c0_bounds(F(1))
    l1 = F(floor_scale(l1_raw, Q_C0), Q_C0)
    z0 = F("1.0208")
    _, bp_raw = c0_bounds(p)
    bp = F(ceil_scale(bp_raw, Q_C0), Q_C0)
    z = F(z3_int, 10 ** 12)
    a, c = p.numerator, p.denominator
    ratio = (bp ** (162 * c)) * (z ** (2 * c)) / ((l1 ** (162 * a)) * (z0 ** (2 * a)))
    n = ceil_nth_root_frac(ratio.numerator, ratio.denominator, a)
    assert F(n) ** a * (l1 ** (162 * a)) * (z0 ** (2 * a)) >= (bp ** (162 * c)) * (z ** (2 * c))
    return n


def cert_N_interp(p: F, p0: F, N0: int, p1: F, N1: int) -> int:
    assert p0 < p < p1
    th = (F(1) / p0 - F(1) / p) / (F(1) / p0 - F(1) / p1)
    a, b = th.numerator, th.denominator
    rhs_int = (N0 ** (b - a)) * (N1 ** a)
    n = ceil_nth_root_frac(rhs_int, 1, b)
    assert n ** b >= rhs_int
    return n


def load_dot_params():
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


def build_b50_certified_grid():
    dot_direct = {F(p): (F(s), int(a)) for p, s, a in json.loads((R815 / "HG-direct-grid.json").read_text())}
    replayed_0815 = {}
    for f in sorted(R815.glob("direct-rank-pressure-*.json")):
        if not f.stat().st_size:
            continue
        j = json.loads(f.read_text())
        p = F(j["beta"])
        z3 = int(j["Z3"])
        n_exact = cert_N_from_Z3(p, z3)
        assert n_exact <= dot_direct[p][1] <= n_exact + 1
        replayed_0815[p] = (z3, n_exact, dot_direct[p][1])
    assert len(replayed_0815) == 6

    new_direct_specs = [
        (F(156, 100), 1639932166113, "direct-rank-pressure-1560.json"),
        (F(157, 100), 1687644515232, "direct-rank-pressure-1570.json"),
        (F(158, 100), 1740247098568, "direct-rank-pressure-1580.json"),
        (F(159, 100), 1798352501149, "direct-rank-pressure-1590.json"),
        (F(160, 100), 1862656015342, "direct-rank-pressure-1600.json"),
    ]
    new_direct_certified = {}
    for p, expected_z3, fname in new_direct_specs:
        fp = DRP_B50_DIR / fname
        if fp.exists():
            j = json.loads(fp.read_text())
            assert F(j["beta"]) == p and int(j["Z3"]) == expected_z3
        new_direct_certified[p] = (expected_z3, cert_N_from_Z3(p, expected_z3))

    direct_nodes = [
        (F(1), 1, "exact-p1"),
        (F("1.42"), 3500, "0745-direct"),
        (F("1.45"), replayed_0815[F("1.45")][1], "0815-direct-exact"),
        (F("1.50"), replayed_0815[F("1.50")][1], "0815-direct-exact"),
        (F("1.55"), replayed_0815[F("1.55")][1], "0815-direct-exact"),
        (F("1.56"), new_direct_certified[F("1.56")][1], "b50-direct"),
        (F("1.57"), new_direct_certified[F("1.57")][1], "b50-direct"),
        (F("1.58"), new_direct_certified[F("1.58")][1], "b50-direct"),
        (F("1.59"), new_direct_certified[F("1.59")][1], "b50-direct"),
        (F("1.60"), new_direct_certified[F("1.60")][1], "b50-direct"),
        (F("1.65"), replayed_0815[F("1.65")][1], "0815-direct-exact"),
        (F("1.70"), 1215745, "0745-direct"),
        (F("1.75"), replayed_0815[F("1.75")][1], "0815-direct-exact"),
        (F("1.80"), replayed_0815[F("1.80")][1], "0815-direct-exact"),
        (F(2), 3490246065, "beta2-exact-ceil"),
    ]

    b50_params = []
    seen_p = set()
    for p, N, src in direct_nodes[1:]:
        s = cert_s_exact(p, R_S)
        N_val = F("3490246064.539") if p == F(2) else F(N)
        b50_params.append((p, s, N_val, src))
        seen_p.add(p)

    interp_ps = [F(m, 200) for m in range(308, 333)] + [F(m, 100) for m in range(143, 200)]
    for p in interp_ps:
        if p in seen_p:
            continue
        seen_p.add(p)
        best_N = None
        for i in range(len(direct_nodes)):
            p0, N0, _ = direct_nodes[i]
            if p0 >= p:
                continue
            for j in range(i + 1, len(direct_nodes)):
                p1, N1, _ = direct_nodes[j]
                if p1 <= p or j - i > 2:
                    continue
                n_val = cert_N_interp(p, p0, N0, p1, N1)
                if best_N is None or n_val < best_N:
                    best_N = n_val
        s = cert_s_exact(p, R_S)
        b50_params.append((p, s, F(best_N), "b50-15node-interp"))

    for p, s, N, src in b50_params:
        assert s ** 81 <= (p - 1) ** 55
    return b50_params, direct_nodes


def build_tail_eval(params_list, r_cap: F):
    j = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j["strata"]
    N_deg = 90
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

    valid_p = [(p, s, a, src) for p, s, a, src in params_list if r_cap * r_cap / s < u]
    par = [
        (p, s, a, src, [a * (r_cap * r_cap / s) ** d for d in range(N_deg)], U30(a * tail(r_cap * r_cap / s)))
        for p, s, a, src in valid_p
    ]
    RR = [r_cap ** (2 * d) for d in range(N_deg)]

    @lru_cache(None)
    def eval_degree_tuple(deg_tuple, include_tail: bool):
        sec_E = [0] * 8
        sec_meta = []
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old = {}
            hg = {}
            for M in ms:
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U30(dens[M] * mult * tail(r_cap * r_cap)) if include_tail else 0
                for d in deg_tuple:
                    tot_old += U30(dens[M] * mult * G[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (p, s, a, src, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_tuple:
                        tot_hg += U30(G[M][q][d] * pw[d])
                    hg[M, i] = tot_hg
            caps = {}
            meta = {}
            for bit in range(1, 1 << len(ms)):
                incl = [M for M in ms if (bit >> M) & 1]
                v_hg, idx = min((sum(hg[M, i] for M in incl), i) for i in range(len(par)))
                v_old = sq30(sum(rt30(old[M]) for M in incl))
                if v_hg < v_old:
                    caps[bit] = v_hg
                    meta[bit] = f"p={par[idx][0]} ({par[idx][3]}, N={par[idx][2]})"
                else:
                    caps[bit] = v_old
                    meta[bit] = "old"
            dp = {0: 0}
            ch = {0: []}
            for bit in range(1, 1 << len(ms)):
                dp[bit] = rt30(caps[bit])
                ch[bit] = [bit]
                sub = (bit - 1) & bit
                while sub:
                    v = dp[sub] + dp[bit ^ sub]
                    if v < dp[bit]:
                        dp[bit] = v
                        ch[bit] = ch[sub] + ch[bit ^ sub]
                    sub = (sub - 1) & bit
            sec_E[q] = sq30(dp[(1 << len(ms)) - 1])
            sec_meta.append([(b, meta[b]) for b in ch[(1 << len(ms)) - 1]])
        return tuple(sec_E), tuple(sec_meta)

    return eval_degree_tuple, G, N_deg


def group_by_pc(sec_E):
    return {
        0: sec_E[0],
        1: sec_E[1] + sec_E[2] + sec_E[4],
        2: sec_E[3] + sec_E[5] + sec_E[6],
        3: sec_E[7],
    }


def main():
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    r_b15 = F(240193723871, 10 ** 12)
    assert r_exact < r_b15 < F(".240194")

    # =========================================================================
    # A. BIT-FOR-BIT REPLAY OF DOT & BATCH 50 BASELINES
    # =========================================================================
    dot_params = load_dot_params()
    eval_dot, G, N_deg = build_tail_eval(dot_params, r_b15)
    assert sum(eval_dot(tuple(range(16, N_deg)), True)[0]) == 143982203939565372038128425182
    assert sum(eval_dot(tuple(range(17, N_deg)), True)[0]) == 64324460758672838349349286317

    b50_params, direct_nodes = build_b50_certified_grid()
    eval_b50, _, _ = build_tail_eval(b50_params, r_exact)
    b50_ref = json.loads(B50_JSON.read_text())

    sec_ge17_b50, _ = eval_b50(tuple(range(17, N_deg)), True)
    E_ge17_b50 = sum(sec_ge17_b50)
    assert E_ge17_b50 == int(b50_ref["E_ge17_b50"]), "Batch 50 E(D>=17) replay mismatch"

    sec_ge18_b50, meta_ge18_b50 = eval_b50(tuple(range(18, N_deg)), True)
    E_ge18_b50 = sum(sec_ge18_b50)
    E_ge18_pc = group_by_pc(sec_ge18_b50)
    assert E_ge18_b50 == int(b50_ref["tailCutoffs"]["18"]["tot"]), "Batch 50 E(D>=18) replay mismatch"
    assert E_ge18_pc[1] == int(b50_ref["tailCutoffs"]["18"]["S"])
    assert E_ge18_pc[3] == int(b50_ref["tailCutoffs"]["18"]["T"])
    print(f"[PASS] Bit-for-bit replay of Dot E(D>=16), E(D>=17), Batch 50 E(D>=17)={fmt30(E_ge17_b50)}, E(D>=18)={fmt30(E_ge18_b50)}")

    # =========================================================================
    # B. LOAD BATCH 54 D17 EXACT Q30 DATA & VERIFY ALL HC GUARDS
    # =========================================================================
    d17 = json.loads(D17_B54_JSON.read_text())
    D17_S = int(d17["D17_S"])
    D17_T = int(d17["D17_T"])
    D17_TOT = int(d17["D17_TOT"])
    assert D17_TOT == D17_S + D17_T

    direct_N_map = {p: N for p, N, _ in direct_nodes if 1 < p < 2}
    wp17 = []
    for row in d17["hgTable"]:
        p_val = F(row["pStr"])
        s_val = F(row["sStr"])
        a_val = F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55, f"D17 HC guard failed for p={p_val}"
        if p_val in direct_N_map:
            assert a_val >= F(direct_N_map[p_val]), f"D17 N_p below Batch 50 certified N_p at p={p_val}"
        wp17.append({
            "p": p_val, "pStr": row["pStr"], "s": s_val, "a": a_val, "src": row["src"],
            "ePureS": int(row["ePureS"]), "ePureT": int(row["ePureT"]),
            "eMixSpS": int(row["eMixSpS"]), "eMixSpT": int(row["eMixSpT"]),
            "eD17S": int(row["eD17S"]), "eD17T": int(row["eD17T"]),
            "W_pure_S": F(int(row["W_pure_S"]), S30), "W_pure_T": F(int(row["W_pure_T"]), S30),
            "W_mix_S": F(int(row["W_mix_S"]), S30), "W_mix_T": F(int(row["W_mix_T"]), S30),
            "W_D17_S": F(int(row["W_D17_S"]), S30), "W_D17_T": F(int(row["W_D17_T"]), S30),
        })
    print(f"[PASS] Loaded D17 Q30 JSON ({len(wp17)} certified grid points): D17_S={fmt30(D17_S)} (p={d17['bestS_p']}), D17_T={fmt30(D17_T)} (p={d17['bestT_p']}), TOT={fmt30(D17_TOT)}")

    # =========================================================================
    # C. EXACT D17 LOWER-DEGREE CROSSES C(D17, D3..D15) & D17_INC
    # =========================================================================
    E3_S = P30(".005201613630")
    E5_S = P30(".000251898627")
    E7_S = combine30(P30(".000036169235"), P30(".000068879415"), P30(".000002858439"), P30(".000013951326"))
    E9_S, E9_T = P30(".000321623376"), P30(".000063866617")
    E11_ns_S, E11_ns_T = P30(".000124284236533"), P30(".000007474732286")
    E11_s_S, E11_s_T = P30(".000003000955"), P30(".000000652843")
    E11_pure_S = E11_ns_S + E11_s_S + 2 * min(psd30(E11_s_S, E11_ns_S), P30(".000015336097"))
    E11_pure_T = E11_ns_T + E11_s_T + 2 * min(psd30(E11_s_T, E11_ns_T), P30(".000001143962"))
    E11_mixed_S, E11_mixed_T = P30(".000075127317"), P30(".000001173299")

    # Sharpened D13 (Batch 37) and D15 (Batch 41) sector caps
    m13 = json.loads(M13_B37_JSON.read_text())
    P13_S, P13_T = P30(".000083750556"), P30(".000012279079")
    M13_S, M13_T = int(m13["M13_S"]), int(m13["M13_T"])
    D13_S = P13_S + M13_S + 2 * psd30(M13_S, P13_S)
    D13_T = P13_T + M13_T + 2 * psd30(M13_T, P13_T)

    m15 = json.loads(M15_B41_JSON.read_text())
    P15_S, P15_T = P30(".000047649092"), P30(".000010191468")
    M15_S = min(int(m15["M15_S"]), P30(".003232402871"))
    M15_T = min(int(m15["M15_T"]), P30(".000740486831"))
    D15_S = P15_S + M15_S + 2 * psd30(M15_S, P15_S)
    D15_T = P15_T + M15_T + 2 * psd30(M15_T, P15_T)

    C_D17_D3 = psd30(D17_S, E3_S)
    C_D17_D5 = psd30(D17_S, E5_S)
    C_D17_D7 = psd30(D17_S, E7_S)
    C_D17_D9_S, C_D17_D9_T = psd30(D17_S, E9_S), psd30(D17_T, E9_T)
    C_D17_D9 = C_D17_D9_S + C_D17_D9_T
    C_D17_D11_S = psd30(D17_S, E11_pure_S) + psd30(D17_S, E11_mixed_S)
    C_D17_D11_T = psd30(D17_T, E11_pure_T) + psd30(D17_T, E11_mixed_T)
    C_D17_D11 = C_D17_D11_S + C_D17_D11_T
    C_D17_D13_S, C_D17_D13_T = psd30(D17_S, D13_S), psd30(D17_T, D13_T)
    C_D17_D13 = C_D17_D13_S + C_D17_D13_T
    C_D17_D15_S, C_D17_D15_T = psd30(D17_S, D15_S), psd30(D17_T, D15_T)
    C_D17_D15 = C_D17_D15_S + C_D17_D15_T

    C_D17_lower_sum = C_D17_D3 + C_D17_D5 + C_D17_D7 + C_D17_D9 + C_D17_D11 + C_D17_D13 + C_D17_D15
    D17_INC = D17_TOT + 2 * C_D17_lower_sum

    # =========================================================================
    # D. EXACT 6-BLOCK DIRECT GAUGE-TREE HC CROSS 2*C(D<=17, D>=18)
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

    deg_caps = {
        0: {4: [E4_N], 6: [E6_N], 8: [E8_N], 10: [E10_pure_N, E10_mixed_N], 12: [E12_pure_N, E12_mixed_N]},
        1: {3: [E3_S], 5: [E5_S], 7: [E7_S], 9: [E9_S], 11: [E11_pure_S, E11_mixed_S]},
        2: {6: [E6_D], 8: [E8_D], 10: [E10_pure_D, E10_mixed_D], 12: [E12_pure_D, E12_mixed_D]},
        3: {9: [E9_T], 11: [E11_pure_T, E11_mixed_T]},
    }

    def upgrade_row(p_str, s_str, a_str, src):
        p_val = F(p_str)
        s_val = cert_s_exact(p_val, R_S)
        assert s_val ** 81 <= (p_val - 1) ** 55
        a_val = F(a_str)
        if p_val in direct_N_map and F(direct_N_map[p_val]) < a_val:
            a_val = F(direct_N_map[p_val])
        return p_val, s_val, a_val, src

    hc_valid = [(p, s, N, src) for p, s, N, src in b50_params if r_exact < s]

    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        val, bp, bsrc = min(
            (comb(3, pc) * W_single * N * ((r_exact / s) ** dq), p, src)
            for p, s, N, src in hc_valid
        )
        return U30(val), bp, bsrc, dq

    # --- BLOCK 1: C(D<=12, D>=18) ---
    d312 = json.loads(D312_B45_JSON.read_text())
    grid45 = []
    for idx, g in enumerate(d312["evalGrid"]):
        pv, sv, av, src = upgrade_row(g["pStr"], g["sStr"], str(g["aStr"]), g["src"])
        if r_exact < sv:
            grid45.append((idx, g["pStr"], pv, sv, av, src))

    def hc45(w_vec_str, pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        best_v, best_p = None, None
        for idx, p_str, pv, sv, av, src in grid45:
            W_val = F(int(w_vec_str[idx]), S30)
            v = U30(W_val * av * ((r_exact / sv) ** dq))
            if best_v is None or v < best_v:
                best_v, best_p = v, p_str
        return best_v, best_p

    by_deg = d312["byDegree"]
    C_le12_by_pc = {}
    for pc in [1, 2, 3]:
        ks_try = [20, 22, 24, 26] if pc % 2 == 0 else [21, 23, 25, 27]
        tot_pc = 0
        for d, caps in deg_caps[pc].items():
            row = by_deg[str(d)][str(pc)]
            best_d = min(hc45(row["wStd"], pc, 18)[0], sum(psd30(e, E_ge18_pc[pc]) for e in caps))
            for K in ks_try:
                e_mid = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
                c_mid = sum(psd30(e, e_mid) for e in caps)
                c_tail = hc45(row["wStd"], pc, K)[0]
                if c_mid + c_tail < best_d:
                    best_d = c_mid + c_tail
            tot_pc += best_d
        C_le12_by_pc[pc] = tot_pc

    A_lo = F(".117410")
    w_raw_sum_N = [sum(int(by_deg[str(d)]["0"]["wRaw"][idx]) for d in [4, 6, 8, 10, 12]) for idx in range(len(d312["evalGrid"]))]
    w_cs_vec_N = [str(U30(F(w, S30) + A_lo + 2 * ru_exact(F(w, S30) * A_lo))) for w in w_raw_sum_N]
    best_N_cs = hc45(w_cs_vec_N, 0, 18)[0]
    all_N_caps = [e for caps in deg_caps[0].values() for e in caps]
    for K in [20, 22, 24, 26]:
        e_mid = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[0]
        c_mid = sum(psd30(e, e_mid) for e in all_N_caps)
        c_tail = hc45(w_cs_vec_N, 0, K)[0]
        if c_mid + c_tail < best_N_cs:
            best_N_cs = c_mid + c_tail
    tot_N_mink = 0
    for d, caps in deg_caps[0].items():
        row = by_deg[str(d)]["0"]
        best_d = min(hc45(row["wMink"], 0, 18)[0], sum(psd30(e, E_ge18_pc[0]) for e in caps))
        for K in [20, 22, 24, 26]:
            e_mid = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[0]
            c_mid = sum(psd30(e, e_mid) for e in caps)
            c_tail = hc45(row["wMink"], 0, K)[0]
            if c_mid + c_tail < best_d:
                best_d = c_mid + c_tail
        tot_N_mink += best_d
    tot_N_std = sum(
        min(hc45(by_deg[str(d)]["0"]["wStd"], 0, 18)[0], sum(psd30(e, E_ge18_pc[0]) for e in caps))
        for d, caps in deg_caps[0].items()
    )
    C_le12_by_pc[0] = min(best_N_cs, tot_N_mink, tot_N_std, P30(".002000162336"))
    C_le12 = sum(C_le12_by_pc.values())

    # --- BLOCK 2: C(D13, (D>=18)_odd) = C(D13, (D>=19)_odd) ---
    wp13 = []
    for row in m13["wpTable"]:
        pv, sv, av, src = upgrade_row(row["pStr"], row["sStr"], str(row["aStr"]), row["src"])
        if r_exact < sv:
            wp13.append((pv, sv, av, F(int(row["W_S"]), S30), F(int(row["W_T"]), S30)))

    def hc_m13(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        return min(U30((WS if pc == 1 else WT) * av * ((r_exact / sv) ** dq)) for pv, sv, av, WS, WT in wp13)

    C_d13 = 0
    for pc, e_w, e_p, e_m, qrep in [(1, D13_S, P13_S, M13_S, 1), (3, D13_T, P13_T, M13_T, 7)]:
        W_p = (r_exact ** 13) * F(sum(G[M][qrep][13] for M in range(4)))
        bp = min(psd30(e_p, E_ge18_pc[pc]), hc_pc(pc, W_p, 19)[0])
        bm = min(psd30(e_m, E_ge18_pc[pc]), hc_m13(pc, 19))
        for K in [21, 23, 25, 27]:
            em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
            bp = min(bp, psd30(e_p, em) + hc_pc(pc, W_p, K)[0])
            bm = min(bm, psd30(e_m, em) + hc_m13(pc, K))
        C_d13 += min(psd30(e_w, E_ge18_pc[pc]), bp + bm)

    # --- BLOCK 3: C(D14, (D>=18)_even) (identical to Batch 50!) ---
    m14 = json.loads(M14_B39_JSON.read_text())
    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = int(m14["M14_N"]), int(m14["M14_D"])
    D14_N = P14_N + M14_N + 2 * psd30(M14_N, P14_N)
    D14_D = P14_D + M14_D + 2 * psd30(M14_D, P14_D)
    wp14 = []
    for row in m14["wpTable"]:
        pv, sv, av, src = upgrade_row(row["pStr"], row["sStr"], str(row["aStr"]), row["src"])
        if r_exact < sv:
            wp14.append((pv, sv, av, F(int(row["W_N"]), S30), F(int(row["W_D"]), S30)))

    def hc_m14(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        return min(U30((WN if pc == 0 else WD) * av * ((r_exact / sv) ** dq)) for pv, sv, av, WN, WD in wp14)

    C_d14 = 0
    for pc, e_w, e_p, e_m, qrep, fac_q in [(0, D14_N, P14_N, M14_N, 0, 4), (2, D14_D, P14_D, M14_D, 3, 1)]:
        W_p = F(fac_q) * (r_exact ** 14) * F(sum(G[M][qrep][14] for M in range(4)))
        bp = min(psd30(e_p, E_ge18_pc[pc]), hc_pc(pc, W_p, 18)[0])
        bm = min(psd30(e_m, E_ge18_pc[pc]), hc_m14(pc, 18))
        for K in [20, 22, 24, 26]:
            em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
            bp = min(bp, psd30(e_p, em) + hc_pc(pc, W_p, K)[0])
            bm = min(bm, psd30(e_m, em) + hc_m14(pc, K))
        C_d14 += min(psd30(e_w, E_ge18_pc[pc]), bp + bm)
    assert C_d14 == int(b50_ref["C_b50"]["C_d14"]), "C_d14 invariance check failed"

    # --- BLOCK 4: C(D15, (D>=18)_odd) = C(D15, (D>=19)_odd) ---
    wp15 = []
    for row in m15["wpTable"]:
        pv, sv, av, src = upgrade_row(row["pStr"], row["sStr"], str(row["aStr"]), row["src"])
        if r_exact < sv:
            wp15.append((pv, sv, av, F(int(row["W_S"]), S30), F(int(row["W_T"]), S30)))

    def hc_m15(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        return min(U30((WS if pc == 1 else WT) * av * ((r_exact / sv) ** dq)) for pv, sv, av, WS, WT in wp15)

    C_d15 = 0
    for pc, e_w, e_p, e_m, qrep in [(1, D15_S, P15_S, M15_S, 1), (3, D15_T, P15_T, M15_T, 7)]:
        W_p = (r_exact ** 15) * F(sum(G[M][qrep][15] for M in range(4)))
        bp = min(psd30(e_p, E_ge18_pc[pc]), hc_pc(pc, W_p, 19)[0])
        bm = min(psd30(e_m, E_ge18_pc[pc]), hc_m15(pc, 19))
        for K in [21, 23, 25, 27]:
            em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
            bp = min(bp, psd30(e_p, em) + hc_pc(pc, W_p, K)[0])
            bm = min(bm, psd30(e_m, em) + hc_m15(pc, K))
        C_d15 += min(psd30(e_w, E_ge18_pc[pc]), bp + bm)

    # --- BLOCK 5: C(D16, (D>=18)_even) (identical to Batch 50!) ---
    d16_b34 = json.loads(D16_B34_JSON.read_text())
    m16_b43 = json.loads(M16_B43_JSON.read_text())
    p16_b47 = json.loads(P16_B47_JSON.read_text())
    P16_N, P16_D = int(p16_b47["P16_N"]), int(p16_b47["P16_D"])
    M16_N = min(int(r["eMixSpN"]) for r in d16_b34["hgTable"])
    M16_D = min(int(r["eMixSpD"]) for r in d16_b34["hgTable"])
    D16_N = P16_N + M16_N + 2 * psd30(P16_N, M16_N)
    D16_D = P16_D + M16_D + 2 * psd30(P16_D, M16_D)
    wp16 = []
    for row in m16_b43["wpTable"]:
        pv, sv, av, src = upgrade_row(row["pStr"], row["sStr"], str(row["aStr"]), row["src"])
        if r_exact < sv:
            wp16.append((pv, sv, av, F(int(row["W_mix_N"]), S30), F(int(row["W_mix_D"]), S30), F(int(row["W_pure_N"]), S30)))

    def hc_w16(w_idx: int, K: int):
        return min(U30([WmN, WmD, WpN][w_idx] * av * ((r_exact / sv) ** K)) for pv, sv, av, WmN, WmD, WpN in wp16)

    best_p16_N = min(psd30(P16_N, E_ge18_pc[0]), hc_w16(2, 18))
    best_m16_N = min(psd30(M16_N, E_ge18_pc[0]), hc_w16(0, 18))
    best_m16_D = min(psd30(M16_D, E_ge18_pc[2]), hc_w16(1, 18))
    best_p16_D = psd30(P16_D, E_ge18_pc[2])
    for K in [20, 22, 24, 26]:
        emN = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[0]
        emD = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[2]
        best_p16_N = min(best_p16_N, psd30(P16_N, emN) + hc_w16(2, K))
        best_m16_N = min(best_m16_N, psd30(M16_N, emN) + hc_w16(0, K))
        best_m16_D = min(best_m16_D, psd30(M16_D, emD) + hc_w16(1, K))
    for r in d16_b34["hgTable"]:
        p_val = F(r["pStr"])
        s_val = cert_s_exact(p_val, R_S)
        ratio2 = (r_exact / s_val) ** 2
        cD_hc = (int(r["ePureD"]) * ratio2.numerator + ratio2.denominator - 1) // ratio2.denominator
        best_p16_D = min(best_p16_D, cD_hc)
        for K in [20, 22, 24, 26]:
            emD = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[2]
            ratK = (r_exact / s_val) ** (K - 16)
            c_tail = (int(r["ePureD"]) * ratK.numerator + ratK.denominator - 1) // ratK.denominator
            best_p16_D = min(best_p16_D, psd30(P16_D, emD) + c_tail)
    C_d16 = min(psd30(D16_N, E_ge18_pc[0]), best_p16_N + best_m16_N) + min(psd30(D16_D, E_ge18_pc[2]), best_p16_D + best_m16_D)
    assert C_d16 == int(b50_ref["C_b50"]["C_d16"]), "C_d16 invariance check failed"

    # --- BLOCK 6 (NEW!): C(D17, (D>=18)_odd) = C(D17, (D>=19)_odd) ---
    # Exact zero mean m_a = 0 in both S and T!
    # Check both unified D17 (W_D17_q^(p)) and split pure17 + mixed17 (with N_p-free pure17 HC & K-splits)
    def hc_w17(field: str, K: int):
        best_v, best_p = None, None
        for r in wp17:
            v = U30(r[field] * r["a"] * ((r_exact / r["s"]) ** K))
            if best_v is None or v < best_v:
                best_v, best_p = v, r["pStr"]
        return best_v, best_p

    P17_S = min(r["ePureS"] for r in wp17)
    P17_T = min(r["ePureT"] for r in wp17)
    M17_S = min(r["eMixSpS"] for r in wp17)
    M17_T = min(r["eMixSpT"] for r in wp17)

    C_d17_by_pc = {}
    C_d17_meta = {}
    for pc, e_d17, e_p17, e_m17, w_d17_f, w_p17_f, w_m17_f, ep_f in [
        (1, D17_S, P17_S, M17_S, "W_D17_S", "W_pure_S", "W_mix_S", "ePureS"),
        (3, D17_T, P17_T, M17_T, "W_D17_T", "W_pure_T", "W_mix_T", "ePureT"),
    ]:
        # Option 1: Unified D17 (PSD, direct HC at K=19, or K-split)
        c_unif_psd = psd30(e_d17, E_ge18_pc[pc])
        c_unif_hc19, p_u19 = hc_w17(w_d17_f, 19)
        best_unif = c_unif_psd
        lbl_unif = "unified PSD"
        if c_unif_hc19 < best_unif:
            best_unif, lbl_unif = c_unif_hc19, f"unified HC(K=19, p={p_u19})"
        for K in [21, 23, 25, 27]:
            em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
            c_t, p_t = hc_w17(w_d17_f, K)
            cand = psd30(e_d17, em) + c_t
            if cand < best_unif:
                best_unif, lbl_unif = cand, f"unified K={K} split (p={p_t})"

        # Option 2: Split pure17 + mixed17
        bp = min(psd30(e_p17, E_ge18_pc[pc]), hc_w17(w_p17_f, 19)[0])
        bm = min(psd30(e_m17, E_ge18_pc[pc]), hc_w17(w_m17_f, 19)[0])
        for K in [21, 23, 25, 27]:
            em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
            bp = min(bp, psd30(e_p17, em) + hc_w17(w_p17_f, K)[0])
            bm = min(bm, psd30(e_m17, em) + hc_w17(w_m17_f, K)[0])
        # Also check N_p-free pure17 HC: (r/s)^(K-17) * ePure(p)
        for r in wp17:
            rat2 = (r_exact / r["s"]) ** 2
            c_npf19 = (r[ep_f] * rat2.numerator + rat2.denominator - 1) // rat2.denominator
            bp = min(bp, c_npf19)
            for K in [21, 23, 25, 27]:
                em = group_by_pc(eval_b50(tuple(range(18, K)), False)[0])[pc]
                ratK = (r_exact / r["s"]) ** (K - 17)
                c_t = (r[ep_f] * ratK.numerator + ratK.denominator - 1) // ratK.denominator
                bp = min(bp, psd30(e_p17, em) + c_t)

        if bp + bm < best_unif:
            C_d17_by_pc[pc] = bp + bm
            C_d17_meta[pc] = f"split pure17({fmt30(bp)}) + mixed17({fmt30(bm)}) [vs unif {fmt30(best_unif)} ({lbl_unif})]"
        else:
            C_d17_by_pc[pc] = best_unif
            C_d17_meta[pc] = f"{lbl_unif} [vs split {fmt30(bp + bm)}]"

    C_d17 = C_d17_by_pc[1] + C_d17_by_pc[3]
    C_tot_b54 = C_le12 + C_d13 + C_d14 + C_d15 + C_d16 + C_d17

    # =========================================================================
    # E. FULL BETA = 1 ZERO-MISSING-PIECES LEDGER ASSEMBLY
    # =========================================================================
    D_LE11_OLD = P30(".014396635984")
    D_LE11_AAED = P30(".011391367138")
    D_LE11_F6C5 = P30(".011314772179")
    D12_INC = P30(".006565110470")
    B37_D13_INC_HYB = P30(".006195885608")
    B37_D13_INC_CONS = P30(".006271837514")
    B39_D14_INC = P30(".012666838750")
    B41_D15_INC_HYB = P30(".017339943811")
    B41_D15_INC_CONS = P30(".017479588050")
    B47_D16_INC = P30(".018297551191")

    E_le16_old_hyb = D_LE11_OLD + D12_INC + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B47_D16_INC
    E_le16_old_cons = D_LE11_OLD + D12_INC + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + B47_D16_INC
    E_le16_aaed_hyb = D_LE11_AAED + D12_INC + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B47_D16_INC
    E_le16_aaed_cons = D_LE11_AAED + D12_INC + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + B47_D16_INC
    E_le16_f6c5_hyb = D_LE11_F6C5 + D12_INC + B37_D13_INC_HYB + B39_D14_INC + B41_D15_INC_HYB + B47_D16_INC
    E_le16_f6c5_cons = D_LE11_F6C5 + D12_INC + B37_D13_INC_CONS + B39_D14_INC + B41_D15_INC_CONS + B47_D16_INC

    # Verify Batch 50 baselines bit-for-bit
    B50_OLD_HYB = int(b50_ref["ledger"]["FULL_B50_OLD_HYB"])
    B50_F6C5_HYB = int(b50_ref["ledger"]["FULL_B50_F6C5_HYB"])
    assert E_le16_old_hyb + E_ge17_b50 + 2 * int(b50_ref["C_b50"]["C_tot"]) == B50_OLD_HYB
    assert E_le16_f6c5_hyb + E_ge17_b50 + 2 * int(b50_ref["C_b50"]["C_tot"]) == B50_F6C5_HYB

    FULL_B54_OLD_HYB = E_le16_old_hyb + D17_INC + E_ge18_b50 + 2 * C_tot_b54
    FULL_B54_OLD_CONS = E_le16_old_cons + D17_INC + E_ge18_b50 + 2 * C_tot_b54
    FULL_B54_AAED_HYB = E_le16_aaed_hyb + D17_INC + E_ge18_b50 + 2 * C_tot_b54
    FULL_B54_AAED_CONS = E_le16_aaed_cons + D17_INC + E_ge18_b50 + 2 * C_tot_b54
    FULL_B54_F6C5_HYB = E_le16_f6c5_hyb + D17_INC + E_ge18_b50 + 2 * C_tot_b54
    FULL_B54_F6C5_CONS = E_le16_f6c5_cons + D17_INC + E_ge18_b50 + 2 * C_tot_b54

    CAP_ORIG = P30(".014634589613")
    CAP_UPD = P30(".014712799328")

    # =========================================================================
    # F. PRINT COMPLETE AUDIT REPORT
    # =========================================================================
    print("=" * 100)
    print("BATCH 54 — FULL D17 DIRECTED BOUND + 6-BLOCK D<=17 x D>=18 HC CROSS & LEDGER UPDATE")
    print("=" * 100)
    print("\n1. Unified D17 Self & Lower-Degree Crosses C(D17, D3..D15) [10^-12 ceilings]:")
    print(f"  UNIFIED E(D17, D17):  S={fmt30(D17_S)} (p={d17['bestS_p']}), T={fmt30(D17_T)} (p={d17['bestT_p']}), TOT={fmt30(D17_TOT)}")
    print(f"    (individual mins:   pure17={fmt30(P17_S + P17_T)} [S={fmt30(P17_S)}, T={fmt30(P17_T)}], mixed17={fmt30(M17_S + M17_T)} [S={fmt30(M17_S)}, T={fmt30(M17_T)}])")
    print(f"  C(D17, D3)  [S]:      {fmt30(C_D17_D3)}")
    print(f"  C(D17, D5)  [S]:      {fmt30(C_D17_D5)}")
    print(f"  C(D17, D7)  [S]:      {fmt30(C_D17_D7)}")
    print(f"  C(D17, D9)  [S+T]:    {fmt30(C_D17_D9)} (S={fmt30(C_D17_D9_S)}, T={fmt30(C_D17_D9_T)})")
    print(f"  C(D17, D11) [S+T]:    {fmt30(C_D17_D11)} (S={fmt30(C_D17_D11_S)}, T={fmt30(C_D17_D11_T)})")
    print(f"  C(D17, D13) [S+T]:    {fmt30(C_D17_D13)} (S={fmt30(C_D17_D13_S)}, T={fmt30(C_D17_D13_T)})")
    print(f"  C(D17, D15) [S+T]:    {fmt30(C_D17_D15)} (S={fmt30(C_D17_D15_S)}, T={fmt30(C_D17_D15_T)})")
    print(f"  SUM C(D17, D3..D15):  {fmt30(C_D17_lower_sum)} (2*C={fmt30(2 * C_D17_lower_sum)})")
    print(f"  >>> FULL D17_INC:     {fmt30(D17_INC)}")

    print("\n2. 6-Block Direct Gauge-Tree HC Cross C(D<=17, D>=18) vs Batch 50 C(D<=16, D>=17):")
    b50_c = b50_ref["C_b50"]
    for name, v50, v54 in [
        ("C(D<=12, >=18)", int(b50_c["C_le12"]), C_le12),
        ("C(D13, >=19_odd)", int(b50_c["C_d13"]), C_d13),
        ("C(D14, >=18_even)", int(b50_c["C_d14"]), C_d14),
        ("C(D15, >=19_odd)", int(b50_c["C_d15"]), C_d15),
        ("C(D16, >=18_even)", int(b50_c["C_d16"]), C_d16),
        ("C(D17, >=19_odd)", 0, C_d17),
    ]:
        diff = v54 - v50
        sign = "+" if diff >= 0 else "-"
        print(f"  {name:<20s}: B50={fmt30(v50)} -> B54={fmt30(v54)}  ({sign}{fmt30(abs(diff))})")
    print(f"    D17x(>=19) Single:  {fmt30(C_d17_by_pc[1])}  [{C_d17_meta[1]}]")
    print(f"    D17x(>=19) Triple:  {fmt30(C_d17_by_pc[3])}  [{C_d17_meta[3]}]")
    print(f"  TOTAL 2*C(D<=17, >=18): B50={fmt30(2 * int(b50_c['C_tot']))} -> B54={fmt30(2 * C_tot_b54)}  (diff {fmt30(2 * int(b50_c['C_tot']) - 2 * C_tot_b54) if int(b50_c['C_tot']) >= C_tot_b54 else '+' + fmt30(2 * (C_tot_b54 - int(b50_c['C_tot'])))})")

    print("\n3. Tail Drop & Net Ledger Balance:")
    print(f"  Tail drop E(D>=17) -> E(D>=18):   -{fmt30(E_ge17_b50 - E_ge18_b50)}  ({fmt30(E_ge17_b50)} -> {fmt30(E_ge18_b50)})")
    print(f"  Added D17_INC:                    +{fmt30(D17_INC)}")
    print(f"  Cross change 2*C(<=16,>=17)->(<=17,>=18): {('-' + fmt30(2 * int(b50_c['C_tot']) - 2 * C_tot_b54)) if int(b50_c['C_tot']) >= C_tot_b54 else ('+' + fmt30(2 * (C_tot_b54 - int(b50_c['C_tot']))))}")
    print(f"  >>> NET BATCH 54 SAVING:          -{fmt30(B50_OLD_HYB - FULL_B54_OLD_HYB)}")

    print("\n" + "=" * 100)
    print("FINAL BATCH 54 ZERO-MISSING-PIECES BETA = 1 FULL LEDGER (EXACT S=10^30, CEIL12)")
    print("=" * 100)
    print(f"  [OLD D<=11 = 0.014396635984 — APPLES-TO-APPLES vs BATCH 50]")
    print(f"    BATCH 50 FULL (hyb D9):   {fmt30(B50_OLD_HYB)}")
    print(f"    BATCH 54 FULL (hyb D9):   {fmt30(FULL_B54_OLD_HYB)}  ({FULL_B54_OLD_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B54_OLD_HYB / CAP_UPD:.2f}x upd cap)")
    print(f"    BATCH 54 FULL (cons D9):  {fmt30(FULL_B54_OLD_CONS)}  ({FULL_B54_OLD_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B54_OLD_CONS / CAP_UPD:.2f}x upd cap)")
    print(f"    Exact Batch 54 saving:   -{fmt30(B50_OLD_HYB - FULL_B54_OLD_HYB)}  (-{(B50_OLD_HYB - FULL_B54_OLD_HYB) / B50_OLD_HYB * 100:.2f}%)")
    print("  --------------------------------------------------------------------------------------------------")
    print(f"  [STRICTLY ADDITIVE WITH DOT f6c57a3 D<=11 = 0.011314772179]")
    print(f"    BATCH 50 + f6c57a3 (hyb): {fmt30(B50_F6C5_HYB)}")
    print(f"    BATCH 54 + f6c57a3 (hyb): {fmt30(FULL_B54_F6C5_HYB)}  ({FULL_B54_F6C5_HYB / CAP_ORIG:.2f}x orig cap | {FULL_B54_F6C5_HYB / CAP_UPD:.2f}x upd cap)")
    print(f"    BATCH 54 + f6c57a3 (cons):{fmt30(FULL_B54_F6C5_CONS)}  ({FULL_B54_F6C5_CONS / CAP_ORIG:.2f}x orig cap | {FULL_B54_F6C5_CONS / CAP_UPD:.2f}x upd cap)")
    print(f"    Exact Batch 54 saving:   -{fmt30(B50_F6C5_HYB - FULL_B54_F6C5_HYB)}  (-{(B50_F6C5_HYB - FULL_B54_F6C5_HYB) / B50_F6C5_HYB * 100:.2f}%)")
    print("  --------------------------------------------------------------------------------------------------")
    print(f"  [STRICTLY ADDITIVE WITH DOT aaed640 D<=11 = 0.011391367138]")
    print(f"    BATCH 54 + aaed640 (hyb): {fmt30(FULL_B54_AAED_HYB)}  ({FULL_B54_AAED_HYB / CAP_ORIG:.2f}x orig cap)")
    print(f"    BATCH 54 + aaed640 (cons):{fmt30(FULL_B54_AAED_CONS)}  ({FULL_B54_AAED_CONS / CAP_ORIG:.2f}x orig cap)")


if __name__ == "__main__":
    main()
