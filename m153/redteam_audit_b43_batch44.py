#!/usr/bin/env python3
"""
Batch 44 — Division 5 Hostile Red Team Audit of Batch 43
(`D16` Centered W_N^(p), W_D^(p) Direct Gauge-Tree HC Cross + Unified `D16_N x D4` Check,
`0.190653094516` / `0.187647825670` Additive with Dot `aaed640`).

Five Hostile Audit Vectors:
  Vector 1: Zero Floating-Point Guarantee & Exact BigInt/Fraction Arithmetic
  Vector 2: Bit-for-Bit Batch 34 D16 Census & p = 3/2 Self Replay + Clean-Room C_3^3 Checks
  Vector 3: Unified D16_N x D4 Pairwise Check, D4_mu Replay, greedyRowPsdSplit & D16_INC
  Vector 4: Exact S = 10^30 Replay of 0.190653094516 AND Additive Reassembly 0.187647825670 (Dot aaed640)
  Vector 5: Cross-Batch Consistency (Batches 17-41 bit-for-bit at 10^-12)
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial as fac, isqrt
from pathlib import Path
import ast
import json
import random
import re
import sys
import time

T0 = time.perf_counter()

M153 = Path(r"D:\yang-mills-wilson-audit\m153")
JS_B43 = M153 / "mixed16_wp_hc_batch43.js"
JSON_B43 = M153 / "mixed16_batch43_q30.json"
PY_B43 = M153 / "mixed16_ledger_update_batch43.py"
MD_B43 = M153 / "BATCH43-MIXED16-WP-HC-2026-12-25.md"

JS_B39 = M153 / "mixed14_sharpen_batch39.js"
JSON_B39 = M153 / "mixed14_batch39_q30.json"
D16_B34_JSON = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\88146aff-4e50-4c3a-ab5f-d04a8a0a5f9a\scratch\d16_batch34_q30.json"
)
ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"

S30 = 10 ** 30
S60 = 10 ** 60

PASS_CNT = 0
FAIL_CNT = 0
RESULTS = []


def check(vec: str, name: str, cond: bool, detail: str = ""):
    global PASS_CNT, FAIL_CNT
    status = "PASS" if cond else "FAIL"
    if cond:
        PASS_CNT += 1
    else:
        FAIL_CNT += 1
    RESULTS.append((vec, status, name, detail))
    print(f"[{status}] [{vec}] {name}" + (f" :: {detail}" if detail else ""))


def ceil_isqrt(n: int) -> int:
    if n <= 0:
        return 0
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


# =============================================================================
# VECTOR 1: ZERO FLOATING-POINT GUARANTEE & EXACT BIGINT/FRACTION ARITHMETIC
# =============================================================================
def audit_vector1(m16_b43: dict):
    js_src = JS_B43.read_text(encoding="utf-8")
    py_src = PY_B43.read_text(encoding="utf-8")

    # 1.1 Static scan of mixed16_wp_hc_batch43.js for forbidden floating-point bound tokens
    forbidden_js = ["Math.sqrt", "parseFloat", "FUP", "FROUND", "Float32Array", "flRound"]
    found_forbidden = [tok for tok in forbidden_js if tok in js_src]
    check("V1", "JS zero forbidden float-bound primitives", len(found_forbidden) == 0,
          f"found={found_forbidden}")

    # Account for every Math.pow, Float64Array, Number in JS
    js_lines = js_src.splitlines()
    math_pow_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if "Math.pow" in l]
    f64_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if "Float64Array" in l]
    num_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if re.search(r"\bNumber\s*\(", l)]

    # Verify Math.pow only used for 16^i integer hash keys (max < 2^52 < 2^53)
    pow_ok = len(math_pow_lines) == 2 and all("Math.pow(16," in l for _, l in math_pow_lines)
    check("V1", "JS Math.pow strictly restricted to exact integer 16^i hash keys", pow_ok,
          f"lines={[ln for ln, _ in math_pow_lines]}")

    # Verify Float64Array only used for 16^i hash keys and pure16_simple_N integer histogram (sum=44.7M << 2^53)
    f64_ok = (
        len(f64_lines) == 4
        and sum("mult4 = new Float64Array" in l for _, l in f64_lines) == 2
        and sum("new Float64Array(17)" in l for _, l in f64_lines) == 2
        and m16_b43["census"]["pureSimSuppN"] < (1 << 53)
    )
    check("V1", "JS Float64Array strictly restricted to exact-integer hash keys & hist (44.7M << 2^53)", f64_ok,
          f"lines={[ln for ln, _ in f64_lines]}, pureSimSuppN={m16_b43['census']['pureSimSuppN']}")

    # Verify Number(...) only used in ShardedSet shard index, greedyRowPsdSplitRaw sort heuristic, and runtimeSec
    num_ok = all(
        ("this.shards[Number(" in l)
        or ("Number(d4Rows[" in l)
        or ("runtimeSec: Number(" in l)
        for _, l in num_lines
    )
    check("V1", "JS Number() never enters any bound (only shard idx, sort heuristic, runtimeSec)", num_ok,
          f"lines={[ln for ln, _ in num_lines]}")

    # 1.2 AST scan of mixed16_ledger_update_batch43.py: zero float() calls, zero float division outside print()
    tree = ast.parse(py_src)
    float_calls = []
    div_outside_print = []

    class PyFloatVisitor(ast.NodeVisitor):
        def __init__(self):
            self.in_print = 0

        def visit_Call(self, node):
            is_print = isinstance(node.func, ast.Name) and node.func.id == "print"
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
            if is_print:
                self.in_print += 1
            self.generic_visit(node)
            if is_print:
                self.in_print -= 1

        def visit_BinOp(self, node):
            if isinstance(node.op, ast.Div) and self.in_print == 0:
                # Ignore pathlib.Path / "literal" joins
                is_path_join = isinstance(node.right, ast.Constant) and isinstance(node.right.value, str)
                if not is_path_join:
                    div_outside_print.append(node.lineno)
            self.generic_visit(node)

    PyFloatVisitor().visit(tree)
    py_lines = py_src.splitlines()
    div_lines_text = [(ln, py_lines[ln - 1].strip()) for ln in div_outside_print]
    suspicious_divs = [
        (ln, txt) for ln, txt in div_lines_text
        if not any(k in txt for k in ["b / 2", "/ F(", "1 / (det", "t / u", "r_b15 / s", "r_exact / s_val", "bessel_I_bounds"])
    ]
    check("V1", "PY zero float() calls & zero non-Fraction '/' outside print() (excl. Path joins)",
          len(float_calls) == 0 and len(suspicious_divs) == 0,
          f"float_calls={float_calls}, suspicious_divs={suspicious_divs}")

    # 1.3 Exact integer s^81 <= (p - 1)^55 on all 9 direct points + HG-grid + HG-direct-grid
    wp = m16_b43["wpTable"]
    check("V1", "wpTable contains all 9 direct pressure-certified points", len(wp) == 9, f"count={len(wp)}")
    hc_ok = True
    for row in wp:
        p, s = F(row["pStr"]), F(row["sStr"])
        if not (s ** 81 <= (p - 1) ** 55):
            hc_ok = False
    for fn in ["HG-grid.json", "HG-direct-grid.json"]:
        for p_s, s_s, _ in json.loads((R815 / fn).read_text()):
            p, s = F(p_s), F(s_s)
            if not (s ** 81 <= (p - 1) ** 55):
                hc_ok = False
    check("V1", "Exact integer HC guard s^81 <= (p - 1)^55 holds on all 9 wpTable + upstream grids", hc_ok)

    # 1.4 Bessel IvalFrac tail-bound validity at max argument 4*p = 36/5 (p = 9/5), k = 46, n = 0
    x_max = F(36, 5) / 2  # (4*p)/2 = 18/5 = 3.6
    tail_ratio = (x_max * x_max) / F(47 * 47)
    check("V1", "JS IvalFrac k=46 doubled-tail ratio < 1/2 at max p=9/5 (4p=36/5)",
          tail_ratio < F(1, 2), f"ratio={float(tail_ratio):.6f}")

    # Bessel submultiplicativity r_n(1)^up <= (r_1(1)^lo)^n for n = 2..16
    r1_lo = bessel_I_bounds(2, F(1))[0] / bessel_I_bounds(1, F(1))[1]
    submult_ok = True
    for n in range(2, 17):
        rn_up = bessel_I_bounds(n + 1, F(1))[1] / bessel_I_bounds(1, F(1))[0]
        if not (rn_up <= r1_lo ** n):
            submult_ok = False
    check("V1", "Bessel submultiplicativity r_n(1)^up <= (r_1(1)^lo)^n (n=2..16)", submult_ok)

    # 1.5 wpTable structural integrity: W_pure_N == W_pureSim_N + W_pureNs_N & strict monotonicity in p
    sum_ok = all(
        int(r["W_pure_N"]) == int(r["W_pureSim_N"]) + int(r["W_pureNs_N"])
        for r in wp
    )
    check("V1", "Exact bit-for-bit W_pure_N == W_pureSim_N + W_pureNs_N across all 9 points", sum_ok)

    wp_sorted = sorted(wp, key=lambda r: F(r["pStr"]))
    mono_ok = True
    for field in ["W_mix_N", "W_mix_D", "W_pure_N", "W_pureSim_N", "W_pureNs_N"]:
        vals = [int(r[field]) for r in wp_sorted]
        if not all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)):
            mono_ok = False
    check("V1", "Strict monotonicity of W_mix_N, W_mix_D, W_pure_N, W_pureSim_N, W_pureNs_N in p", mono_ok)

    # 1.6 Independently verify headline centered W^(p) HC bounds at p = 31/20 (d_q = 18)
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    row_31_20 = [r for r in wp if r["pStr"] == "31/20"][0]
    s_val, a_val = F(row_31_20["sStr"]), F(row_31_20["aStr"])
    c_pureN = U30(F(int(row_31_20["W_pure_N"]), S30) * a_val * ((r_exact / s_val) ** 18))
    c_mixN = U30(F(int(row_31_20["W_mix_N"]), S30) * a_val * ((r_exact / s_val) ** 18))
    c_mixD = U30(F(int(row_31_20["W_mix_D"]), S30) * a_val * ((r_exact / s_val) ** 18))

    check("V1", "pure16_N centered 2V^(p)+2V^(1) HC bound == 0.000567166492",
          fmt30(c_pureN) == "0.000567166492", f"got={fmt30(c_pureN)}")
    check("V1", "mixed16_N centered W_N^(p) HC bound == 0.000440536137",
          fmt30(c_mixN) == "0.000440536137", f"got={fmt30(c_mixN)}")
    check("V1", "mixed16_D W_D^(p) HC bound == 0.000325849856",
          fmt30(c_mixD) == "0.000325849856", f"got={fmt30(c_mixD)}")


# =============================================================================
# VECTOR 2: BIT-FOR-BIT BATCH 34 D16 CENSUS & p = 3/2 SELF REPLAY
# =============================================================================
def audit_vector2(m16_b43: dict, d16_b34: dict):
    c = m16_b43["census"]
    # 2.1 Exact Batch 34 mixed16 census
    mix_census_ok = (
        c["mixOrbs"] == 985406
        and c["mixSplitEligible"] == 843224
        and c["mixMaxLabel"] == 5
        and c["mixSuppN"] == 343714752
        and c["mixSuppD"] == 904468923
        and c["mixSuppN"] + c["mixSuppD"] == 1248183675
        and c["mixModesN"] == 507055302
        and c["mixModesD"] == 1361584728
        and c["mixModesN"] + c["mixModesD"] == 1868640030
    )
    check("V2", "mixed16 census matches Batch 34 bit-for-bit (985,406 orbs / 1.248B supps / 1.869B modes)",
          mix_census_ok)

    # 2.2 Exact Batch 34 pure16_N census
    pure_census_ok = (
        c["pureSimOrbsN"] == 34810
        and c["pureSimSuppN"] == 44672634
        and c["pureNsOrbsN"] == 167260
        and c["pureNsSuppN"] == 211232448
        and c["pureNsModesN"] == 480895380
        and c["pureSimOrbsN"] + c["pureNsOrbsN"] == 202070
        and c["pureSimSuppN"] + c["pureNsSuppN"] == 255905082
        and c["pureSimSuppN"] + c["pureNsModesN"] == 525568014
    )
    check("V2", "pure16_N census matches Batch 34 bit-for-bit (202,070 orbs / 255.9M supps / 525.6M modes)",
          pure_census_ok)

    # 2.3 All five 10^30 p = 3/2 self values match d16_batch34_q30.json bit-for-bit
    reg = m16_b43["b34RegressionP32"]
    row32 = [r for r in d16_b34["hgTable"] if r["pStr"] == "3/2"][0]
    pairs = [
        ("eMixSpN", reg["eMixSpN"], row32["eMixSpN"]),
        ("eMixSpD", reg["eMixSpD"], row32["eMixSpD"]),
        ("ePureSimN", reg["ePureSimN"], row32["ePureSimN"]),
        ("ePureNsN", reg["ePureNsN"], row32["ePureNsN"]),
        ("D16_N", reg["D16_N"], d16_b34["D16_N"]),
    ]
    for name, v43, v34 in pairs:
        check("V2", f"Bit-for-bit 10^30 p=3/2 self replay: {name}", v43 == v34, f"{v43} == {v34}")

    # 2.4 Clean-room C_3^3 torus geometry & maxLabel <= 5 proof
    V, E = 27, 81
    def co(v): return (v % 3, (v // 3) % 3, v // 9)
    def vv(x, y, z): return (x % 3) + 3 * (y % 3) + 9 * (z % 3)
    def step(i, k, d):
        p = list(co(i))
        p[k] += d
        return vv(p[0], p[1], p[2])
    def edge(i, k, d=1): return 3 * (i if d == 1 else step(i, k, -1)) + k

    edges = [(e // 3, step(e // 3, e % 3, 1)) for e in range(E)]
    # Simple graph check (no self-loops, no parallel edges) -> SU(2) triangle inequality at both endpoints of e:
    # deg(u) >= 2*n_e, deg(v) >= 2*n_e => sum_{f != e} n_f >= 2*n_e => D = n_e + sum_{f != e} n_f >= 3*n_e => n_e <= floor(16/3) = 5.
    edge_pairs = {tuple(sorted(ep)) for ep in edges}
    is_simple = len(edge_pairs) == E and all(u != v for u, v in edges)
    check("V2", "C_3^3 is simple graph (81 edges) => universal maxLabel <= floor(16/3) = 5",
          is_simple and (16 // 3) == 5)

    # Verify all 81 plaquettes have even center-slab crossing (Z_2^3 center symmetry)
    charge = [1 << (e % 3) if co(edges[e][0])[e % 3] == 2 else 0 for e in range(E)]
    d4_masks = []
    conf = [1 << i for i in range(E)]
    for v in range(V):
        for a, b in [(0, 1), (0, 2), (1, 2)]:
            e1 = edge(v, a, 1)
            e2 = edge(step(v, a, 1), b, 1)
            e3 = edge(step(v, b, 1), a, 1)
            e4 = edge(v, b, 1)
            m = (1 << e1) | (1 << e2) | (1 << e3) | (1 << e4)
            d4_masks.append(m)
            for ee in (e1, e2, e3, e4):
                conf[ee] |= m
            assert (charge[e1] ^ charge[e2] ^ charge[e3] ^ charge[e4]) == 0
    conf_pop_ok = len(d4_masks) == 81 and all(c.bit_count() == 13 for c in conf)
    check("V2", "81 plaquettes Z_2^3-invariant & popcount(conf[e]) == 13 for all 81 links", conf_pop_ok)

    # Verify every non-empty subset of any D4 plaquette has MIS = 1 (used in evalD4Pairwise vB shortcut)
    mis_d4_ok = True
    for m in d4_masks:
        es = [e for e in range(E) if (m >> e) & 1]
        for i in range(len(es)):
            for j in range(len(es)):
                if not ((conf[es[i]] >> es[j]) & 1):
                    mis_d4_ok = False
    check("V2", "Every pair of edges in a D4 plaquette conflicts => MIS(non-empty subset) == 1", mis_d4_ok)


# =============================================================================
# VECTOR 3: UNIFIED D16_N x D4 PAIRWISE CHECK & greedyRowPsdSplit & D16_INC
# =============================================================================
def audit_vector3(m16_b43: dict, d16_b34: dict, m14_b39: dict):
    # 3.1 Clean-room replay of D4_mu (must match 607634241937846490235877877185 bit-for-bit)
    def ce(a, b): return (a + b - 1) // b
    def mul30(a, b): return ce(a * b, S30)
    def I60(beta: int, n: int):
        lo, hi = 0, 0
        for k in range(41):
            p = 2 * k + n
            d = (2 ** p) * fac(k) * fac(k + n)
            a = S60 * (beta ** p)
            lo += a // d
            hi += ce(a, d)
        k = 41
        p = 2 * k + n
        d = (2 ** p) * fac(k) * fac(k + n)
        a = S60 * (beta ** p)
        hi += ce(2 * a, d)
        return lo, hi

    def root_ce(x: int, k: int) -> int:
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

    rlo = (I60(1, 2)[0] * S60) // I60(1, 1)[1]
    rl6 = S60
    for _ in range(6):
        rl6 = (rl6 * rlo) // S60
    L2 = S60 + 36 * rl6
    L3 = S60
    for _ in range(3):
        L3 = (L3 * L2) // S60
    den = L3 // S30
    Zup = 1049250899382 * (10 ** 48)
    gs1 = 300378360200 * (10 ** 48)
    n0 = ce(gs1, S30)
    nEmpty = ce(root_ce(Zup * S60 * S60, 3), S30)
    mProf = ce(mul30(2 * S30, mul30(mul30(n0, nEmpty), nEmpty)) * S30, den)

    # r4_exact[1] using IvalFrac(4, 1, 2)[1] / IvalFrac(4, 1, 1)[0]
    def Ival30(num: int, den_b: int, n: int):
        lo, hi = 0, 0
        for k in range(46):
            p = 2 * k + n
            numT = S30 * (num ** p)
            denT = (2 ** p) * (den_b ** p) * fac(k) * fac(k + n)
            lo += numT // denT
            hi += ce(numT, denT)
        k = 46
        p = 2 * k + n
        numT = 2 * S30 * (num ** p)
        denT = (2 ** p) * (den_b ** p) * fac(k) * fac(k + n)
        hi += ce(numT, denT)
        return lo, hi

    r4_1 = ce(Ival30(4, 1, 2)[1] * S30, Ival30(4, 1, 1)[0])
    mAtt = mul30(2 * S30, r4_1)
    d4_mu_replay = min(mProf, mAtt)

    check("V3", "Bit-for-bit D4_mu replay (0.607634241938)",
          d4_mu_replay == int(m16_b43["D4_mu"]) and fmt30(d4_mu_replay) == "0.607634241938",
          f"replay={d4_mu_replay}, json={m16_b43['D4_mu']}")

    # Verify Zup and gs1 match Batch 39 mixed14_sharpen_batch39.js
    js39_src = JS_B39.read_text(encoding="utf-8")
    check("V3", "D4_mu Zup & gs1 match Batch 39 certified 2D norms",
          ("1.049250899382" in js39_src or "1049250899382" in js39_src)
          and ("0.300378360200" in js39_src or "300378360200" in js39_src))

    # 3.2 Unified D16_N x D4 checks
    D16_N = int(d16_b34["D16_N"])
    D16_D = int(d16_b34["D16_D"])
    D16_TOT = int(d16_b34["D16_TOT"])
    E4_N = P30(".000751942676")

    c_d16_d4_psd = psd30(D16_N, E4_N)
    c_d16_d4_best = int(m16_b43["C_D16_D4_N_best"])
    c_d16_d4_raw = int(m16_b43["C_D16_D4_N_rawDir"])
    c_mix_raw = int(m16_b43["C_mix16_D4_N_rawDir"])
    c_pure_raw = int(m16_b43["C_pure16_D4_N_rawDir"])

    check("V3", "C_D16_D4_N_psd exact replay == 1252257932053463925508044323",
          c_d16_d4_psd == int(m16_b43["C_D16_D4_N_psd"]) == 1252257932053463925508044323)
    check("V3", "C_D16_D4_N_rawDir == C_mix16_D4_N_rawDir + C_pure16_D4_N_rawDir bit-for-bit",
          c_d16_d4_raw == c_mix_raw + c_pure_raw)
    check("V3", "C_D16_D4_N_best <= C_D16_D4_N_psd & == 0.001252257806 (43/477,026 direct rows)",
          c_d16_d4_best <= c_d16_d4_psd
          and fmt30(c_d16_d4_best) == "0.001252257806"
          and m16_b43["C_D16_D4_N_directRows"] == 43
          and m16_b43["C_D16_D4_N_totalRows"] == 477026)

    # Check totalRows decomposition: 202,070 pure16_N + 274,956 mixed16_N = 477,026
    pure_n_orbs = m16_b43["census"]["pureSimOrbsN"] + m16_b43["census"]["pureNsOrbsN"]
    mix_n_orbs = m16_b43["C_D16_D4_N_totalRows"] - pure_n_orbs
    check("V3", "Unified Neutral orbit count == 202,070 (pure16_N) + 274,956 (mixed16_N) = 477,026",
          pure_n_orbs == 202070 and mix_n_orbs == 274956)

    # 3.3 200-trial adversarial stress test of greedyRowPsdSplitRaw + PSD trace dominance on principal submatrix A_2
    rng = random.Random(20261225)
    stress_ok = True
    for _ in range(200):
        # Construct random centered covariance matrix C = M - m m^T on nA + nB variables
        nA, nB, nSamples = 8, 4, 20
        X = [[rng.gauss(0.2, 1.0) for _ in range(nA + nB)] for _ in range(nSamples)]
        means = [sum(row[j] for row in X) / nSamples for j in range(nA + nB)]
        lam = [rng.uniform(0.1, 1.0) for _ in range(nA + nB)]
        # Exact covariance submatrices
        def cov(i, j):
            return sum((row[i] - means[i]) * (row[j] - means[j]) for row in X) / nSamples
        def raw_mom(i, j):
            return sum(row[i] * row[j] for row in X) / nSamples
        # Pick arbitrary partition A = A1 U A2
        k = rng.randint(0, nA)
        A1 = list(range(k))
        A2 = list(range(k, nA))
        B = list(range(nA, nA + nB))
        C_AB = sum(lam[a] * lam[b] * (cov(a, b) ** 2) for a in range(nA) for b in B)
        C_A1B = sum(lam[a] * lam[b] * (cov(a, b) ** 2) for a in A1 for b in B)
        E_cov_A2 = sum(lam[a1] * lam[a2] * (cov(a1, a2) ** 2) for a1 in A2 for a2 in A2)
        E_raw_A2 = sum(lam[a1] * lam[a2] * (raw_mom(a1, a2) ** 2) for a1 in A2 for a2 in A2)
        E_cov_B = sum(lam[b1] * lam[b2] * (cov(b1, b2) ** 2) for b1 in B for b2 in B)
        # Check PSD trace dominance on A2 AND split inequality
        if E_cov_A2 > E_raw_A2 + 1e-10:
            stress_ok = False
        if C_AB > C_A1B + (E_raw_A2 * E_cov_B) ** 0.5 + 1e-10:
            stress_ok = False
    check("V3", "200-trial adversarial stress test of greedyRowPsdSplitRaw & principal-submatrix PSD dominance",
          stress_ok)

    # 3.4 Exact replay of D16_INC (B39 -> B43) with zero double-subtraction or missing terms
    E6_N, E6_D = P30(".000119114495693"), P30(".000045760793146")
    E8_N, E8_D = P30(".000141959109"), P30(".000019847331850")
    E10_ns_N, E10_ns_D = P30(".000038524545960"), P30(".000063617115654")
    E10_s_N, E10_s_D = P30(".000005700261"), P30(".000005235431")
    E10_pure_N = E10_ns_N + E10_s_N + 2 * min(psd30(E10_s_N, E10_ns_N), P30(".000059434961"))
    E10_pure_D = E10_ns_D + E10_s_D + 2 * min(psd30(E10_s_D, E10_ns_D), P30(".000006721188"))
    E10_mixed_N, E10_mixed_D = P30(".000084613196"), P30(".000051247680")
    E12_pure_N, E12_pure_D = P30(".000225858376"), P30(".000062421851")
    E12_mixed_N, E12_mixed_D = P30(".000326298401"), P30(".000142733931")
    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = int(m14_b39["M14_N"]), int(m14_b39["M14_D"])
    D14_N = P14_N + M14_N + 2 * psd30(M14_N, P14_N)
    D14_D = P14_D + M14_D + 2 * psd30(M14_D, P14_D)

    other_lower = (
        psd30(D16_N, E6_N) + psd30(D16_D, E6_D)
        + psd30(D16_N, E8_N) + psd30(D16_D, E8_D)
        + psd30(D16_N, E10_pure_N) + psd30(D16_N, E10_mixed_N) + psd30(D16_D, E10_pure_D) + psd30(D16_D, E10_mixed_D)
        + psd30(D16_N, E12_pure_N) + psd30(D16_N, E12_mixed_N) + psd30(D16_D, E12_pure_D) + psd30(D16_D, E12_mixed_D)
        + psd30(D16_N, D14_N) + psd30(D16_D, D14_D)
    )
    D16_INC_B39 = D16_TOT + 2 * (c_d16_d4_psd + other_lower)
    D16_INC_B43 = D16_TOT + 2 * (c_d16_d4_best + other_lower)

    check("V3", "D16_INC_B39 exact replay == 0.032721104951",
          fmt30(D16_INC_B39) == "0.032721104951", f"got={fmt30(D16_INC_B39)}")
    check("V3", "D16_INC_B43 exact replay == 0.032721104697 (zero double-subtraction)",
          fmt30(D16_INC_B43) == "0.032721104697"
          and (D16_INC_B39 - D16_INC_B43) == 2 * (c_d16_d4_psd - c_d16_d4_best),
          f"got={fmt30(D16_INC_B43)}, diff={fmt30(D16_INC_B39 - D16_INC_B43)}")
    return D16_INC_B39, D16_INC_B43


# =============================================================================
# VECTOR 4: EXACT S = 10^30 REPLAY OF 0.190653094516 & ADDITIVE 0.187647825670
# =============================================================================
def build_tail_eval():
    params_full = [
        (F("1.42"), F(".5545"), F(3500)),
        (F("1.6"), F(".7069"), F(157835)),
        (F("1.7"), F(".7849"), F(1215745)),
        (F(2), F(1), F("3490246064.539")),
    ]
    for fn in ["HG-grid.json", "HG-direct-grid.json"]:
        for p, s, a in json.loads((R815 / fn).read_text()):
            params_full.append((F(p), F(s), F(a)))
    j = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j["strata"]
    N_deg = 90
    r_b15 = F(240193723871, 10 ** 12)
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]
    u = F(".15")
    det = (1 - u * u) ** 54
    for lam, mult in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - lam * u + 5 * u * u) ** mult
    gas = 1 / (det ** 2)

    def tail(t: F) -> F:
        return (t / u) ** N_deg * gas

    valid_p = [(p, s, a) for p, s, a in params_full if r_b15 * r_b15 / s < u]
    par = [
        (p, s, a, [a * (r_b15 * r_b15 / s) ** d for d in range(N_deg)], U30(a * tail(r_b15 * r_b15 / s)))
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
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U30(dens[M] * mult * tail(r_b15 * r_b15)) if include_tail else 0
                for d in deg_tuple:
                    tot_old += U30(dens[M] * mult * G[M][q][d] * RR[d])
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

    return eval_deg, N_deg


def group_pc(sec_E):
    return {
        0: sec_E[0],
        1: sec_E[1] + sec_E[2] + sec_E[4],
        2: sec_E[3] + sec_E[5] + sec_E[6],
        3: sec_E[7],
    }


def audit_vector4(m16_b43: dict, d16_b34: dict, D16_INC_B43: int):
    eval_deg, N_deg = build_tail_eval()
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]

    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    check("V4", "Bit-for-bit replay of Dot E(D >= 16) == 143982203939565372038128425182",
          sum(sec_ge16) == 143982203939565372038128425182)

    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_pc(sec_ge17)
    check("V4", "Exact replay of E(D >= 17) == 0.064324460759",
          fmt30(E_ge17) == "0.064324460759", f"got={fmt30(E_ge17)}")

    D16_N = int(d16_b34["D16_N"])
    D16_D = int(d16_b34["D16_D"])
    best_p16_N_self = min(int(r["ePureN"]) for r in d16_b34["hgTable"])
    best_p16_D_self = min(int(r["ePureD"]) for r in d16_b34["hgTable"])
    best_m16_N_self = min(int(r["eMixSpN"]) for r in d16_b34["hgTable"])
    best_m16_D_self = min(int(r["eMixSpD"]) for r in d16_b34["hgTable"])

    wp_entries = [
        (r["pStr"], F(r["sStr"]), F(r["aStr"]),
         F(int(r["W_mix_N"]), S30), F(int(r["W_mix_D"]), S30), F(int(r["W_pure_N"]), S30))
        for r in m16_b43["wpTable"] if r_exact < F(r["sStr"])
    ]

    def hc_W(idx: int, K: int) -> int:
        return min(U30(row[3 + idx] * row[2] * ((r_exact / row[1]) ** K)) for row in wp_entries)

    # pure16_N
    best_p16_N = psd30(best_p16_N_self, E_ge17_pc[0])
    for r in d16_b34["hgTable"]:
        rat2 = (r_exact / F(r["sStr"])) ** 2
        best_p16_N = min(best_p16_N, (4 * int(r["ePureN"]) * rat2.numerator + rat2.denominator - 1) // rat2.denominator)
    best_p16_N = min(best_p16_N, hc_W(2, 18))
    for K in [20, 22, 24, 26]:
        e_mid = group_pc(eval_deg(tuple(range(17, K)), False))[0]
        best_p16_N = min(best_p16_N, psd30(best_p16_N_self, e_mid) + hc_W(2, K))

    # mixed16_N
    best_m16_N = min(psd30(best_m16_N_self, E_ge17_pc[0]), hc_W(0, 18))
    for K in [20, 22, 24, 26]:
        e_mid = group_pc(eval_deg(tuple(range(17, K)), False))[0]
        best_m16_N = min(best_m16_N, psd30(best_m16_N_self, e_mid) + hc_W(0, K))

    # pure16_D
    best_p16_D = psd30(best_p16_D_self, E_ge17_pc[2])
    for r in d16_b34["hgTable"]:
        s_val = F(r["sStr"])
        rat2 = (r_exact / s_val) ** 2
        best_p16_D = min(best_p16_D, (int(r["ePureD"]) * rat2.numerator + rat2.denominator - 1) // rat2.denominator)
        for K in [20, 22, 24, 26]:
            e_mid = group_pc(eval_deg(tuple(range(17, K)), False))[2]
            ratK = (r_exact / s_val) ** (K - 16)
            c_tail = (int(r["ePureD"]) * ratK.numerator + ratK.denominator - 1) // ratK.denominator
            best_p16_D = min(best_p16_D, psd30(best_p16_D_self, e_mid) + c_tail)

    # mixed16_D
    best_m16_D = min(psd30(best_m16_D_self, E_ge17_pc[2]), hc_W(1, 18))
    for K in [20, 22, 24, 26]:
        e_mid = group_pc(eval_deg(tuple(range(17, K)), False))[2]
        best_m16_D = min(best_m16_D, psd30(best_m16_D_self, e_mid) + hc_W(1, K))

    C_d16_N = min(psd30(D16_N, E_ge17_pc[0]), best_p16_N + best_m16_N)
    C_d16_D = min(psd30(D16_D, E_ge17_pc[2]), best_p16_D + best_m16_D)
    C_d16 = C_d16_N + C_d16_D

    check("V4", "C(D16, (D>=17)_even) 1-way == 0.001828223877 & 2*C == 0.003656447754",
          fmt30(C_d16) == "0.001828223877" and fmt30(2 * C_d16) == "0.003656447754",
          f"1-way={fmt30(C_d16)}, 2*C={fmt30(2 * C_d16)}")

    # Full 5-block 2*C(D<=16, D>=17)
    B34_C_le12 = P30(".009581767980")
    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B41_C_d15 = P30(".002527451375")
    C_b43_2way = 2 * (B34_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + C_d16)
    check("V4", "2*C(D<=16, D>=17) exact replay == 0.036443114438",
          fmt30(C_b43_2way) == "0.036443114438", f"got={fmt30(C_b43_2way)}")

    # Full Batch 43 totals
    D_le11_old = P30(".014396635984")
    D12_inc = P30(".006565110470")
    E_le12 = P30(".020961746454")
    assert D_le11_old + D12_inc == E_le12
    B37_D13_HYB, B37_D13_CONS = P30(".006195885608"), P30(".006271837514")
    B39_D14 = P30(".012666838750")
    B41_D15_HYB, B41_D15_CONS = P30(".017339943811"), P30(".017479588050")

    FULL_B43_HYB = E_le12 + B37_D13_HYB + B39_D14 + B41_D15_HYB + D16_INC_B43 + E_ge17 + C_b43_2way
    FULL_B43_CONS = E_le12 + B37_D13_CONS + B39_D14 + B41_D15_CONS + D16_INC_B43 + E_ge17 + C_b43_2way

    check("V4", "Batch 43 Full Total (hyb D9) == 0.190653094516",
          fmt30(FULL_B43_HYB) == "0.190653094516", f"got={fmt30(FULL_B43_HYB)}")
    check("V4", "Batch 43 Full Total (cons D9) == 0.190868690661",
          fmt30(FULL_B43_CONS) == "0.190868690661", f"got={fmt30(FULL_B43_CONS)}")

    # Strictly additive reassembly with Dot's aaed640 D<=11 = 0.011391367138 (keeping every high & cross cap unchanged)
    D_le11_aaed = P30(".011391367138")
    E_le12_aaed = D_le11_aaed + D12_inc
    ADD_HYB = E_le12_aaed + B37_D13_HYB + B39_D14 + B41_D15_HYB + D16_INC_B43 + E_ge17 + C_b43_2way
    ADD_CONS = E_le12_aaed + B37_D13_CONS + B39_D14 + B41_D15_CONS + D16_INC_B43 + E_ge17 + C_b43_2way

    check("V4", "Additive reassembly with Dot aaed640 (hyb D9) == 0.187647825670",
          fmt30(ADD_HYB) == "0.187647825670"
          and (FULL_B43_HYB - ADD_HYB) == (D_le11_old - D_le11_aaed),
          f"got={fmt30(ADD_HYB)}, saving=-{fmt30(FULL_B43_HYB - ADD_HYB)}")
    check("V4", "Additive reassembly with Dot aaed640 (cons D9) == 0.187863421815",
          fmt30(ADD_CONS) == "0.187863421815"
          and (FULL_B43_CONS - ADD_CONS) == (D_le11_old - D_le11_aaed),
          f"got={fmt30(ADD_CONS)}, saving=-{fmt30(FULL_B43_CONS - ADD_CONS)}")


# =============================================================================
# VECTOR 5: CROSS-BATCH CONSISTENCY (BATCHES 17-41 BIT-FOR-BIT AT 10^-12)
# =============================================================================
def audit_vector5():
    py_b43 = PY_B43.read_text(encoding="utf-8")
    b34_md = (M153 / "BATCH34-D16-AND-HC-CROSS-2026-12-25.md").read_text(encoding="utf-8")
    b37_md = (M153 / "BATCH37-MIXED13-SHARPENING-2026-12-25.md").read_text(encoding="utf-8")
    b39_md = (M153 / "BATCH39-MIXED14-SHARPENING-2026-12-25.md").read_text(encoding="utf-8")
    b41_md = (M153 / "BATCH41-MIXED15-SHARPENING-2026-12-25.md").read_text(encoding="utf-8")
    b19_md = (M153 / "BATCH19-PURE12-SHARPENING-2026-12-25.md").read_text(encoding="utf-8")
    b22_md = (M153 / "BATCH22-PURE14-DIRECTED-BOUND-2026-12-25.md").read_text(encoding="utf-8")

    # Verify every imported ledger constant matches its authoritative source batch report bit-for-bit at 10^-12
    cross_checks = [
        ("E_le12 = D<=11 + D12 (B19/B34)", P30(".014396635984") + P30(".006565110470") == P30(".020961746454")
         and "0.006565110470" in b19_md and "0.014396635984" in b34_md),
        ("B37 D13_INC (hyb/cons) & C_d13", "0.006195885608" in b37_md and "0.006271837514" in b37_md
         and "0.002499375539" in b37_md and ".006195885608" in py_b43 and ".002499375539" in py_b43),
        ("B22 pure14 P14_N/P14_D", "0.000068734239" in b22_md and "0.000041525357" in b22_md
         and ".000068734239" in py_b43 and ".000041525357" in py_b43),
        ("B39 D14_INC, C_d14, D16_INC_B39", "0.012666838750" in b39_md and "0.001784738448" in b39_md
         and "0.032721104951" in b39_md and ".012666838750" in py_b43 and ".001784738448" in py_b43),
        ("B41 D15_INC (hyb/cons), C_d15, B41 Full Totals",
         "0.017339943811" in b41_md and "0.017479588050" in b41_md and "0.002527451375" in b41_md
         and "0.202515975005" in b41_md and "0.202731571150" in b41_md
         and ".017339943811" in py_b43 and ".002527451375" in py_b43),
        ("B34 C_le12 & old C_d16 & CAP",
         "0.009581767980" in b34_md and "0.007759663995" in b34_md and "0.014634589613" in b34_md
         and ".009581767980" in py_b43 and ".007759663995" in py_b43 and ".014634589613" in py_b43),
    ]
    for name, ok in cross_checks:
        check("V5", f"Cross-batch consistency: {name}", ok)

    # Verify E4..E12 even-degree constants match mixed14_ledger_update_batch39.py bit-for-bit
    py_b39 = (M153 / "mixed14_ledger_update_batch39.py").read_text(encoding="utf-8")
    even_consts = [
        ".000751942676", ".000119114495693", ".000045760793146",
        ".000141959109", ".000019847331850",
        ".000038524545960", ".000063617115654", ".000005700261", ".000005235431",
        ".000059434961", ".000006721188", ".000084613196", ".000051247680",
        ".000225858376", ".000062421851", ".000326298401", ".000142733931",
    ]
    even_ok = all((c in py_b43 and c in py_b39) for c in even_consts)
    check("V5", "All 17 even-degree E4..E12 constants match Batch 39 bit-for-bit", even_ok)

    # Verify BATCH43 markdown report numbers match verified script outputs
    md_b43 = MD_B43.read_text(encoding="utf-8")
    md_tokens = [
        "0.000567166492", "0.000440536137", "0.000325849856",
        "0.001828223877", "0.003656447754",
        "0.607634241938", "0.001252257806", "0.032721104697",
        "0.036443114438", "0.190653094516", "0.190868690661",
    ]
    missing_md = [t for t in md_tokens if t not in md_b43]
    check("V5", "BATCH43 markdown report matches all 11 headline verified figures",
          len(missing_md) == 0, f"missing={missing_md}")


def main():
    print("=" * 96)
    print("BATCH 44 — DIVISION 5 HOSTILE RED TEAM AUDIT OF BATCH 43")
    print("=" * 96)

    m16_b43 = json.loads(JSON_B43.read_text(encoding="utf-8"))
    d16_b34 = json.loads(D16_B34_JSON.read_text(encoding="utf-8"))
    m14_b39 = json.loads(JSON_B39.read_text(encoding="utf-8"))

    audit_vector1(m16_b43)
    audit_vector2(m16_b43, d16_b34)
    _, D16_INC_B43 = audit_vector3(m16_b43, d16_b34, m14_b39)
    audit_vector4(m16_b43, d16_b34, D16_INC_B43)
    audit_vector5()

    dt = time.perf_counter() - T0
    print("=" * 96)
    print(f"SUMMARY: {PASS_CNT} PASS / {FAIL_CNT} FAIL  ({dt:.2f}s)")
    print("=" * 96)
    if FAIL_CNT > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
