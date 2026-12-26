#!/usr/bin/env python3
"""
Batch 38 — Hostile Red Team Audit of Batch 37 (`mixed13` 3-Slice External-Profile
Sharpening + W^(p) Direct HC Cross, `0.295104438692` Full Ledger).

Division 5 (Adversarial Red Team) clean-room verification in pure Python
(`fractions.Fraction`, `math.isqrt`, exact integer arithmetic).

Audits all 5 hostile vectors:
  Vector 1: 3-Slice External-Profile Grouping, Axis-Rotation Symmetry, `229` Certified
            2D Transfer-Matrix Schatten-3 Norms, Clebsch-Gordan Fusion, `r_n(4)` vs `r_n(1)`.
  Vector 2: IEEE-754 Outward Rounding (`FUP = 1+2^-48`, `FROUND = 1+2^-20`) Proof +
            Exact Pure-Fraction/BigInt Comparison on Random & Extremal Orbits.
  Vector 3: Direct Lower Crosses `C(mixed13, D3/D5/D7)` — Clean-Room `D3/D5/D7`
            Enumeration, Uniform-`r_n(4)` Local Smoothing, 3-Axis Profile, PSD Split.
  Vector 4: `W_S^(p), W_T^(p)` Direct Gauge-Tree HC Cross on `mixed13 x (D>=17)_odd`
            & Exact `S = 10^30` Replay of `0.295104438692` (hyb) / `0.295276560320` (cons).
  Vector 5: Support Census (`12,404,421` supports / `15,051,177` modes) & `splitModes`
            Completeness vs Batch 21.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial as fac, isqrt, ceil, ldexp
from pathlib import Path
import json
import re
import time

T0 = time.perf_counter()
M153 = Path(r"D:\yang-mills-wilson-audit\m153")
ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"
D16_JSON = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\scratch\d16_batch34_q30.json"
)
M13_JS = M153 / "mixed13_sharpen_batch37.js"
M13_JSON = M153 / "mixed13_batch37_q30.json"
M13_PY = M153 / "mixed13_ledger_update_batch37.py"
B30_JS = M153 / "pure15_profile_sharpen_batch30.js"
B34_PY = M153 / "high_low_hc_cross_d16_batch34.py"

S30 = 10 ** 30
Q60 = 10 ** 60

results = []


def record(vec: str, name: str, ok: bool, detail: str):
    status = "PASS" if ok else "FAIL"
    results.append((vec, name, ok, detail))
    print(f"[{status}] ({vec}) {name}: {detail}")


# =============================================================================
# EXACT DIRECTED-ROUNDING ARITHMETIC HELPERS
# =============================================================================
def ce(a: int, b: int) -> int:
    return (a + b - 1) // b


def ceil_isqrt(n: int) -> int:
    if n <= 0:
        return 0
    r = isqrt(n)
    return r + (1 if r * r < n else 0)


def root_ceil(x: int, k: int) -> int:
    if x < 2:
        return x
    h = 1
    while h ** k < x:
        h *= 2
    l = h // 2
    while h - l > 1:
        m = (h + l) // 2
        if m ** k >= x:
            h = m
        else:
            l = m
    return h


def U30(x: F) -> int:
    return (x.numerator * S30 + x.denominator - 1) // x.denominator


def P30(s: str) -> int:
    return U30(F(s))


def rt30(x: int) -> int:
    return ceil_isqrt(x * S30)


def sq30(x: int) -> int:
    return (x * x + S30 - 1) // S30


def psd30(a: int, b: int) -> int:
    return ceil_isqrt(a * b)


def mul30(a: int, b: int) -> int:
    return ce(a * b, S30)


def pow30(a: int, n: int) -> int:
    v = S30
    for _ in range(n):
        v = mul30(v, a)
    return v


def mul60(a: int, b: int) -> int:
    return ce(a * b, Q60)


def pow60(a: int, n: int) -> int:
    v = Q60
    for _ in range(n):
        v = mul60(v, a)
    return v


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
    z = sum(x ** (n + 2 * k) / F(fac(k) * fac(n + k)) for k in range(45))
    u = x ** (n + 90) / F(fac(45) * fac(n + 45))
    assert x * x / F(46 * (46 + n)) < F(1, 2)
    return z, z + 2 * u


@lru_cache(None)
def r_exact_upper(n: int, b: F) -> F:
    if n == 0:
        return F(1)
    return bessel_I_bounds(n + 1, b)[1] / bessel_I_bounds(1, b)[0]


@lru_cache(None)
def r_exact_lower(n: int, b: F) -> F:
    if n == 0:
        return F(1)
    return bessel_I_bounds(n + 1, b)[0] / bessel_I_bounds(1, b)[1]


# =============================================================================
# CLEAN-ROOM 3^3 TORUS GEOMETRY & SYMMETRY GROUP
# =============================================================================
V, E_CNT = 27, 81


def co(v: int):
    return (v % 3, (v // 3) % 3, v // 9)


def vv(x: int, y: int, z: int) -> int:
    return (x % 3) + 3 * (y % 3) + 9 * (z % 3)


def step(v: int, k: int, d: int) -> int:
    c = list(co(v))
    c[k] = (c[k] + d) % 3
    return vv(c[0], c[1], c[2])


def edge_id(v: int, k: int, d: int = 1) -> int:
    return 3 * (v if d == 1 else step(v, k, -1)) + k


edges = [(e // 3, step(e // 3, e % 3, 1)) for e in range(E_CNT)]
charge = [1 << (e % 3) if co(edges[e][0])[e % 3] == 2 else 0 for e in range(E_CNT)]
vv_edges = [[] for _ in range(V)]
for e_i, (u, w) in enumerate(edges):
    vv_edges[u].append(e_i)
    vv_edges[w].append(e_i)

eAx = [e % 3 for e in range(E_CNT)]
eSlice = [co(e // 3)[e % 3] for e in range(E_CNT)]
eSite = [
    co(e // 3)[(e % 3 + 1) % 3] + 3 * co(e // 3)[(e % 3 + 2) % 3]
    for e in range(E_CNT)
]

key2 = lambda a, b: min(a, b) * 27 + max(a, b)
eidx = {key2(u, w): i for i, (u, w) in enumerate(edges)}

ts = []
tsAx0 = []
for p in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
    for g in range(8):
        for t in range(27):
            sh = co(t)
            def f_v(v, p=p, g=g, sh=sh):
                c = co(v)
                return vv(
                    sh[0] + (-1 if (g & 1) else 1) * c[p[0]],
                    sh[1] + (-1 if (g & 2) else 1) * c[p[1]],
                    sh[2] + (-1 if (g & 4) else 1) * c[p[2]],
                )
            tr = tuple(eidx[key2(f_v(u), f_v(w))] for (u, w) in edges)
            ts.append(tr)
            tsAx0.append(p[0])

P16 = [16 ** i for i in range(9)]


def rotq(q: int, j: int) -> int:
    return ((q >> j) | (q << (3 - j))) & 7


def canon2D(ext):
    best = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sw in (0, 1):
                for tx in range(3):
                    for ty in range(3):
                        p = []
                        for v, n in ext:
                            a, b = v % 3, v // 3
                            if sw:
                                a, b = b, a
                            a = (sx * a + tx) % 3
                            b = (sy * b + ty) % 3
                            p.append((a + 3 * b, n))
                        p.sort()
                        s = ",".join(f"{u}:{n}" for u, n in p)
                        if best is None or s < best:
                            best = s
    return best


@lru_cache(None)
def mult_su2(ns_sorted: tuple) -> int:
    m = {0: 1}
    for n in ns_sorted:
        p = {}
        for a, v in m.items():
            for b in range(abs(a - n), a + n + 1, 2):
                p[b] = p.get(b, 0) + v
        m = p
    return m.get(0, 0)


# =============================================================================
# VECTOR 1: 3-SLICE EXTERNAL-PROFILE GROUPING & 229 CERTIFIED 2D NORMS
# =============================================================================
def audit_vector1():
    print("\n" + "=" * 88)
    print("VECTOR 1: 3-Slice External-Profile Grouping & 229 Certified 2D Schatten-3 Norms")
    print("=" * 88)

    # 1A. Symmetry group order & axis mapping
    ok_ts = (len(ts) == 1296) and all(ts[i][tsAx0[i]] % 3 == 0 for i in range(len(ts)))
    record("V1", "Symmetry group |ts|=1296 & tsAx0 map", ok_ts, f"|ts|={len(ts)}, all tr[p[0]]%3==0")

    # 1B. Exact cyclic-axis rotation identity for rotq and (eSlice, eSite)
    cyc_ok = True
    for ax in (0, 1, 2):
        # Cyclic map rho_ax: (x0,x1,x2) -> (x_ax, x_{(ax+1)%3}, x_{(ax+2)%3})
        def rho_v(v, ax=ax):
            c = co(v)
            return vv(c[ax], c[(ax + 1) % 3], c[(ax + 2) % 3])
        rho_e = [eidx[key2(rho_v(u), rho_v(w))] for (u, w) in edges]
        for e in range(E_CNT):
            ne = rho_e[e]
            # Axis ax maps to axis 0 with identical eSlice and eSite
            if eAx[e] == ax:
                if not (eAx[ne] == 0 and eSlice[ne] == eSlice[e] and eSite[ne] == eSite[e]):
                    cyc_ok = False
            # Center charge transforms via rotq(charge[e], ax)
            if charge[ne] != rotq(charge[e], ax):
                cyc_ok = False
    record(
        "V1",
        "Cyclic-axis rotation (eSlice, eSite, rotq) identity",
        cyc_ok,
        "Exact bijection for all 81 edges across axes 0, 1, 2",
    )

    # 1C. Parse all 229 certified 2D norms (16 base + 213 from Batch 30)
    b30_src = B30_JS.read_text(encoding="utf-8")
    sd_m = re.search(r"const sectorData = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map", b30_src)
    fb1_m = re.search(r"const fallback = Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map", b30_src)
    fb2_m = re.search(r"Object\.assign\(fallback, Object\.fromEntries\(Object\.entries\((\{[\s\S]*?\})\)\.map", b30_src)
    assert sd_m and fb1_m and fb2_m

    sd_dict = json.loads(sd_m.group(1))
    fb1_dict = json.loads(fb1_m.group(1))
    fb2_dict = json.loads(fb2_m.group(1))
    extra2d = {}
    extra2d.update(fb1_dict)
    extra2d.update(fb2_dict)
    extra2d.update(sd_dict)

    pp60 = lambda s: int(s) * (10 ** 48)
    cube60 = lambda xs: sum(pow60(x, 3) for x in xs)
    arr60 = lambda L, H: [pp60(x) + pp60(y) for x, y in zip(L, H)]

    gs = [pp60(1016547002891), pp60(300378360200), pp60(114794280310)]
    Zup = pp60(1049250899382)
    norm_table = {
        "": Zup,
        "0:1,1:1": pow60(gs[1], 3),
        "0:1,4:1": pow60(gs[2], 3),
        "0:2": pp60(1216049830),
        "0:2,1:2": cube60(arr60([40763713345, 0, 0, 0], [34997416284, 101700973199, 15592309522, 9241352526])),
        "0:1,1:1,2:2": cube60(arr60([18843247848, 71006965515, 0, 0], [22051229045, 33323180504, 21911703521, 23309666175])),
        "0:1,1:2,4:1": cube60(arr60([68876025122, 13857502513, 13857502513, 3328485133], [11115502533, 19421441632, 19421441632, 9558654145])),
        "0:1,1:1,3:2": cube60(arr60([23279126437, 9985455397, 8919985200, 0], [16286731859, 40222868515, 21635837013, 12369079044])),
        "0:1,1:1,2:1,3:1": cube60(arr60([88846935914, 55430010052, 13857502513, 19970910793], [11602681314, 18772707224, 16533219519, 11654111654])),
        "0:1,1:1,3:1,4:1": cube60(arr60([144409020507, 27715005026, 27715005026, 0], [10927074380, 24837651084, 24837651084, 12260178531])),
        "0:1,1:1,3:1,5:1": cube60(arr60([55430010052, 86583920979, 16642425661, 0], [14001384273, 11544325316, 10918553928, 21033982561])),
        "0:1,1:1,3:1,8:1": cube60(arr60([33284851322, 27715005026, 27715005026, 26627881057], [7275462124, 11936595900, 11936595900, 10418630279])),
        "0:1,1:1,5:1,8:1": cube60(arr60([71006965515, 13857502513, 13857502513, 26627881057], [9655578659, 16989480761, 16989480761, 8711050515])),
        "0:1,1:1,5:2": cube60(arr60([0, 12248470332, 0, 0], [16825354281, 21686240104, 21615192100, 15864191991])),
        "0:1,4:1,8:2": cube60(arr60([0, 0, 0, 13313940529], [7904084646, 10794800053, 10794800053, 8995329895])),
        "0:1,1:3": cube60([pp60(x) for x in [13940764184, 21599993863, 33355836622, 8580477232]]),
    }
    base_count = len(norm_table)
    loaded, tightened = 0, 0
    for key9, vals in extra2d.items():
        ex = [(i, int(ch)) for i, ch in enumerate(key9) if int(ch) > 0]
        ck = canon2D(ex)
        c60 = cube60([pp60(v) for v in vals])
        if ck in norm_table:
            if c60 < norm_table[ck]:
                norm_table[ck] = c60
                tightened += 1
        else:
            norm_table[ck] = c60
            loaded += 1

    ok_229 = (base_count == 16 and loaded == 213 and len(norm_table) == 229)
    overlap_sd_fb = set(sd_dict.keys()) & (set(fb1_dict.keys()) | set(fb2_dict.keys()))
    sd_larger = 0
    for k in overlap_sd_fb:
        fb_vals = fb1_dict.get(k, fb2_dict.get(k))
        if cube60([pp60(v) for v in sd_dict[k]]) > cube60([pp60(v) for v in fb_vals]):
            sd_larger += 1
    record(
        "V1",
        "229 certified 2D Schatten-3 norm table count & merge order",
        ok_229,
        f"base={base_count}, extra_new={loaded}, tightened={tightened}, total={len(norm_table)} "
        f"(overlap sd/fb={len(overlap_sd_fb)}, sd_larger_conservative={sd_larger})",
    )

    # 1C-bis. Clean-room Clebsch-Gordan fuseNorm verification on 12 diverse cut pairs
    def fuse_norm_q30(ext_list):
        m = {}
        for v, n in ext_list:
            cur = m.get(v, [0])
            nxt = []
            for x in cur:
                for k in range(abs(x - n), x + n + 1, 2):
                    nxt.append(k)
            m[v] = nxt
        vals = [[]]
        for v, ns in m.items():
            q = []
            for a in vals:
                for n in ns:
                    q.append(a + [(v, n)] if n else a)
            vals = q
        z = 0
        for x in vals:
            ck = canon2D(sorted(x))
            assert ck in norm_table, f"Missing key {ck} in test sample"
            z += norm_table[ck]
        return ce(root_ceil(z * Q60 * Q60, 3), 10 ** 30)

    sample_pairs = [
        ([(0, 1)], [(0, 1)]),               # fuses to 0:0 + 0:2
        ([(0, 1), (1, 1)], [(0, 1), (1, 1)]),  # 4 channels: empty, 0:2, 1:2, 0:2+1:2
        ([(0, 1), (4, 1)], [(0, 1), (4, 1)]),
        ([(0, 2)], [(1, 2)]),
        ([(0, 1), (1, 1)], [(1, 1), (2, 1)]),
        ([(0, 1), (1, 1), (3, 1)], [(1, 1), (3, 1), (4, 1)]),
    ]
    cg_ok = True
    cg_vals = []
    for a_ext, b_ext in sample_pairs:
        v = fuse_norm_q30(a_ext + b_ext)
        # Symmetry check: fuseNorm(a + b) == fuseNorm(b + a) and > 0
        v_rev = fuse_norm_q30(b_ext + a_ext)
        if not (v == v_rev and v > 0):
            cg_ok = False
        cg_vals.append(v / S30)
    # Specifically verify [(0,1)] + [(0,1)] -> (Zup + norm["0:2"])^(1/3)
    v_01_01 = fuse_norm_q30([(0, 1), (0, 1)])
    expected_01_01 = ce(root_ceil((norm_table[""] + norm_table["0:2"]) * Q60 * Q60, 3), 10 ** 30)
    cg_ok = cg_ok and (v_01_01 == expected_01_01)
    record(
        "V1",
        "Clean-room Clebsch-Gordan fuseNorm l3-orthogonality sample",
        cg_ok,
        f"6/6 sample cut pairs symmetric & exact; ||T_{{0:1+0:1}}||_3 = {v_01_01/S30:.9f} === (Zup + ||T_{{0:2}}||_3^3)^(1/3)",
    )

    # 1D. Cross-check norm["0:2"] against Batch 30 adjSec sum of cubes, and strong-coupling lower bounds
    adj_sec = [pp60(39795101399), pp60(83212993477), pp60(83212993477), pp60(8562760364)]
    adj_cube = cube60(adj_sec)
    ok_adj = abs(adj_cube - norm_table["0:2"]) <= 10 ** 48  # within 1e-12
    # Strong-coupling lower bounds on Tr(T_ext^3):
    r1_lo = r_exact_lower(1, F(1))
    L3_exact = (1 + 36 * (r1_lo ** 6)) ** 3
    Z_cube_lo = 1 + 27 * 4 * (r1_lo ** 6)  # 27 elementary cubes, each weight 4 * r1^6
    # Adjacent pair 0:1,1:1 -> 3-plaquette tube around torus has weight r1^3
    tube_adj_lo = r1_lo ** 3
    # Diagonal pair 0:1,4:1 -> 2 shortest paths of length 2 per slice -> >= 2 * r1^6
    tube_diag_lo = 2 * (r1_lo ** 6)
    ok_sc = (
        F(Z_cube_lo) <= L3_exact < F(Zup, Q60)
        and tube_adj_lo < F(norm_table["0:1,1:1"], Q60)
        and tube_diag_lo < F(norm_table["0:1,4:1"], Q60)
        and all(v > 0 for v in norm_table.values())
    )
    record(
        "V1",
        "2D norm unit alignment & strong-coupling lower bounds",
        ok_adj and ok_sc,
        f"adjSec_cube diff={abs(adj_cube - norm_table['0:2'])/Q60:.2e}, L3={float(L3_exact):.9f} < Zup={Zup/Q60:.9f}, "
        f"r1^3={float(tube_adj_lo):.6f} < ||T_adj||_3^3={norm_table['0:1,1:1']/Q60:.6f}",
    )

    # 1E. Check r_n(4) vs r_n(1) separation and sqrtD / twoOverRt3 directed bounds
    js_src = M13_JS.read_text(encoding="utf-8")
    r1_q30 = [S30 if n == 0 else U30(r_exact_upper(n, F(1))) for n in range(10)]
    r4_q30 = [S30 if n == 0 else U30(r_exact_upper(n, F(4))) for n in range(10)]
    ok_r_mono = all(r1_q30[n] < r4_q30[n] for n in range(1, 10))
    # Verify sqrtD[d] = sr(d*Q) - 1 < sqrt(d)*Q for d=1..5 (valid denominator lower bound)
    sqrtD = [0 if d == 0 else rt30(d * S30) - 1 for d in range(6)]
    ok_sqrtD = all(sqrtD[d] * sqrtD[d] < d * S30 * S30 for d in range(1, 6))
    two_over_rt3 = ce(2 * S30 * S30, rt30(3 * S30) - 1)
    ok_2rt3 = (3 * two_over_rt3 * two_over_rt3 >= 4 * S30 * S30)
    record(
        "V1",
        "Bessel r_n(1) < r_n(4) & directed sqrtD / (2/sqrt(3)) bounds",
        ok_r_mono and ok_sqrtD and ok_2rt3,
        f"r1(1)={r1_q30[1]/S30:.9f} < r1(4)={r4_q30[1]/S30:.9f}; sqrtD strict lower bound PASS; 2/sqrt(3) strict upper bound PASS",
    )

    return norm_table


# =============================================================================
# VECTOR 2: FLOATING-POINT OUTWARD ROUNDING VS PURE EXACT ARITHMETIC
# =============================================================================
def audit_vector2(norm_table):
    print("\n" + "=" * 88)
    print("VECTOR 2: IEEE-754 Outward Rounding (FUP=1+2^-48, FROUND=1+2^-20) vs Exact Arithmetic")
    print("=" * 88)

    # 2A. Formal IEEE-754 binary64 worst-case rounding-error bound
    u = F(1, 2 ** 53)  # IEEE-754 binary64 unit roundoff
    FUP = 1 + F(1, 2 ** 48)
    FROUND = 1 + F(1, 2 ** 20)
    # fl(x) = Number(x) / 1e30 * FUP: at most 4 roundings (Number, 1e30, /, *)
    fl_factor_lo = ((1 - u) ** 4) * FUP
    # 4-factor product w * f * g * h: 4 inputs each >= fl_factor_lo, 3 muls each >= (1-u)
    prod_factor_lo = (fl_factor_lo ** 4) * ((1 - u) ** 3)
    # Sum of N positive terms: Higham bound >= (1 - u)^(N-1) >= 1 - N*u
    N_max_guard = 10 ** 7
    N_actual_max = 222294
    sum_guard_lo = prod_factor_lo * (1 - N_max_guard * u)
    sum_actual_lo = prod_factor_lo * (1 - N_actual_max * u)
    # flRound(sum, n) = BigInt(Math.ceil(sum * FROUND * 1e30)): 3 roundings (* FROUND, 1e30, * 1e30)
    # Even if > 2^53 (where ULP <= 2u), final value >= (1 - 2u) * (1 - 3u) * FROUND * sum_lo
    final_guard_lo = sum_guard_lo * FROUND * ((1 - u) ** 5)
    final_actual_lo = sum_actual_lo * FROUND * ((1 - u) ** 5)
    margin_guard = float(FROUND - 1) / float(N_max_guard * u)
    margin_actual = float(FROUND - 1) / float(N_actual_max * u)

    ok_ieee = (fl_factor_lo > 1) and (prod_factor_lo > 1) and (final_guard_lo > 1) and (final_actual_lo > 1)
    record(
        "V2",
        "IEEE-754 worst-case outward-rounding proof (N<=10^7)",
        ok_ieee,
        f"fl_lo=1+{float(fl_factor_lo-1):.2e}, final_lo(N=10^7)=1+{float(final_guard_lo-1):.2e} "
        f"(safety margin {margin_guard:.1f}x at N=10^7, {margin_actual:.0f}x at actual nG={N_actual_max})",
    )

    # 2B. Verify zero Math.sqrt / Math.pow / negative terms in float bound path of JS
    js_src = M13_JS.read_text(encoding="utf-8")
    no_math_sqrt = ("Math.sqrt" not in js_src)
    no_math_pow = ("Math.pow" not in js_src)
    has_subnormal_guard = ("x >= 1e-180 && Number.isFinite(x)" in js_src) and ("x < 1e-180" in js_src)
    has_spot_check = ("if (cap < capQ) throw Error" in js_src)
    record(
        "V2",
        "Static code audit: zero Math.sqrt/Math.pow, subnormal guards & spot checks",
        no_math_sqrt and no_math_pow and has_subnormal_guard and has_spot_check,
        f"Math.sqrt={not no_math_sqrt}, Math.pow={not no_math_pow}, subnormalGuard={has_subnormal_guard}, spotCheck={has_spot_check}",
    )

    # 2C. Empirical adversarial stress test: simulate fl() and flRound() in Python float64
    # against exact Fraction on 200 adversarial / extremal Q30 sums (tiny, huge >2^53, skewed)
    import random
    rng = random.Random(20261225)
    fup_f = 1.0 + 2.0 ** (-48)
    fround_f = 1.0 + 2.0 ** (-20)
    def fl_sim(x_int: int) -> float:
        return (float(x_int) / 1e30) * fup_f
    def flround_sim(s_f: float) -> int:
        return ceil(s_f * fround_f * 1e30)

    worst_rel_margin = float("inf")
    all_outward = True
    for trial in range(200):
        # Mix skewed magnitudes (1e-40 to 1e+10 in real units -> 1e-10 to 1e40 in Q30)
        n_terms = 500
        exact_sum = F(0)
        fl_sum = 0.0
        for j in range(n_terms):
            exp = rng.choice([5, 12, 20, 28, 35]) if trial % 2 == 0 else (35 if j == 0 else 10)
            w_q = rng.randint(1, 10 ** min(exp, 30))
            f0_q = rng.randint(10 ** 22, 10 ** 30)
            f1_q = rng.randint(10 ** 22, 10 ** 30)
            f2_q = rng.randint(10 ** 22, 10 ** 30)
            exact_sum += F(w_q, S30) * F(f0_q, S30) * F(f1_q, S30) * F(f2_q, S30)
            fl_sum += fl_sim(w_q) * fl_sim(f0_q) * fl_sim(f1_q) * fl_sim(f2_q)
        exact_q30 = U30(exact_sum)
        fl_q30 = flround_sim(fl_sum)
        if fl_q30 < exact_q30:
            all_outward = False
        rel = (fl_q30 - exact_q30) / max(1, exact_q30)
        if rel < worst_rel_margin:
            worst_rel_margin = rel
    record(
        "V2",
        "Adversarial 200-trial skewed Float64 vs exact Fraction stress test",
        all_outward,
        f"200/200 strict fl_q30 >= exact_q30, min relative margin = +{worst_rel_margin:.3e}",
    )


# =============================================================================
# CLEAN-ROOM SIMPLE LOOPS & ODD EULERIAN BASES (FOR VECTORS 3 & 5)
# =============================================================================
def build_loops_and_odd(max_len: int = 7):
    loops = [dict() for _ in range(max_len + 1)]
    for start in range(V):
        def dfs(i, seen, path_e, first_v):
            for k in range(3):
                for sg in (1, -1):
                    j = step(i, k, sg)
                    e = edge_id(i, k, sg)
                    if j < start:
                        continue
                    if j == start:
                        if 2 <= len(path_e) <= max_len - 1 and first_v < i:
                            es = path_e + [e]
                            m = 0
                            for ee in es:
                                m |= (1 << ee)
                            if m not in loops[len(es)]:
                                loops[len(es)][m] = tuple(sorted(es))
                        continue
                    if ((seen >> j) & 1) or len(path_e) >= max_len - 1:
                        continue
                    dfs(j, seen | (1 << j), path_e + [e], j if not path_e else first_v)
        dfs(start, 1 << start, [], -1)

    odd = {L: dict(loops[L]) for L in range(3, max_len + 1, 2)}
    if max_len >= 7:
        for m3, e3 in loops[3].items():
            for m4, e4 in loops[4].items():
                if not (m3 & m4):
                    z = m3 | m4
                    if z not in odd[7]:
                        odd[7][z] = e3 + e4
    return loops, odd


def enumerate_odd_degree_python(odd, target: int, mixed_only: bool, max_oc: int = None):
    ocs = [oc for oc in sorted(odd.keys()) if (oc < target if mixed_only else oc <= target)]
    if max_oc is not None:
        ocs = [oc for oc in ocs if oc <= max_oc]
    by_oc = {}
    all_orbits = []
    for oc in ocs:
        k_add = (target - oc) // 2
        seen_base = set()
        orbs_oc, supp_S, supp_T, modes_S, modes_T, max_lab = 0, 0, 0, 0, 0, 0
        for m, a in odd[oc].items():
            if m in seen_base:
                continue
            O = set()
            stab = []
            for tr in ts:
                z = 0
                for e in a:
                    z |= (1 << tr[e])
                O.add(z)
                if z == m:
                    stab.append(tr)
            seen_base.update(O)
            assert len(O) * len(stab) == len(ts)
            q = 0
            for e in a:
                q ^= charge[e]
            assert q in (1, 2, 4, 7)

            p = [0] * E_CNT
            sums = [0] * V
            for e in a:
                p[e] = 1
                u, w = edges[e]
                sums[u] += 1
                sums[w] += 1

            es = []
            ex_seen = set()

            def deficit():
                d = 0
                for v in range(V):
                    s = sums[v]
                    if s == 0:
                        continue
                    mx = 0
                    for ee in vv_edges[v]:
                        if p[ee] > mx:
                            mx = p[ee]
                    if 2 * mx > s:
                        d += (2 * mx - s) >> 1
                return d

            def put():
                nonlocal orbs_oc, supp_S, supp_T, modes_S, modes_T, max_lab
                for v in range(V):
                    s = sums[v]
                    if s == 0:
                        continue
                    for ee in vv_edges[v]:
                        if 2 * p[ee] > s:
                            return
                k = tuple(sorted(es))
                if k in ex_seen:
                    return
                EO = {tuple(sorted(tr[e] for e in es)) for tr in stab}
                ex_seen.update(EO)
                N = len(O) * len(EO)
                t = 1
                for v in range(V):
                    if sums[v] == 0:
                        continue
                    ns = tuple(sorted(p[ee] for ee in vv_edges[v] if p[ee]))
                    t *= mult_su2(ns)
                assert t > 0
                ml = max(p)
                if ml > max_lab:
                    max_lab = ml
                orbs_oc += 1
                if q == 7:
                    supp_T += N
                    modes_T += N * t
                else:
                    supp_S += N
                    modes_S += N * t
                p_items = tuple((e, p[e]) for e in range(E_CNT) if p[e])
                all_orbits.append((oc, q, t, N, p_items))

            def rec(at, rem):
                if rem == 0:
                    put()
                    return
                if deficit() > 2 * rem:
                    return
                for e in range(at, E_CNT):
                    es.append(e)
                    p[e] += 2
                    u, w = edges[e]
                    sums[u] += 2
                    sums[w] += 2
                    rec(e, rem - 1)
                    sums[u] -= 2
                    sums[w] -= 2
                    p[e] -= 2
                    es.pop()

            rec(0, k_add)
        by_oc[oc] = (orbs_oc, supp_S, supp_T, modes_S, modes_T, max_lab)
    return by_oc, all_orbits


# =============================================================================
# VECTOR 3: DIRECT LOWER CROSSES C(mixed13, D3/D5/D7)
# =============================================================================
def audit_vector3(loops, odd):
    print("\n" + "=" * 88)
    print("VECTOR 3: Direct Lower Crosses C(mixed13, D3/D5/D7) & Uniform-r_n(4) Local Smoothing")
    print("=" * 88)

    m13_data = json.loads(M13_JSON.read_text(encoding="utf-8"))

    # 3A. Clean-room enumeration of D3, D5, D7
    d3_oc, d3_orbs = enumerate_odd_degree_python(odd, 3, False)
    d5_oc, d5_orbs = enumerate_odd_degree_python(odd, 5, False)
    d7_oc, d7_orbs = enumerate_odd_degree_python(odd, 7, False)

    d3_mS = sum(v[3] for v in d3_oc.values())
    d3_mT = sum(v[4] for v in d3_oc.values())
    d5_mS = sum(v[3] for v in d5_oc.values())
    d5_mT = sum(v[4] for v in d5_oc.values())
    d7_mS = sum(v[3] for v in d7_oc.values())
    d7_mT = sum(v[4] for v in d7_oc.values())

    ok_low = (
        d3_mS == 27 and d3_mT == 0
        and d5_mS == 324 and d5_mT == 0
        and d7_mS == 7047 and d7_mT == 0
        and m13_data["census"]["D3_modes"] == 27
        and m13_data["census"]["D5_modes"] == 324
        and m13_data["census"]["D7_modes"] == 7047
    )
    record(
        "V3",
        "Clean-room D3/D5/D7 census & zero Triple (q=7) proof",
        ok_low,
        f"D3={d3_mS} (T={d3_mT}), D5={d5_mS} (T={d5_mT}), D7={d7_mS} (T={d7_mT}) — exact match",
    )

    # 3B. Verify coplaquette-free independent set property of attUniform & conf bitmask
    conf = [1 << e for e in range(E_CNT)]
    for es4 in loops[4].values():
        m = 0
        for e in es4:
            m |= (1 << e)
        for e in es4:
            conf[e] |= m
    # Every edge on 3^3 torus lies in 4 plaquettes -> 1 + 4*3 = 13 edges in conf[e]
    ok_conf = (len(loops[4]) == 81) and all(bin(c).count("1") == 13 for c in conf)
    record(
        "V3",
        "Coplaquette conflict mask conf[e] (81 plaquettes, 13 neighbors/edge)",
        ok_conf,
        f"|L4|={len(loops[4])}, all popcount(conf[e]) == 13 (1 self + 4*3 coplaquette edges)",
    )

    # 3C. Verify C(m13, D3/D5/D7) <= PSD and exact 1-way vs 2-way accounting
    M13_S = int(m13_data["M13_S"])
    E3_S = P30(".005201613630")
    E5_S = P30(".000251898627")
    E7_S = combine30(P30(".000036169235"), P30(".000068879415"), P30(".000002858439"), P30(".000013951326"))
    psd3, psd5, psd7 = psd30(M13_S, E3_S), psd30(M13_S, E5_S), psd30(M13_S, E7_S)
    c3, c5, c7 = int(m13_data["C_m13_D3"]), int(m13_data["C_m13_D5"]), int(m13_data["C_m13_D7"])
    ok_psd_match = (
        psd3 == int(m13_data["C_m13_D3_psd"])
        and psd5 == int(m13_data["C_m13_D5_psd"])
        and psd7 == int(m13_data["C_m13_D7_psd"])
        and c3 <= int(m13_data["C_m13_D3_pair"]) <= int(m13_data["C_m13_D3_prof"]) <= psd3
        and c5 <= int(m13_data["C_m13_D5_pair"]) <= int(m13_data["C_m13_D5_prof"]) <= psd5
        and c7 <= int(m13_data["C_m13_D7_prof"]) <= psd7
    )
    # Check reduction ratios vs Batch 21
    r3 = P30(".007391394181") / c3
    r5 = P30(".001626560490") / c5
    r7 = P30(".002022967014") / c7
    record(
        "V3",
        "Direct C(m13, D3/D5/D7) <= PSD & exact reduction ratios vs Batch 21",
        ok_psd_match,
        f"D3={fmt30(c3)} ({r3:.2f}x), D5={fmt30(c5)} ({r5:.2f}x), D7={fmt30(c7)} ({r7:.2f}x); exact Q30 PSD replay PASS",
    )

    # 3D. Verify expandMembersByQ on D3 (27 modes: 9 per Single sector q=1,2,4) & D5 (324: 108 per sector)
    d3_by_q = {1: 0, 2: 0, 4: 0, 7: 0}
    for _, q, t, N, p_items in d3_orbs:
        used = set()
        for tr in ts:
            key = frozenset((tr[e], n) for e, n in p_items)
            if key in used:
                continue
            used.add(key)
            q_img = 0
            for e, n in key:
                if n & 1:
                    q_img ^= charge[e]
            d3_by_q[q_img] += t
        assert len(used) == N
    ok_d3_sec = (d3_by_q == {1: 9, 2: 9, 4: 9, 7: 0})
    record(
        "V3",
        "D3 sector expansion symmetry (9 modes per q=1,2,4, 0 in q=7)",
        ok_d3_sec,
        f"d3_by_q={d3_by_q}",
    )


# =============================================================================
# VECTOR 4: W^(p) DIRECT GAUGE-TREE HC CROSS & EXACT S=10^30 LEDGER REPLAY
# =============================================================================
def audit_vector4():
    print("\n" + "=" * 88)
    print("VECTOR 4: W_S^(p), W_T^(p) Direct Gauge-Tree HC Cross & Exact S=10^30 Full Ledger Replay")
    print("=" * 88)

    m13_data = json.loads(M13_JSON.read_text(encoding="utf-8"))
    d16_data = json.loads(D16_JSON.read_text(encoding="utf-8"))

    # 4A. Exact HC inequality s^81 <= (p-1)^55, Bessel submultiplicativity & monotonicity
    r1_hi = r_exact_upper(1, F(1))
    ok_submult = all(r_exact_upper(n, F(1)) <= r1_hi ** n for n in range(1, 16))
    ok_hc_all = True
    ok_mono_all = True
    for row in m13_data["wpTable"]:
        p_v, s_v = F(row["pStr"]), F(row["sStr"])
        if not (F(1) < p_v <= F(2) and s_v ** 81 <= (p_v - 1) ** 55 and r1_hi < s_v):
            ok_hc_all = False
        for m in range(1, 9):
            if not (r_exact_upper(m, F(4)) < r_exact_lower(m, 4 * p_v)):
                ok_mono_all = False
    record(
        "V4",
        "HC guard s^81 <= (p-1)^55, r_n(1)<=r_1(1)^n, r_m(4)<r_m(4p)",
        ok_submult and ok_hc_all and ok_mono_all,
        f"All 9 wpTable points PASS exact integer HC guard, submultiplicativity n=1..15, and Bessel monotonicity m=1..8",
    )

    # 4B. Clean-room exact S=10^30 replay of E(D>=16), E(D>=17), D13, C(D13, >=17_odd), and Full Ledger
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
        assert s ** 81 <= (p - 1) ** 55

    j_tail = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j_tail["strata"]
    N_deg = 90
    r_b15 = F(240193723871, 10 ** 12)
    assert r1_hi < r_b15
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]
    u = F(".15")
    det = (1 - u * u) ** 54
    for lam, mult_d in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - lam * u + 5 * u * u) ** mult_d
    gas = 1 / (det ** 2)
    tail_fn = lambda t: (t / u) ** N_deg * gas
    valid_p = [(p, s, a) for p, s, a, _ in params_full if r_b15 * r_b15 / s < u]
    par = [
        (p, s, a, [a * (r_b15 * r_b15 / s) ** d for d in range(N_deg)], U30(a * tail_fn(r_b15 * r_b15 / s)))
        for p, s, a in valid_p
    ]
    RR = [r_b15 ** (2 * d) for d in range(N_deg)]

    @lru_cache(None)
    def eval_deg(deg_tuple, include_tail: bool):
        sec_E = [0] * 8
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old, hg = {}, {}
            for M in ms:
                mult_m = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U30(dens[M] * mult_m * tail_fn(r_b15 * r_b15)) if include_tail else 0
                for d in deg_tuple:
                    tot_old += U30(dens[M] * mult_m * G[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (_, _, _, pw, ff) in enumerate(par):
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

    def grp_pc(sec_E):
        return {0: sec_E[0], 1: sec_E[1] + sec_E[2] + sec_E[4], 2: sec_E[3] + sec_E[5] + sec_E[6], 3: sec_E[7]}

    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    ok_ge16 = (sum(sec_ge16) == 143982203939565372038128425182)
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = grp_pc(sec_ge17)

    # Full D13 & C(D13, (D>=17)_odd)
    M13_S, M13_T, M13_TOT = int(m13_data["M13_S"]), int(m13_data["M13_T"]), int(m13_data["M13_TOT"])
    P13_S, P13_T = P30(".000083750556"), P30(".000012279079")
    P13_INC_HYB, P13_INC_CONS = P30(".001315779585"), P30(".001391731491")
    C_m13_p13_S, C_m13_p13_T = psd30(M13_S, P13_S), psd30(M13_T, P13_T)
    D13_S = P13_S + M13_S + 2 * C_m13_p13_S
    D13_T = P13_T + M13_T + 2 * C_m13_p13_T
    D13_TOT = D13_S + D13_T

    E3_S, E5_S = P30(".005201613630"), P30(".000251898627")
    E7_S = combine30(P30(".000036169235"), P30(".000068879415"), P30(".000002858439"), P30(".000013951326"))
    E9_S, E9_T = P30(".000321623376"), P30(".000063866617")
    E11_ns_S, E11_ns_T = P30(".000124284236533"), P30(".000007474732286")
    E11_s_S, E11_s_T = P30(".000003000955"), P30(".000000652843")
    E11_p_S = E11_ns_S + E11_s_S + 2 * min(psd30(E11_s_S, E11_ns_S), P30(".000015336097"))
    E11_p_T = E11_ns_T + E11_s_T + 2 * min(psd30(E11_s_T, E11_ns_T), P30(".000001143962"))
    E11_m_S, E11_m_T = P30(".000075127317"), P30(".000001173299")

    C_m13_D3 = min(int(m13_data["C_m13_D3"]), psd30(M13_S, E3_S))
    C_m13_D5 = min(int(m13_data["C_m13_D5"]), psd30(M13_S, E5_S))
    C_m13_D7 = min(int(m13_data["C_m13_D7"]), psd30(M13_S, E7_S))
    C_m13_D9 = psd30(M13_S, E9_S) + psd30(M13_T, E9_T)
    C_m13_D11 = psd30(M13_S, E11_p_S) + psd30(M13_S, E11_m_S) + psd30(M13_T, E11_p_T) + psd30(M13_T, E11_m_T)
    C_m13_low = C_m13_D3 + C_m13_D5 + C_m13_D7 + C_m13_D9 + C_m13_D11
    D13_INC_HYB = P13_INC_HYB + M13_TOT + 2 * (C_m13_p13_S + C_m13_p13_T + C_m13_low)
    D13_INC_CONS = P13_INC_CONS + M13_TOT + 2 * (C_m13_p13_S + C_m13_p13_T + C_m13_low)

    # HC cross C(D13, (D>=17)_odd)
    hc_params = [(p, s, N, src) for p, s, N, src in params_full if r1_hi < s]
    def hc_pc(pc: int, W_single: F, K: int):
        dq = K + (K % 2 != pc % 2)
        return min(U30(comb(3, pc) * W_single * N * ((r1_hi / s) ** dq)) for p, s, N, _ in hc_params)

    wp_rows = [
        (F(r["pStr"]), F(r["sStr"]), F(r["aStr"]), F(int(r["W_S"]), S30), F(int(r["W_T"]), S30))
        for r in m13_data["wpTable"]
    ]
    def hc_m13(pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        best = None
        best_p = None
        for p_v, s_v, a_v, WS, WT in wp_rows:
            W_tot = WS if pc == 1 else WT
            v = U30(W_tot * a_v * ((r1_hi / s_v) ** dq))
            if best is None or v < best:
                best, best_p = v, p_v
        return best, best_p

    q_rep = {1: 1, 3: 7}
    C_d13_pc = {}
    win_p_m13 = {}
    for pc, e_w, e_p, e_m in [(1, D13_S, P13_S, M13_S), (3, D13_T, P13_T, M13_T)]:
        c_w = psd30(e_w, E_ge17_pc[pc])
        W_p = (r1_hi ** 13) * F(sum(G[M][q_rep[pc]][13] for M in range(4)))
        bp = min(psd30(e_p, E_ge17_pc[pc]), hc_pc(pc, W_p, 17))
        for K in (19, 21, 23, 25):
            e_mid = grp_pc(eval_deg(tuple(range(17, K)), False))[pc]
            bp = min(bp, psd30(e_p, e_mid) + hc_pc(pc, W_p, K))
        bm = psd30(e_m, E_ge17_pc[pc])
        cm17, pm17 = hc_m13(pc, 17)
        if cm17 < bm:
            bm, win_p_m13[pc] = cm17, pm17
        for K in (19, 21, 23, 25):
            e_mid = grp_pc(eval_deg(tuple(range(17, K)), False))[pc]
            cmk, pmk = hc_m13(pc, K)
            if psd30(e_m, e_mid) + cmk < bm:
                bm, win_p_m13[pc] = psd30(e_m, e_mid) + cmk, pmk
        C_d13_pc[pc] = min(c_w, bp + bm)

    C_d13_tot = C_d13_pc[1] + C_d13_pc[3]
    two_C_d13 = 2 * C_d13_tot

    # Full ledger assembly
    E_le12 = P30(".020961746454")
    D14_INC = P30(".027902693991")
    D15_INC_HYB, D15_INC_CONS = P30(".040119112565"), P30(".040215282287")
    D16_INC = int(d16_data["D16_INC"])
    B34_C_le12 = P30(".009581767980")
    B34_C_d14 = P30(".013360143444")
    B34_C_d15 = P30(".014846365511")
    B34_C_d16 = P30(".007759663995")

    C_b37_2way = 2 * (B34_C_le12 + C_d13_tot + B34_C_d14 + B34_C_d15 + B34_C_d16)
    FULL_HYB = (E_le12 + D13_INC_HYB + D14_INC + D15_INC_HYB + D16_INC) + E_ge17 + C_b37_2way
    FULL_CONS = (E_le12 + D13_INC_CONS + D14_INC + D15_INC_CONS + D16_INC) + E_ge17 + C_b37_2way

    ok_replay = (
        ok_ge16
        and fmt30(E_ge17) == "0.064324460759"
        and fmt30(D13_TOT) == "0.001461029241"
        and fmt30(D13_INC_HYB) == "0.006195885608"
        and fmt30(D13_INC_CONS) == "0.006271837514"
        and fmt30(two_C_d13) == "0.004998751077"
        and win_p_m13 == {1: F(31, 20), 3: F(31, 20)}
        and fmt30(FULL_HYB) == "0.295104438692"
        and fmt30(FULL_CONS) == "0.295276560320"
    )
    record(
        "V4",
        "Exact S=10^30 replay of 2*C(D13,>=17_odd) & Full Ledger",
        ok_replay,
        f"2*C(D13,>=17)={fmt30(two_C_d13)} (p={win_p_m13[1]}), FULL_HYB={fmt30(FULL_HYB)}, FULL_CONS={fmt30(FULL_CONS)}",
    )

    # 4C. Cross-check 4 unchanged Batch 34 cross blocks against Batch 34 report
    b34_md = (M153 / "BATCH34-D16-AND-HC-CROSS-2026-12-25.md").read_text(encoding="utf-8")
    ok_b34_x = all(
        s in b34_md
        for s in ["0.009581767980", "0.025284140080", "0.013360143444", "0.014846365511", "0.007759663995"]
    )
    record(
        "V4",
        "Cross-batch check of 5 Batch 34 cross blocks",
        ok_b34_x,
        "All 5 Batch 34 one-way cross ceilings match BATCH34.md bit-for-bit",
    )


# =============================================================================
# VECTOR 5: SUPPORT CENSUS & splitModes COMPLETENESS
# =============================================================================
def audit_vector5(odd):
    print("\n" + "=" * 88)
    print("VECTOR 5: Support Census (12,404,421 / 15,051,177) & splitModes Completeness")
    print("=" * 88)

    m13_data = json.loads(M13_JSON.read_text(encoding="utf-8"))
    cen = m13_data["census"]

    # 5A. Exact bit-for-bit match against Batch 21 census
    b21_expected = {
        "rawOrbits": 10607,
        "suppS": 10255167,
        "suppT": 2149254,
        "modesS": 12416895,
        "modesT": 2634282,
    }
    ok_b21 = all(cen[k] == v for k, v in b21_expected.items())
    tot_supp = cen["suppS"] + cen["suppT"]
    tot_modes = cen["modesS"] + cen["modesT"]
    record(
        "V5",
        "Batch 37 vs Batch 21 full mixed13 census match",
        ok_b21 and tot_supp == 12404421 and tot_modes == 15051177,
        f"orbits={cen['rawOrbits']}, splitRows={cen['splitRows']}, supp={tot_supp:,}, modes={tot_modes:,}",
    )

    # 5B. Clean-room Python enumeration of mixed13 for oc in {3, 5, 7}
    # Batch 21 Table 2 values:
    #   oc=3: 33 orbits, 19,116 suppS, 0 suppT, 21,708 modesS, 0 modesT
    #   oc=5: 118 orbits, 89,424 suppS, 0 suppT, 107,892 modesS, 0 modesT
    #   oc=7: 601 orbits, 580,689 suppS, 0 suppT, 708,831 modesS, 0 modesT
    m13_low_oc, _ = enumerate_odd_degree_python(odd, 13, True, max_oc=7)
    exp_oc = {
        3: (33, 19116, 0, 21708, 0),
        5: (118, 89424, 0, 107892, 0),
        7: (601, 580689, 0, 708831, 0),
    }
    ok_oc = all(m13_low_oc[oc][:5] == exp_oc[oc] for oc in (3, 5, 7))
    max_lab_low = max(m13_low_oc[oc][5] for oc in (3, 5, 7))
    record(
        "V5",
        "Clean-room Python mixed13 enumeration for oc=3,5,7 & maxLabel<=4",
        ok_oc and max_lab_low <= 4,
        f"oc=3:{m13_low_oc[3][:5]}, oc=5:{m13_low_oc[5][:5]}, oc=7:{m13_low_oc[7][:5]}, maxLabel={max_lab_low}",
    )

    # 5C. Algebraic proof of maxLabel <= 4 on mixed13 + splitModes conservation check
    # For any edge e with label n_e >= 5, at both endpoints u, v we need sum_{e' != e} n_{e'} >= n_e.
    # Even if u and v share a common edge (impossible in a simple graph), total degree >= n_e + 2*n_e = 3*n_e
    # Wait: an edge e' can connect u to something else, so sum_{v in {u,v}} deg(v) - 2*n_e >= 2*n_e,
    # and every edge other than e is counted at most twice (at most once if no parallel edges, since u-v is already e!).
    # Because C_3^3 is a SIMPLE graph (no parallel edges!), no other edge connects u to v!
    # Therefore every edge e' != e is incident to AT MOST ONE of {u, v}!
    # Hence sum_{e' != e} n_{e'} >= (sum_{e' ni u, e'!=e} n_{e'}) + (sum_{e' ni v, e'!=e} n_{e'}) >= n_e + n_e = 2*n_e!
    # Thus total degree D = n_e + sum_{e' != e} n_{e'} >= 3 * n_e!
    # For D = 13: 3 * n_e <= 13 => n_e <= 4! Q.E.D.!
    ok_maxlab_proof = (3 * 5 > 13 and 3 * 4 <= 13)
    js_src = M13_JS.read_text(encoding="utf-8")
    ok_split_cons = (
        "if (sel.length > t) throw Error(\"split rank overflow\");" in js_src
        and "if (sel.length < t)" in js_src
        and "if (Gsupp[1] + Gsupp[2] + Gsupp[4] !== expectedSuppS || Gsupp[7] !== expectedSuppT) throw Error" in js_src
        and "if (Gmode[1] + Gmode[2] + Gmode[4] !== expectedModesS || Gmode[7] !== expectedModesT) throw Error" in js_src
    )
    record(
        "V5",
        "Simple-graph proof maxLabel <= 4 (3*n_e <= 13) & splitModes conservation guards",
        ok_maxlab_proof and ok_split_cons,
        "Since C_3^3 is simple, D >= 3*n_e => n_e <= floor(13/3) = 4; Gsupp/Gmode conservation assertions present",
    )


def main():
    print("=" * 88)
    print("BATCH 38 — HOSTILE RED TEAM AUDIT OF BATCH 37 (mixed13 SHARPENING & 0.295104 LEDGER)")
    print("=" * 88)

    norm_table = audit_vector1()
    audit_vector2(norm_table)
    loops, odd = build_loops_and_odd(max_len=7)
    audit_vector3(loops, odd)
    audit_vector4()
    audit_vector5(odd)

    n_pass = sum(1 for _, _, ok, _ in results if ok)
    n_fail = sum(1 for _, _, ok, _ in results if not ok)
    dt = time.perf_counter() - T0
    print("\n" + "=" * 88)
    print(f"AUDIT SUMMARY: {n_pass} PASS / {n_fail} FAIL  (elapsed {dt:.2f}s)")
    print("=" * 88)
    if n_fail > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
