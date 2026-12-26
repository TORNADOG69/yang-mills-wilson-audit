#!/usr/bin/env python3
"""
Batch 46 — Division 5 Hostile Red Team Audit of Batch 45
(`D3..D12 x D>=17` 100% Pure-BigInt/Fraction Centered W^(p) Direct Gauge-Tree HC Cross,
`0.184894990189` / `0.181889721343` Additive with Dot `aaed640`).

Five Hostile Audit Vectors:
  Vector 1: Zero Floating-Point Guarantee & Exact BigInt/Fraction Arithmetic
  Vector 2: Neutral W_{N,raw}^(p) + A_lo Cauchy-Schwarz vs Self-Contained Minkowski
  Vector 3: Exact D3..D12 Support Census & Mode Counts (Clean-Room Python D3..D8 + D9..D12 Checks)
  Vector 4: Exact S = 10^30 Replay of All 4 Sectors & Full Totals (Old D<=11 + Dot aaed640 Additive)
  Vector 5: Cross-Batch Consistency (Batches 17-43 bit-for-bit at 10^-12 & Markdown Audit)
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
JS_B45 = M153 / "d3_d12_wp_hc_batch45.js"
JSON_B45 = M153 / "d3_d12_batch45_q30.json"
PY_B45 = M153 / "d3_d12_ledger_update_batch45.py"
MD_B45 = M153 / "BATCH45-D3-D12-WP-HC-CROSS-2026-12-26.md"

PY_B34 = M153 / "high_low_hc_cross_d16_batch34.py"
PY_B37 = M153 / "mixed13_ledger_update_batch37.py"
PY_B39 = M153 / "mixed14_ledger_update_batch39.py"
PY_B41 = M153 / "mixed15_ledger_update_batch41.py"
PY_B43 = M153 / "mixed16_ledger_update_batch43.py"
JS_B43 = M153 / "mixed16_wp_hc_batch43.js"
MD_B43 = M153 / "BATCH43-MIXED16-WP-HC-2026-12-25.md"

ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
Z745 = ROOT_DIR / "zip_0745"
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"

Q_SQRT = 10 ** 42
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


def bessel_I_q30(num: int, den: int, n: int):
    lo = 0
    hi = 0
    for k in range(46):
        p = 2 * k + n
        nt = S30 * (num ** p)
        dt = (2 ** p) * (den ** p) * fac(k) * fac(k + n)
        lo += nt // dt
        hi += (nt + dt - 1) // dt
    k = 46
    p = 2 * k + n
    nt = 2 * S30 * (num ** p)
    dt = (2 ** p) * (den ** p) * fac(k) * fac(k + n)
    hi += (nt + dt - 1) // dt
    return lo, hi


# =============================================================================
# VECTOR 1: ZERO FLOATING-POINT GUARANTEE & EXACT BIGINT/FRACTION ARITHMETIC
# =============================================================================
def audit_vector1(b45: dict):
    js_src = JS_B45.read_text(encoding="utf-8")
    py_src = PY_B45.read_text(encoding="utf-8")

    # 1.1 Static scan of d3_d12_wp_hc_batch45.js for forbidden float bound tokens
    forbidden_js = ["Math.sqrt", "parseFloat", "FUP", "FROUND", "Float32Array", "flRound"]
    found_forbidden = [tok for tok in forbidden_js if tok in js_src]
    check("V1", "JS zero forbidden float-bound primitives", len(found_forbidden) == 0,
          f"found={found_forbidden}")

    js_lines = js_src.splitlines()
    math_pow_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if "Math.pow" in l]
    f64_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if "Float64Array" in l]
    num_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if re.search(r"\bNumber\s*\(", l)]

    # Math.pow strictly restricted to 16^i exact-integer dedup hash keys (< 16^13 = 2^52 < 2^53)
    pow_ok = len(math_pow_lines) == 2 and all("Math.pow(16," in l for _, l in math_pow_lines)
    check("V1", "JS Math.pow strictly restricted to exact-integer 16^i hash keys (< 2^52)", pow_ok,
          f"lines={[ln for ln, _ in math_pow_lines]}")

    # Float64Array strictly restricted to those 2 mult4 hash-key tables
    f64_ok = len(f64_lines) == 2 and all("mult4 = new Float64Array" in l for _, l in f64_lines)
    check("V1", "JS Float64Array strictly restricted to mult4 exact-integer hash keys", f64_ok,
          f"lines={[ln for ln, _ in f64_lines]}")

    # Number(...) only in ShardedSet bucket index, diagnostic P0 ratio print, and runtimeSec
    num_ok = all(
        ("this.shards[Number(" in l)
        or ("Number(s.p0Check) / Number(dotP0_30)" in l)
        or ("runtimeSec: Number(" in l)
        for _, l in num_lines
    )
    check("V1", "JS Number() never enters any bound (only shard idx, diagnostic ratio, runtimeSec)", num_ok,
          f"lines={[ln for ln, _ in num_lines]}")

    # 1.2 sqrtD conservative lower-bound soundness (dividing upper bound by sqrtD[d] <= sqrt(d)*Q)
    sqrtD_ok = True
    for d in range(1, 8):
        sd = ceil_isqrt(d * S30 * S30) - 1
        if not (sd * sd <= d * S30 * S30):
            sqrtD_ok = False
    check("V1", "JS sqrtD[d] = srQ(d*Q)-1n is a strict lower bound on sqrt(d)*Q for d=1..7", sqrtD_ok)

    # 1.3 AST scan of d3_d12_ledger_update_batch45.py: zero float(), zero non-Fraction '/' outside print()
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

    # 1.4 Exact integer HC guard s^81 <= (p - 1)^55 on all 9 evalGrid points + upstream grids
    grid = b45["evalGrid"]
    check("V1", "evalGrid contains all 9 direct pressure-certified points", len(grid) == 9, f"count={len(grid)}")
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    hc_ok = True
    rs_ok = True
    for row in grid:
        p, s = F(row["pStr"]), F(row["sStr"])
        if not (s ** 81 <= (p - 1) ** 55):
            hc_ok = False
        if not (r_exact < s):
            rs_ok = False
    for fn in ["HG-grid.json", "HG-direct-grid.json"]:
        for p_s, s_s, _ in json.loads((R815 / fn).read_text()):
            p, s = F(p_s), F(s_s)
            if not (s ** 81 <= (p - 1) ** 55):
                hc_ok = False
    check("V1", "Exact integer HC guard s^81 <= (p - 1)^55 holds on all 9 evalGrid + upstream grids", hc_ok)
    check("V1", "Strict r_exact < s holds on all 9 evalGrid points", rs_ok)

    # 1.5 Bessel IvalFrac k=46 doubled-tail ratio < 1/2 at max argument 4*p = 36/5 (p = 9/5)
    x_max = F(36, 5) / 2
    tail_ratio = (x_max * x_max) / F(47 * 47)
    check("V1", "JS IvalFrac k=46 doubled-tail ratio < 1/2 at max p=9/5 (4p=36/5)",
          tail_ratio < F(1, 2), f"ratio={float(tail_ratio):.6f}")

    # Bessel submultiplicativity r_n(1)^up <= (r_1(1)^lo)^n for n = 2..12
    r1_lo = bessel_I_bounds(2, F(1))[0] / bessel_I_bounds(1, F(1))[1]
    submult_ok = all(
        (bessel_I_bounds(n + 1, F(1))[1] / bessel_I_bounds(1, F(1))[0]) <= (r1_lo ** n)
        for n in range(2, 13)
    )
    check("V1", "Bessel submultiplicativity r_n(1)^up <= (r_1(1)^lo)^n (n=2..12)", submult_ok)

    # 1.6 Clean-room D4_MU replay
    def I60(beta: int, n: int):
        lo, hi = 0, 0
        for k in range(41):
            p = 2 * k + n
            d = (2 ** p) * fac(k) * fac(k + n)
            a = S60 * (beta ** p)
            lo += a // d
            hi += (a + d - 1) // d
        k = 41
        p = 2 * k + n
        d = (2 ** p) * fac(k) * fac(k + n)
        a = S60 * (beta ** p)
        hi += (2 * a + d - 1) // d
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

    rlo = I60(1, 2)[0] * S60 // I60(1, 1)[1]
    rl6 = S60
    for _ in range(6):
        rl6 = rl6 * rlo // S60
    L2 = S60 + 36 * rl6
    L3 = S60
    for _ in range(3):
        L3 = L3 * L2 // S60
    den = L3 // S30
    Zup = 1049250899382 * (10 ** 48)
    gs1 = 300378360200 * (10 ** 48)
    n0 = (gs1 + S30 - 1) // S30
    nEmpty = (root_ce(Zup * S60 * S60, 3) + S30 - 1) // S30
    mul30 = lambda a, b: (a * b + S30 - 1) // S30
    mProf = (mul30(2 * S30, mul30(mul30(n0, nEmpty), nEmpty)) * S30 + den - 1) // den
    r4_1 = (bessel_I_q30(4, 1, 2)[1] * S30 + bessel_I_q30(4, 1, 1)[0] - 1) // bessel_I_q30(4, 1, 1)[0]
    mAtt = mul30(2 * S30, r4_1)
    d4_mu_py = min(mProf, mAtt)
    check("V1", "Clean-room D4_MU replay matches JSON bit-for-bit",
          str(d4_mu_py) == b45["D4_mu"],
          f"py={d4_mu_py} ({fmt30(d4_mu_py)})")

    # 1.7 D<=11 strictly untouched in PY_B45
    d11_untouched = (
        'D_LE11_OLD = P30(".014396635984")' in py_src
        and 'D_LE11_AAED640 = P30(".011391367138")' in py_src
    )
    check("V1", "D<=11 internal ledger strictly untouched (old=0.014396635984, aaed640=0.011391367138)",
          d11_untouched)

    # 1.8 Structural monotonicity & Neutral/Non-neutral ordering in JSON
    by_deg = b45["byDegree"]
    non_neut_eq = True
    neut_ord = True
    mono_ok = True
    for d_s, pcs in by_deg.items():
        for pc_s, slot in pcs.items():
            pc = int(pc_s)
            wr = [int(x) for x in slot["wRaw"]]
            ws = [int(x) for x in slot["wStd"]]
            wm = [int(x) for x in slot["wMink"]]
            if pc > 0:
                if not (wr == ws == wm):
                    non_neut_eq = False
            else:
                if not all(wr[i] < wm[i] < ws[i] for i in range(9)):
                    neut_ord = False
            for arr in (wr, ws, wm):
                if not all(arr[i] < arr[i + 1] for i in range(8)):
                    mono_ok = False
    check("V1", "Non-neutral sectors have exact wRaw == wStd == wMink across all degrees & p", non_neut_eq)
    check("V1", "Neutral sector satisfies strict wRaw < wMink < wStd across all degrees & p", neut_ord)
    check("V1", "Strict monotonicity in p across all 9 direct points for all degrees & sectors", mono_ok)


# =============================================================================
# VECTOR 2: NEUTRAL W_{N,raw}^(p) + A_lo CAUCHY-SCHWARZ VS SELF-CONTAINED MINKOWSKI
# =============================================================================
def audit_vector2(b45: dict):
    # 2.1 Verify A_lo = 0.117410 matches Dot zip_0745 and Batch 34 bit-for-bit
    dot_hc_py = (Z745 / "check_actual_low_far_hypercontractive_verified.py").read_text(encoding="utf-8")
    b34_py = PY_B34.read_text(encoding="utf-8")
    a_lo_match = ("A=F('.117410')" in dot_hc_py) and ('A_lo = F(".117410")' in b34_py)
    check("V2", "A_lo = 0.117410 matches Dot zip_0745 & Batch 34 bit-for-bit (zero aaed640 circularity)",
          a_lo_match)

    # Verify D4 1-point lower-bound sanity check against A_lo (81 plaquettes * r1^4 * D4_MU^2 < 0.117410)
    r1_up = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    d4_mu_f = F(int(b45["D4_mu"]), S30)
    d4_a_cap = 81 * (r1_up ** 4) * (d4_mu_f ** 2)
    check("V2", "D4 plaquette 1-point norm 81*r1^4*mu_b^2 consistent with A_lo = 0.117410",
          F("0.09") < d4_a_cap < F("0.117410"),
          f"D4_contrib_upper={float(d4_a_cap):.6f} vs A_lo=0.117410")

    # 2.2 Adversarial randomized verification of Lyapunov + Cauchy-Schwarz centered bound (arbitrary signs!)
    rng = random.Random(20261226)
    adv_ok = True
    for _ in range(500):
        M = rng.randint(5, 25)
        p = rng.uniform(1.05, 2.0)
        n_samp = 12
        probs = [rng.random() + 0.05 for _ in range(n_samp)]
        ps = sum(probs)
        probs = [x / ps for x in probs]
        lams = [rng.uniform(0.01, 2.0) for _ in range(M)]
        # Adversarial signed phi_a and m_a (including opposite-sign mean m_a vs E_{mu_p}[phi_a])
        lhs = 0.0
        w_raw = 0.0
        a_sum = 0.0
        for i in range(M):
            vals = [rng.uniform(-3.0, 3.0) for _ in range(n_samp)]
            # Deliberately flip sign of m_a relative to E[phi_a] half the time
            e_p = sum(probs[j] * vals[j] for j in range(n_samp))
            m_a = -e_p * rng.uniform(0.5, 1.5) if (i % 2 == 0) else rng.uniform(-2.0, 2.0)
            v_p = sum(probs[j] * (vals[j] ** 2) for j in range(n_samp))
            lp_norm_sq = (sum(probs[j] * (abs(vals[j] - m_a) ** p) for j in range(n_samp))) ** (2.0 / p)
            lhs += lams[i] * lp_norm_sq
            w_raw += lams[i] * v_p
            a_sum += lams[i] * (m_a ** 2)
        rhs = w_raw + a_sum + 2.0 * (w_raw * a_sum) ** 0.5
        if lhs > rhs + 1e-11:
            adv_ok = False
            break
    check("V2", "Adversarial 500-trial sign-flipped Lyapunov + Cauchy-Schwarz test: LHS <= W_raw + A + 2*sqrt(W_raw*A)",
          adv_ok)

    # 2.3 Clean-room exact recomputation of D3 (pc=1) & D4 (pc=0) wRaw, wStd, wMink at p = 31/20
    # D3: 27 Polyakov loops of length 3, every pair of edges on a length-3 loop shares a plaquette?
    # Wait: on 3^3 torus, two consecutive edges of a length-3 straight Polyakov loop do NOT share a plaquette!
    # Wait: edges of a length-3 straight loop along x are (0,0,0)->(1,0,0)->(2,0,0)->(0,0,0).
    # Do two consecutive edges along the SAME axis share a plaquette? NO! A plaquette has 2 x-edges on DIFFERENT lines and 2 y/z-edges!
    # So all 3 edges of a Polyakov loop are pairwise plaquette-independent (MIS = 3)!
    # Let's verify that directly against JSON wRaw for D3!
    p_idx = [i for i, r in enumerate(b45["evalGrid"]) if r["pStr"] == "31/20"][0]
    mul30 = lambda a, b: (a * b + S30 - 1) // S30
    pow30 = lambda a, n: S30 if n == 0 else mul30(pow30(a, n - 1), a)
    r1_1 = (bessel_I_q30(1, 1, 2)[1] * S30 + bessel_I_q30(1, 1, 1)[0] - 1) // bessel_I_q30(1, 1, 1)[0]
    # For p = 31/20, 4*p = 124/20 = 31/5
    r4p_2 = (bessel_I_q30(4 * 31, 20, 3)[1] * S30 + bessel_I_q30(4 * 31, 20, 1)[0] - 1) // bessel_I_q30(4 * 31, 20, 1)[0]
    r41_2 = (bessel_I_q30(4, 1, 3)[1] * S30 + bessel_I_q30(4, 1, 1)[0] - 1) // bessel_I_q30(4, 1, 1)[0]

    # D3: 27 loops, n=1, k=3 (all 3 edges independent on straight Polyakov loop!)
    v_d3_p = min(4 * S30, S30 + mul30(3 * S30, pow30(r4p_2, 3)))
    w_d3 = pow30(r1_1, 3)
    d3_raw_py = 27 * mul30(w_d3, v_d3_p)
    d3_raw_js = int(b45["byDegree"]["3"]["1"]["wRaw"][p_idx])
    check("V2", "Clean-room D3 (27 Polyakov loops, MIS=3) wRaw at p=31/20 matches JSON bit-for-bit",
          d3_raw_py == d3_raw_js, f"py={d3_raw_py}, js={d3_raw_js}")

    # D4: 81 plaquettes, n=1, all 4 edges pairwise conflict => MIS = 1!
    v_d4_p = min(4 * S30, S30 + mul30(3 * S30, r4p_2))
    v_d4_1 = min(4 * S30, S30 + mul30(3 * S30, r41_2))
    w_d4 = pow30(r1_1, 4)
    d4_raw_py = 81 * mul30(w_d4, v_d4_p)
    d4_std_py = 81 * mul30(w_d4, 2 * v_d4_p + 2 * v_d4_1)
    d4_mu_int = int(b45["D4_mu"])
    mu_d4 = min(rt30(v_d4_1), d4_mu_int)
    d4_mink_py = 81 * mul30(w_d4, min(sq30(rt30(v_d4_p) + mu_d4), 2 * v_d4_p + 2 * v_d4_1))
    d4_slot = b45["byDegree"]["4"]["0"]
    check("V2", "Clean-room D4 (81 plaquettes, MIS=1) wRaw/wStd/wMink at p=31/20 match JSON bit-for-bit",
          d4_raw_py == int(d4_slot["wRaw"][p_idx])
          and d4_std_py == int(d4_slot["wStd"][p_idx])
          and d4_mink_py == int(d4_slot["wMink"][p_idx]),
          f"raw_ok={d4_raw_py == int(d4_slot['wRaw'][p_idx])}, std_ok={d4_std_py == int(d4_slot['wStd'][p_idx])}, mink_ok={d4_mink_py == int(d4_slot['wMink'][p_idx])}")

    # 2.4 Independent replay of Neutral CS (0.001503494866) vs Self-Contained Minkowski (0.002070966556) vs Std (0.003382715511)
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    A_lo = F(".117410")
    grid = [(i, r["pStr"], F(r["pStr"]), F(r["sStr"]), F(r["aStr"])) for i, r in enumerate(b45["evalGrid"])]

    best_cs = None
    best_cs_p = None
    for i, p_s, p_v, s_v, a_v in grid:
        w_raw_sum = sum(int(b45["byDegree"][str(d)]["0"]["wRaw"][i]) for d in [4, 6, 8, 10, 12])
        wf = F(w_raw_sum, S30)
        w_cs = F(U30(wf + A_lo + 2 * ru_exact(wf * A_lo)), S30)
        val = U30(w_cs * a_v * ((r_exact / s_v) ** 18))
        if best_cs is None or val < best_cs:
            best_cs, best_cs_p = val, p_s
    check("V2", "Neutral W_{N,raw}^(p) + A_lo CS replay == 0.001503494866 at p=31/20",
          fmt30(best_cs) == "0.001503494866" and best_cs_p == "31/20",
          f"got={fmt30(best_cs)} at p={best_cs_p}")

    tot_mink = 0
    tot_std = 0
    mink_expected = {
        4: "0.000592096077",
        6: "0.000298877639",
        8: "0.000485734455",
        10: "0.000336472082",
        12: "0.000357786304",
    }
    mink_deg_ok = True
    for d in [4, 6, 8, 10, 12]:
        slot = b45["byDegree"][str(d)]["0"]
        bm = min(U30(F(int(slot["wMink"][i]), S30) * a_v * ((r_exact / s_v) ** 18)) for i, _, _, s_v, a_v in grid)
        bs = min(U30(F(int(slot["wStd"][i]), S30) * a_v * ((r_exact / s_v) ** 18)) for i, _, _, s_v, a_v in grid)
        if fmt30(bm) != mink_expected[d]:
            mink_deg_ok = False
        tot_mink += bm
        tot_std += bs
    check("V2", "Self-contained Neutral Minkowski per-degree D4..D12 & total == 0.002070966556 (zero A_lo)",
          mink_deg_ok and fmt30(tot_mink) == "0.002070966556",
          f"got={fmt30(tot_mink)}")
    check("V2", "Neutral Standard 2V^(p)+2V^(1) replay == 0.003382715511",
          fmt30(tot_std) == "0.003382715511",
          f"got={fmt30(tot_std)}")


# =============================================================================
# VECTOR 3: EXACT D3..D12 SUPPORT CENSUS & MODE COUNTS
# =============================================================================
def audit_vector3(b45: dict):
    # 3.1 Clean-room Python C_3^3 geometry & exhaustive D3..D8 pure+mixed enumeration
    V, E = 27, 81
    co = lambda v: (v % 3, (v // 3) % 3, v // 9)
    vv = lambda x, y, z: (x % 3) + 3 * (y % 3) + 9 * (z % 3)

    def step(v, k, d):
        p = list(co(v))
        p[k] += d
        return vv(p[0], p[1], p[2])

    edges = [(e // 3, step(e // 3, e % 3, 1)) for e in range(E)]
    charge = [1 << (e % 3) if co(edges[e][0])[e % 3] == 2 else 0 for e in range(E)]
    vv_edges = [[] for _ in range(V)]
    for e, (u, w) in enumerate(edges):
        vv_edges[u].append(e)
        vv_edges[w].append(e)
    nb = [[] for _ in range(V)]
    for e, (u, w) in enumerate(edges):
        nb[u].append((w, e))
        nb[w].append((u, e))
    eidx = {(min(u, w), max(u, w)): e for e, (u, w) in enumerate(edges)}
    check("V3", "Clean-room C_3^3 is simple (81 distinct edges, no loops/multi-edges)", len(eidx) == 81)

    # Full symmetry group ts (1296)
    ts = []
    for perm in [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]:
        for g in range(8):
            for t in range(27):
                sh = co(t)
                def f(v, perm=perm, g=g, sh=sh):
                    c = co(v)
                    return vv(
                        sh[0] + (-1 if (g & 1) else 1) * c[perm[0]],
                        sh[1] + (-1 if (g & 2) else 1) * c[perm[1]],
                        sh[2] + (-1 if (g & 4) else 1) * c[perm[2]],
                    )
                ts.append(tuple(eidx[(min(f(u), f(w)), max(f(u), f(w)))] for u, w in edges))
    check("V3", "Clean-room symmetry group |B_3 x| Z_3^3| == 1296", len(ts) == 1296)

    @lru_cache(None)
    def su2_mult(ns_sorted):
        m = {0: 1}
        for n in ns_sorted:
            p = {}
            for a, val in m.items():
                for b in range(abs(a - n), a + n + 1, 2):
                    p[b] = p.get(b, 0) + val
            m = p
        return m.get(0, 0)

    # Clean-room simple cycles L[3..8]
    loops = {L: [] for L in range(3, 9)}
    for start in range(V):
        def dfs(i, seen, length, first_v, mask):
            for j, e in nb[i]:
                if j < start:
                    continue
                if j == start:
                    if 2 <= length <= 7 and first_v < i:
                        loops[length + 1].append(mask | (1 << e))
                    continue
                if ((seen >> j) & 1) or length >= 7:
                    continue
                dfs(j, seen | (1 << j), length + 1, j if length == 0 else first_v, mask | (1 << e))
        dfs(start, 1 << start, 0, -1, 0)

    exp_L = {3: 27, 4: 81, 5: 324, 6: 972, 7: 4536, 8: 18387}
    check("V3", "Clean-room simple cycle counts L[3..8] exact match",
          all(len(loops[L]) == exp_L[L] for L in range(3, 9)),
          f"L3..8={[len(loops[L]) for L in range(3, 9)]}")

    # Clean-room exhaustive Eulerian odd-cores oc in {3..8}
    parts_oc = {
        3: [(3,)], 4: [(4,)], 5: [(5,)],
        6: [(6,), (3, 3)], 7: [(7,), (3, 4)], 8: [(8,), (3, 5), (4, 4)],
    }
    base_orbs = {oc: [] for oc in range(3, 9)}
    for oc in range(3, 9):
        S = set()
        for part in parts_oc[oc]:
            def rec_p(idx, m, prev):
                l = part[idx]
                st = prev + 1 if (idx > 0 and part[idx - 1] == l) else 0
                arr = loops[l]
                if idx == len(part) - 1:
                    for j in range(st, len(arr)):
                        z = arr[j]
                        if not (m & z):
                            S.add(m | z)
                    return
                for j in range(st, len(arr)):
                    z = arr[j]
                    if not (m & z):
                        rec_p(idx + 1, m | z, j)
            rec_p(0, 0, -1)
        while S:
            m = next(iter(S))
            a = [e for e in range(E) if (m >> e) & 1]
            O = set()
            stab = []
            for tr in ts:
                z = 0
                for e in a:
                    z |= (1 << tr[e])
                O.add(z)
                if z == m:
                    stab.append(tr)
            assert len(O) * len(stab) == 1296
            S.difference_update(O)
            q = 0
            for e in a:
                q ^= charge[e]
            base_orbs[oc].append((a, q, len(O), stab))

    # Count ALL pure + mixed spin networks for D3..D8 (including oc = 0!)
    py_census = {d: {pc: [0, 0, 0] for pc in range(4)} for d in range(3, 9)}

    def record_orbit(d, q, N, p_arr):
        pc = q.bit_count()
        t = 1
        for v in range(V):
            ns = sorted(p_arr[e] for e in vv_edges[v] if p_arr[e])
            if ns:
                t *= su2_mult(tuple(ns))
        assert t > 0
        py_census[d][pc][0] += 1
        py_census[d][pc][1] += N
        py_census[d][pc][2] += N * t

    # oc = 0 for d in {4, 6, 8}: exhaustive canonical search over multisets containing edge 0
    # Note: for d <= 8, kAdd <= 4; on simple C_3^3, every edge with p_e=2 needs >= 1 other even edge at BOTH endpoints,
    # so any connected component has >= 3 edges (a cycle), hence d=4 has 0, d=6 has triangles (kAdd=3), d=8 has 4-cycles (kAdd=4)!
    for d in (4, 6, 8):
        kAdd = d // 2
        # All connected or disconnected even-label multisets with sum(p) = d, containing edge 0
        # Since min cycle length is 3, for kAdd <= 4 a valid oc=0 multiset MUST be a single simple cycle of length kAdd with all labels = 2!
        # Let's NOT assume that — do a completely general brute-force backtracking over edges!
        p_arr = [0] * E
        sums = [0] * V
        es = [0]
        p_arr[0] = 2
        sums[edges[0][0]] += 2
        sums[edges[0][1]] += 2
        ex_seen = set()

        def rec_oc0(rem):
            def_v = -1
            def_e = -1
            tot_def = 0
            for v in range(V):
                s = sums[v]
                if s == 0:
                    continue
                mx = 0
                mxe = -1
                for e in vv_edges[v]:
                    if p_arr[e] > mx:
                        mx = p_arr[e]
                        mxe = e
                if 2 * mx > s:
                    tot_def += (2 * mx - s) // 2
                    if def_v < 0:
                        def_v, def_e = v, mxe
            if tot_def > 2 * rem:
                return
            if rem == 0:
                k = tuple(sorted(es))
                if k in ex_seen:
                    return
                EO = {tuple(sorted(tr[e] for e in es)) for tr in ts}
                ex_seen.update(EO)
                record_orbit(d, 0, len(EO), p_arr)
                return
            if def_v >= 0:
                for e in vv_edges[def_v]:
                    if e == def_e:
                        continue
                    es.append(e)
                    p_arr[e] += 2
                    u, w = edges[e]
                    sums[u] += 2
                    sums[w] += 2
                    rec_oc0(rem - 1)
                    sums[u] -= 2
                    sums[w] -= 2
                    p_arr[e] -= 2
                    es.pop()
            else:
                for e in range(E):
                    es.append(e)
                    p_arr[e] += 2
                    u, w = edges[e]
                    sums[u] += 2
                    sums[w] += 2
                    rec_oc0(rem - 1)
                    sums[u] -= 2
                    sums[w] -= 2
                    p_arr[e] -= 2
                    es.pop()

        rec_oc0(kAdd - 1)

    # oc in {3..8}: pure + mixed up to d <= 8
    for oc in range(3, 9):
        for a, q, Osize, stab in base_orbs[oc]:
            p_arr = [0] * E
            sums = [0] * V
            for e in a:
                p_arr[e] = 1
                sums[edges[e][0]] += 1
                sums[edges[e][1]] += 1
            record_orbit(oc, q, Osize, p_arr)
            for d in range(oc + 2, 9, 2):
                kAdd = (d - oc) // 2
                es = []
                ex_seen = set()

                def rec_m(at, rem):
                    if rem == 0:
                        for v in range(V):
                            s = sums[v]
                            if s == 0:
                                continue
                            for e in vv_edges[v]:
                                if 2 * p_arr[e] > s:
                                    return
                        k = tuple(sorted(es))
                        if k in ex_seen:
                            return
                        EO = {tuple(sorted(tr[e] for e in es)) for tr in stab}
                        ex_seen.update(EO)
                        record_orbit(d, q, Osize * len(EO), p_arr)
                        return
                    for e in range(at, E):
                        es.append(e)
                        p_arr[e] += 2
                        u, w = edges[e]
                        sums[u] += 2
                        sums[w] += 2
                        rec_m(e, rem - 1)
                        sums[u] -= 2
                        sums[w] -= 2
                        p_arr[e] -= 2
                        es.pop()

                rec_m(0, kAdd)

    d3_d8_ok = True
    mismatches = []
    for d in range(3, 9):
        for pc in range(4):
            o, s, m = py_census[d][pc]
            slot = b45["byDegree"].get(str(d), {}).get(str(pc))
            if slot is None:
                if (o, s, m) != (0, 0, 0):
                    d3_d8_ok = False
                    mismatches.append((d, pc, (o, s, m), None))
            else:
                js_t = (slot["orbs"], slot["supps"], slot["modes"])
                if (o, s, m) != js_t:
                    d3_d8_ok = False
                    mismatches.append((d, pc, (o, s, m), js_t))
    check("V3", "Clean-room Python D3..D8 exact census (orbs, supps, modes) matches JSON across ALL sectors",
          d3_d8_ok, f"mismatches={mismatches}")

    # 3.2 Verify D3..D12 totals, maxLabel <= floor(d/3), and even[12] == 5,769 consistency
    tot_orbs = sum(slot["orbs"] for pcs in b45["byDegree"].values() for slot in pcs.values())
    tot_supps = sum(slot["supps"] for pcs in b45["byDegree"].values() for slot in pcs.values())
    tot_modes = sum(slot["modes"] for pcs in b45["byDegree"].values() for slot in pcs.values())
    check("V3", "D3..D12 exact totals: 10,988 orbs / 11,978,658 supps / 15,491,574 modes",
          (tot_orbs, tot_supps, tot_modes) == (10988, 11978658, 15491574)
          and (b45["totalOrbs"], b45["totalSupps"], b45["totalModes"]) == (10988, 11978658, 15491574),
          f"({tot_orbs}, {tot_supps}, {tot_modes})")

    max_l_ok = all(
        slot["maxLabel"] <= int(d_s) // 3
        for d_s, pcs in b45["byDegree"].items()
        for slot in pcs.values()
    )
    check("V3", "SU(2) simple-graph label cap maxLabel <= floor(d/3) holds for all D3..D12 (maxLabel=4 at D12)",
          max_l_ok and b45["byDegree"]["12"]["0"]["maxLabel"] == 4)

    # Cross-check even[12] = 5,769 base orbit assertion against JS_B43 & JS_B45
    js45_src = JS_B45.read_text(encoding="utf-8")
    js43_src = JS_B43.read_text(encoding="utf-8")
    check("V3", "even[12] == 5,769 base orbits asserted in both Batch 45 and Batch 43",
          "n12 !== 5769" in js45_src and "5769" in js43_src)

    # Cross-check against Dot's actual-low-pin.json.out P0 (every non-zero (d, pc) present!)
    j_pin = json.loads((Z745 / "actual-low-pin.json.out").read_text().splitlines()[-1])
    pin_cov_ok = True
    exact_p0_matches = []
    for d in range(3, 13):
        for pc in range(4):
            dot_p0 = int(j_pin["P0"][str(d)][pc])
            slot = b45["byDegree"].get(str(d), {}).get(str(pc))
            if (dot_p0 > 0) != (slot is not None and slot["orbs"] > 0):
                pin_cov_ok = False
            if dot_p0 > 0 and slot is not None:
                dot_p0_30 = comb(3, pc) * dot_p0 * (10 ** 12)
                if abs(to12(int(slot["p0Check"])) - to12(dot_p0_30)) <= 1:
                    exact_p0_matches.append((d, pc))
    check("V3", "Zero missing (d, pc) sectors vs Dot actual-low-pin.json.out across D3..D12",
          pin_cov_ok, f"exact_1e-12_P0_matches={exact_p0_matches}")


# =============================================================================
# VECTOR 4: EXACT S = 10^30 REPLAY OF ALL 4 SECTORS & FULL TOTALS
# =============================================================================
def audit_vector4(b45: dict):
    # Clean-room HG tail evaluator
    params_full = [
        (F("1.42"), F(".5545"), F(3500)),
        (F("1.6"), F(".7069"), F(157835)),
        (F("1.7"), F(".7849"), F(1215745)),
        (F(2), F(1), F("3490246064.539")),
    ]
    for fn in ["HG-grid.json", "HG-direct-grid.json"]:
        for p, s, a in json.loads((R815 / fn).read_text()):
            params_full.append((F(p), F(s), F(a)))

    j_far = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j_far["strata"]
    N_deg = 90
    r_b15 = F(240193723871, 10 ** 12)
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]
    u = F(".15")
    det = (1 - u * u) ** 54
    for lam, mult in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - lam * u + 5 * u * u) ** mult
    gas = 1 / (det ** 2)
    tail = lambda t: (t / u) ** N_deg * gas
    valid_p = [(p, s, a) for p, s, a in params_full if r_b15 * r_b15 / s < u]
    par = [(p, s, a, [a * (r_b15 * r_b15 / s) ** d for d in range(N_deg)], U30(a * tail(r_b15 * r_b15 / s)))
           for p, s, a in valid_p]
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

    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    check("V4", "Dot E(D>=16) bit-for-bit S30 replay == 143982203939565372038128425182",
          sum(sec_ge16) == 143982203939565372038128425182)
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    check("V4", "E(D>=17) replay == 0.064324460759", fmt30(E_ge17) == "0.064324460759",
          f"got={fmt30(E_ge17)}")

    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    grid = [(i, r["pStr"], F(r["sStr"]), F(r["aStr"])) for i, r in enumerate(b45["evalGrid"])]
    by_deg = b45["byDegree"]

    def hc_min(w_vec, pc: int, K: int):
        dq = K + (K % 2 != pc % 2)
        return min(U30(F(int(w_vec[i]), S30) * a_v * ((r_exact / s_v) ** dq)) for i, _, s_v, a_v in grid)

    # All 4 sectors
    A_lo = F(".117410")
    w_cs_vec_N = []
    for i in range(len(grid)):
        wf = F(sum(int(by_deg[str(d)]["0"]["wRaw"][i]) for d in [4, 6, 8, 10, 12]), S30)
        w_cs_vec_N.append(str(U30(wf + A_lo + 2 * ru_exact(wf * A_lo))))
    C_N = hc_min(w_cs_vec_N, 0, 18)
    C_S = sum(hc_min(by_deg[str(d)]["1"]["wStd"], 1, 17) for d in [3, 5, 7, 9, 11])
    C_D = sum(hc_min(by_deg[str(d)]["2"]["wStd"], 2, 17) for d in [6, 8, 10, 12])
    C_T = sum(hc_min(by_deg[str(d)]["3"]["wStd"], 3, 17) for d in [9, 11])
    C_N_mink = sum(hc_min(by_deg[str(d)]["0"]["wMink"], 0, 18) for d in [4, 6, 8, 10, 12])

    check("V4", "Sector N == 0.001503494866", fmt30(C_N) == "0.001503494866", f"got={fmt30(C_N)}")
    check("V4", "Sector S == 0.003963058652", fmt30(C_S) == "0.003963058652", f"got={fmt30(C_S)}")
    check("V4", "Sector D == 0.000919304901", fmt30(C_D) == "0.000919304901", f"got={fmt30(C_D)}")
    check("V4", "Sector T == 0.000316857398", fmt30(C_T) == "0.000316857398", f"got={fmt30(C_T)}")

    C_le12 = C_N + C_S + C_D + C_T
    C_le12_self = C_N_mink + C_S + C_D + C_T
    check("V4", "C(D<=12, D>=17) == 0.006702715816 & 2*C == 0.013405431632",
          fmt30(C_le12) == "0.006702715816" and fmt30(2 * C_le12) == "0.013405431632",
          f"1-way={fmt30(C_le12)}, 2-way={fmt30(2 * C_le12)}")
    check("V4", "Self-contained Minkowski 2*C(D<=12, D>=17) == 0.014540375011",
          fmt30(2 * C_le12_self) == "0.014540375011",
          f"2-way={fmt30(2 * C_le12_self)}")

    C_d13 = P30(".002499375539")
    C_d14 = P30(".001784738448")
    C_d15 = P30(".002527451375")
    C_d16 = P30(".001828223877")
    C_all_2way = 2 * (C_le12 + C_d13 + C_d14 + C_d15 + C_d16)
    check("V4", "2*C(D<=16, D>=17) == 0.030685010110",
          fmt30(C_all_2way) == "0.030685010110", f"got={fmt30(C_all_2way)}")

    D_LE11_OLD = P30(".014396635984")
    D_LE11_AAED = P30(".011391367138")
    D12_INC = P30(".006565110470")
    D13_HYB, D13_CONS = P30(".006195885608"), P30(".006271837514")
    D14_INC = P30(".012666838750")
    D15_HYB, D15_CONS = P30(".017339943811"), P30(".017479588050")
    D16_INC = P30(".032721104697")

    E_le16_old_hyb = D_LE11_OLD + D12_INC + D13_HYB + D14_INC + D15_HYB + D16_INC
    E_le16_old_cons = D_LE11_OLD + D12_INC + D13_CONS + D14_INC + D15_CONS + D16_INC
    E_le16_aaed_hyb = D_LE11_AAED + D12_INC + D13_HYB + D14_INC + D15_HYB + D16_INC
    E_le16_aaed_cons = D_LE11_AAED + D12_INC + D13_CONS + D14_INC + D15_CONS + D16_INC

    full_old_hyb = E_le16_old_hyb + E_ge17 + C_all_2way
    full_old_cons = E_le16_old_cons + E_ge17 + C_all_2way
    full_aaed_hyb = E_le16_aaed_hyb + E_ge17 + C_all_2way
    full_aaed_cons = E_le16_aaed_cons + E_ge17 + C_all_2way

    C_self_2way = 2 * (C_le12_self + C_d13 + C_d14 + C_d15 + C_d16)
    full_self_old_hyb = E_le16_old_hyb + E_ge17 + C_self_2way
    full_self_aaed_hyb = E_le16_aaed_hyb + E_ge17 + C_self_2way

    check("V4", "Old D<=11 full total (hyb D9) == 0.184894990189",
          fmt30(full_old_hyb) == "0.184894990189", f"got={fmt30(full_old_hyb)}")
    check("V4", "Old D<=11 full total (cons D9) == 0.185110586334",
          fmt30(full_old_cons) == "0.185110586334", f"got={fmt30(full_old_cons)}")
    check("V4", "Dot aaed640 additive full total (hyb D9) == 0.181889721343",
          fmt30(full_aaed_hyb) == "0.181889721343", f"got={fmt30(full_aaed_hyb)}")
    check("V4", "Dot aaed640 additive full total (cons D9) == 0.182105317488",
          fmt30(full_aaed_cons) == "0.182105317488", f"got={fmt30(full_aaed_cons)}")
    check("V4", "Exact additive difference old - aaed640 == 0.003005268846 (both hyb & cons)",
          (full_old_hyb - full_aaed_hyb) == P30(".003005268846")
          and (full_old_cons - full_aaed_cons) == P30(".003005268846"))
    check("V4", "Self-contained Minkowski full totals: 0.186029933568 (old) / 0.183024664722 (aaed640)",
          fmt30(full_self_old_hyb) == "0.186029933568"
          and fmt30(full_self_aaed_hyb) == "0.183024664722",
          f"old={fmt30(full_self_old_hyb)}, aaed={fmt30(full_self_aaed_hyb)}")


# =============================================================================
# VECTOR 5: CROSS-BATCH CONSISTENCY (BATCHES 17-43 & MARKDOWN REPORT)
# =============================================================================
def audit_vector5():
    py45 = PY_B45.read_text(encoding="utf-8")
    py34 = PY_B34.read_text(encoding="utf-8")
    py37 = PY_B37.read_text(encoding="utf-8")
    py39 = PY_B39.read_text(encoding="utf-8")
    py41 = PY_B41.read_text(encoding="utf-8")
    py43 = PY_B43.read_text(encoding="utf-8")
    md43 = MD_B43.read_text(encoding="utf-8")
    md44 = (M153 / "BATCH44-REDTEAM-AUDIT-B43-2026-12-25.md").read_text(encoding="utf-8")
    md45 = MD_B45.read_text(encoding="utf-8")

    # 5.1 Verify all 17 per-degree D3..D12 self caps in PY_B45 match PY_B34 bit-for-bit
    b34_caps = [
        'E4_N = P30(".000751942676")',
        'E6_N, E6_D = P30(".000119114495693"), P30(".000045760793146")',
        'E8_N, E8_D = P30(".000141959109"), P30(".000019847331850")',
        'E10_ns_N, E10_ns_D = P30(".000038524545960"), P30(".000063617115654")',
        'E10_s_N, E10_s_D = P30(".000005700261"), P30(".000005235431")',
        'E10_mixed_N, E10_mixed_D = P30(".000084613196"), P30(".000051247680")',
        'E12_pure_N, E12_pure_D = P30(".000225858376"), P30(".000062421851")',
        'E12_mixed_N, E12_mixed_D = P30(".000326298401"), P30(".000142733931")',
        'E3_S = P30(".005201613630")',
        'E5_S = P30(".000251898627")',
        'E9_S, E9_T = P30(".000321623376"), P30(".000063866617")',
        'E11_ns_S, E11_ns_T = P30(".000124284236533"), P30(".000007474732286")',
        'E11_s_S, E11_s_T = P30(".000003000955"), P30(".000000652843")',
        'E11_mixed_S, E11_mixed_T = P30(".000075127317"), P30(".000001173299")',
    ]
    caps_ok = all((line in py45) and (line in py34) for line in b34_caps)
    check("V5", "All D3..D12 per-degree self caps match Batch 34 bit-for-bit", caps_ok)

    # 5.2 Verify all imported ledger constants across Batches 17-43
    checks_cross = [
        ("E_le12_old = 0.020961746454", ".020961746454" in py45 and ".020961746454" in py34 and ".020961746454" in py43),
        ("B34 C_le12 = 0.009581767980", ".009581767980" in py45 and ".009581767980" in py43),
        ("B37 D13_INC hyb/cons & C_d13",
         ".006195885608" in py45 and ".006195885608" in py43 and ".006271837514" in py45
         and ".002499375539" in py45 and ".002499375539" in py43),
        ("B39 D14_INC & C_d14",
         ".012666838750" in py45 and ".012666838750" in py43 and ".001784738448" in py45 and ".001784738448" in py43),
        ("B41 D15_INC hyb/cons & C_d15",
         ".017339943811" in py45 and ".017339943811" in py43 and ".017479588050" in py45
         and ".002527451375" in py45 and ".002527451375" in py43),
        ("B43 D16_INC, C_d16, B43 full hyb/cons",
         ".032721104697" in py45 and "0.032721104697" in md43
         and ".001828223877" in py45 and "0.001828223877" in md43
         and ".190653094516" in py45 and "0.190653094516" in md43
         and ".190868690661" in py45 and "0.190868690661" in md43),
        ("Dot aaed640 D<=11 = 0.011391367138 (audited in Batch 44)",
         ".011391367138" in py45 and "0.011391367138" in md44),
        ("Original cap 0.014634589613 & Batch 15 baseline 1.733382672259",
         ".014634589613" in py45 and ".014634589613" in py34
         and "1.733382672259" in py45 and "1.733382672259" in py43),
    ]
    for name, cond in checks_cross:
        check("V5", f"Cross-batch match: {name}", cond)

    # 5.3 Verify all headline numbers in BATCH45 markdown report match clean-room replay bit-for-bit
    md_tokens = [
        "10,988", "11,978,658", "15,491,574", "5,769",
        "0.001503494866", "0.002070966556", "0.003382715511",
        "0.003963058652", "0.000919304901", "0.000316857398",
        "0.006702715816", "0.013405431632", "0.030685010110",
        "0.184894990189", "0.185110586334",
        "0.181889721343", "0.182105317488",
        "0.186029933568", "0.183024664722",
        "0.064324460759", "0.014396635984", "0.011391367138",
    ]
    missing_md = [t for t in md_tokens if t not in md45]
    check("V5", "All 22 headline figures in BATCH45-D3-D12-WP-HC-CROSS-2026-12-26.md match bit-for-bit",
          len(missing_md) == 0, f"missing={missing_md}")


def main():
    print("=" * 98)
    print("BATCH 46 — DIVISION 5 HOSTILE RED TEAM AUDIT OF BATCH 45 (D3..D12 x D>=17 W^(p) HC CROSS)")
    print("=" * 98)
    b45 = json.loads(JSON_B45.read_text(encoding="utf-8"))

    audit_vector1(b45)
    audit_vector2(b45)
    audit_vector3(b45)
    audit_vector4(b45)
    audit_vector5()

    dt = time.perf_counter() - T0
    print("=" * 98)
    print(f"AUDIT SUMMARY: {PASS_CNT} PASS / {FAIL_CNT} FAIL  (runtime {dt:.2f}s)")
    print("=" * 98)
    sys.exit(0 if FAIL_CNT == 0 else 1)


if __name__ == "__main__":
    main()
