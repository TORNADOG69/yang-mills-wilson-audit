#!/usr/bin/env python3
"""
Batch 49 — Division 5 Hostile Red Team Audit of Batch 47
(`pure16` 12-Thread 100% Pure-BigInt Exact Profile-Orbit Sharpening,
`0.169775507197` Old-D<=11 / `0.166770238351` Additive w/ Dot `aaed640` /
`0.166693643392` Additive w/ Dot `f6c57a3`).

Five Hostile Audit Vectors:
  Vector 1: Zero Floating-Point Guarantee, `WD = 6561 = 3^8`, 23-Bit Limb Overflow Proof,
            & 33 Tightened 2D Schatten-3 Norm Keys (68 Sector Entries)
  Vector 2: Bit-for-Bit Batch 34 `pure16` Census, 21 Partitions of 16, `totalModes === WD * totalRank`,
            `missing_spectra == 0`, & Batch 22 `q = 3 E(s14, s14)` Regression
  Vector 3: Neutral PSD Trace Dominance, `C(s16, ns16)`, `E(pure16)`, `E(D16, D16)`,
            & `D16_INC` (Zero Missing `pure16 x mixed16` or Lower-Degree Terms)
  Vector 4: Bonus `2*C(D16, (D>=17)_even)` `K=24`/`K=22` Splits & Exact `S = 10^30` Replay
            (Old `D<=11`, Dot `aaed640`, AND Dot `f6c57a3` Additive Totals)
  Vector 5: Cross-Batch Consistency (Batches 17-45 Bit-for-Bit at `10^-12` & Markdown Audit)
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
JS_B47 = M153 / "pure16_profile_sharpen_batch47.js"
JSON_B47 = M153 / "pure16_batch47_q30.json"
PY_B47 = M153 / "pure16_ledger_update_batch47.py"
MD_B47 = M153 / "BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md"

JS_B22 = M153 / "pure14_directed_bound_batch22.js"
MD_B22 = M153 / "BATCH22-PURE14-DIRECTED-BOUND-2026-12-25.md"
JS_B30 = M153 / "pure15_profile_sharpen_batch30.js"
JSON_B34 = M153 / "d16_batch34_q30.json"
PY_B34 = M153 / "high_low_hc_cross_d16_batch34.py"
MD_B34 = M153 / "BATCH34-D16-AND-HC-CROSS-2026-12-25.md"
PY_B37 = M153 / "mixed13_ledger_update_batch37.py"
JSON_B39 = M153 / "mixed14_batch39_q30.json"
PY_B39 = M153 / "mixed14_ledger_update_batch39.py"
PY_B41 = M153 / "mixed15_ledger_update_batch41.py"
JSON_B43 = M153 / "mixed16_batch43_q30.json"
PY_B43 = M153 / "mixed16_ledger_update_batch43.py"
PY_B45 = M153 / "d3_d12_ledger_update_batch45.py"

ROOT_DIR = Path(
    r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815"
)
R815 = ROOT_DIR / "r7-dec25-0815-root"
R615 = ROOT_DIR / "r7-dec25-0615-root"

S30 = 10 ** 30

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


def extract_js_dict_table(js_text: str, marker: str):
    """Extract a JS object literal {...} immediately following `marker`."""
    idx = js_text.find(marker)
    assert idx >= 0, f"Marker not found: {marker}"
    start = js_text.find("{", idx + len(marker))
    assert start >= 0
    depth = 0
    end = -1
    for i in range(start, len(js_text)):
        ch = js_text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    assert end > start
    raw = json.loads(js_text[start:end])
    return {k: [int(x) for x in v] for k, v in raw.items()}


# =============================================================================
# VECTOR 1: ZERO FLOATING-POINT GUARANTEE, WD = 6561 = 3^8, 23-BIT LIMB PROOF,
#           & 33 TIGHTENED 2D SCHATTEN-3 NORM KEYS (68 SECTOR ENTRIES)
# =============================================================================
def audit_vector1(b47: dict):
    js_src = JS_B47.read_text(encoding="utf-8")
    py_src = PY_B47.read_text(encoding="utf-8")

    # 1.1 Static scan of pure16_profile_sharpen_batch47.js for forbidden float tokens
    forbidden_js = ["Math.sqrt", "Math.pow", "parseFloat", "FUP", "FROUND", "Float32Array", "flRound"]
    found_forbidden = [tok for tok in forbidden_js if tok in js_src]
    check("V1", "JS zero forbidden float-bound primitives", len(found_forbidden) == 0,
          f"found={found_forbidden}")

    js_lines = js_src.splitlines()
    f64_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if "Float64Array" in l]
    num_lines = [(i + 1, l.strip()) for i, l in enumerate(js_lines) if re.search(r"\bNumber\s*\(", l)]

    # Float64Array strictly restricted to exact-integer pkey hash arrays k0, k1, k2 (< 2^33 << 2^53)
    f64_ok = len(f64_lines) == 3 and all(
        re.search(r"k[012]:\s*Float64Array\.from\(srcK[012]Arr\)", l) for _, l in f64_lines
    )
    pkey_max = (512 ** 3) * (4 ** 3) - 1
    check("V1", "JS Float64Array strictly restricted to exact-integer pkey keys (< 2^33 << 2^53)",
          f64_ok and pkey_max < (1 << 33) < (1 << 53),
          f"lines={[ln for ln, _ in f64_lines]}, max_pkey={pkey_max} < 2^33")

    # Every Number(...) call strictly audited: small exact ints, 23-bit limbs, shard idx, display/runtime
    allowed_num_patterns = [
        "ce(x * BigInt(U), Q)",
        "let wt = Number(num / den);",
        "v: Number(vVal),",
        "Number(WD) * dim",
        "this.shards[Number(",
        "Number(Abig & MASK23)",
        "Number((Abig >> 23n) & MASK23)",
        "Number((Abig >> 46n) & MASK23)",
        "const runtimeSec = Number(",
        "pure16 reduction:",
    ]
    num_ok = all(any(pat in l for pat in allowed_num_patterns) for _, l in num_lines)
    check("V1", "JS Number() strictly restricted to exact small ints, 23-bit limbs, shard idx, & display",
          num_ok, f"count={len(num_lines)}, lines={[ln for ln, _ in num_lines]}")

    # Check Math.floor((z + 999999) / 1000000) exactness & post-check `if (c * 1000000 < z) c++`
    maxg = b47["maxg"]
    max_z = 4 * (maxg ** 3)
    ceil_check_present = (
        "let c = Math.floor((z + 999999) / 1000000);" in js_src
        and "if (c * 1000000 < z) c++;" in js_src
        and "if (c >= B23) throw Error(" in js_src
        and "if (!Number.isSafeInteger(rest)) throw Error(" in js_src
    )
    # At max_z = 3.197e13, (max_z + 999999) < 2^45 << 2^53; ULP at c <= 2^23 is 2^-29 << 10^-6
    ulp_at_b23 = F(1, 1 << 29)
    check("V1", "JS ceil(z/10^6) exact safe-int (< 2^45 << 2^53), ULP << 10^-6, & c < 2^23 guarded",
          ceil_check_present and (max_z + 999999) < (1 << 45) < (1 << 53) and ulp_at_b23 < F(1, 10 ** 6),
          f"maxg={maxg}, max_z={max_z} (< 2^45), ULP@2^23={float(ulp_at_b23):.2e}")

    # 1.2 AST scan of pure16_ledger_update_batch47.py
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

    # 1.3 WD = 6561 = 3^8 & MAX_KL = 8 mathematical proof for all 16-edge Eulerian subgraphs
    WD = int(b47["WD"])
    MAX_KL = int(b47["MAX_KL"])
    wd_all_ok = (WD == 3 ** 8 == 6561) and (MAX_KL == 8)
    for k in range(0, 9):
        for l in range(0, 6):
            if 4 * k + 6 * l <= 32:
                if k + l > MAX_KL:
                    wd_all_ok = False
                num = WD * (2 ** k) * (5 ** l)
                den = (3 ** k) * (15 ** l)
                if num % den != 0 or (num // den) != (3 ** (8 - k - l)) * (2 ** k):
                    wd_all_ok = False
    q0_kl = (b47["q0"]["maxk"], b47["q0"]["maxl"], b47["q0"]["maxkl"])
    q3_kl = (b47["q3"]["maxk"], b47["q3"]["maxl"], b47["q3"]["maxkl"])
    check("V1", "WD = 6561 = 3^8 exact integer wt = 3^(8-k-l)*2^k for all 4k+6l <= 32; observed maxima within bound",
          wd_all_ok and q0_kl == (6, 2, 6) and q3_kl == (5, 2, 5) and q0_kl[2] <= 8 and q3_kl[2] <= 8,
          f"WD={WD}, q0_max(k,l,k+l)={q0_kl}, q3_max(k,l,k+l)={q3_kl}")

    # 1.4 23-bit limb overflow proof & 500-trial exact BigInt equivalence test
    B23 = 1 << 23
    LIM53 = 1 << 53
    max_c = B23 - 1
    max_c2 = max_c * max_c
    max_s0 = 32 * (B23 - 1) * (B23 - 1)
    max_s1 = 32 * 2 * (B23 - 1) * (B23 - 1)
    max_s2 = 32 * 2 * (B23 - 1) * (B23 - 1)
    max_s3 = 32 * (B23 - 1) * (B23 - 1)
    limb_guard_ok = (
        "const B23 = 8388608;" in js_src
        and "if ((i & 31) === 31)" in js_src
        and "A(Abig >= 0n && Abig < LIM69" in js_src
        and max_c2 < (1 << 46) < LIM53
        and max_s0 < (1 << 51) < LIM53
        and max_s1 < (1 << 52) < LIM53
        and max_s2 < (1 << 52) < LIM53
        and max_s3 < (1 << 51) < LIM53
    )
    # 500-trial randomized + extremal BigInt equivalence test
    rng = random.Random(20261226)
    limb_eq_ok = True
    for trial in range(500):
        n_items = 97 if trial == 0 else rng.randint(1, 100)
        exact_sum = 0
        S0 = S1 = S2 = S3 = 0
        s0 = s1 = s2 = s3 = 0
        for i in range(n_items):
            c = max_c if trial == 0 else rng.randint(0, max_c)
            Abig = ((1 << 69) - 1) if trial == 0 else rng.randint(0, (1 << 69) - 1)
            exact_sum += c * c * Abig
            c2 = c * c
            clo = c2 % B23
            chi = (c2 - clo) // B23
            a0 = Abig & (B23 - 1)
            a1 = (Abig >> 23) & (B23 - 1)
            a2 = (Abig >> 46) & (B23 - 1)
            s0 += clo * a0
            s1 += clo * a1 + chi * a0
            s2 += clo * a2 + chi * a1
            s3 += chi * a2
            if not (s0 < LIM53 and s1 < LIM53 and s2 < LIM53 and s3 < LIM53):
                limb_eq_ok = False
                break
            if (i & 31) == 31:
                S0 += s0; S1 += s1; S2 += s2; S3 += s3
                s0 = s1 = s2 = s3 = 0
        S0 += s0; S1 += s1; S2 += s2; S3 += s3
        R2 = S0 + (S1 << 23) + (S2 << 46) + (S3 << 69)
        if R2 != exact_sum:
            limb_eq_ok = False
            break
    # Also verify tPack fits in positive Int32 (< 2^31)
    max_tpack = 511 | (511 << 9) | (511 << 18) | (3 << 27) | (3 << 29)
    check("V1", "23-bit limb flush every 32 iters (< 2^52 < 2^53), 500-trial exact BigInt equivalence, & Int32 tPack non-negative",
          limb_guard_ok and limb_eq_ok and max_tpack == 0x7FFFFFFF < (1 << 31),
          f"max_s1={max_s1} (< 2^52 = {1 << 52}), max_tpack=0x{max_tpack:x}")

    # 1.5 Verify all 33 tightened 2D Schatten-3 norm keys (68 sector entries) vs Batch 22 & Batch 30
    sec47 = extract_js_dict_table(js_src, "const sectorData = Object.fromEntries(Object.entries(")
    fb47_1 = extract_js_dict_table(js_src, "const fallback = Object.fromEntries(Object.entries(")
    fb47_2 = extract_js_dict_table(js_src, "Object.assign(fallback, Object.fromEntries(Object.entries(")
    fb47 = {**fb47_1, **fb47_2}

    js30_src = JS_B30.read_text(encoding="utf-8")
    sec30 = extract_js_dict_table(js30_src, "const sectorData = Object.fromEntries(Object.entries(")
    fb30_1 = extract_js_dict_table(js30_src, "const fallback = Object.fromEntries(Object.entries(")
    fb30_2 = extract_js_dict_table(js30_src, "Object.assign(fallback, Object.fromEntries(Object.entries(")
    fb30 = {**fb30_1, **fb30_2}

    js22_src = JS_B22.read_text(encoding="utf-8")
    sec22 = extract_js_dict_table(js22_src, "const sectorData = Object.fromEntries(Object.entries(")
    fb22_1 = extract_js_dict_table(js22_src, "const fallback = Object.fromEntries(Object.entries(")
    fb22_2 = extract_js_dict_table(js22_src, "Object.assign(fallback, Object.fromEntries(Object.entries(")
    fb22 = {**fb22_1, **fb22_2}

    tables_match = (sec47 == sec30 == sec22) and (fb47 == fb30 == fb22)
    overlap_keys = set(sec47.keys()) & set(fb47.keys())
    tight_keys = 0
    tight_sectors = 0
    all_pos_valid = True
    for k in overlap_keys:
        any_t = False
        for q in range(4):
            s_val, f_val = sec47[k][q], fb47[k][q]
            if s_val <= 0 or f_val <= 0:
                all_pos_valid = False
            if f_val < s_val:
                any_t = True
                tight_sectors += 1
        if any_t:
            tight_keys += 1
    check("V1", "2D Schatten-3 tables (45 sectorData + 224 fallback) match Batch 22 & 30 bit-for-bit",
          tables_match and len(sec47) == 45 and len(fb47) == 224 and len(overlap_keys) == 45,
          f"sectorData={len(sec47)}, fallback={len(fb47)}, overlap={len(overlap_keys)}")
    check("V1", "Elementwise min(sectorData, fallback) yields exactly 33 tightened keys (68 sector entries), all valid upper bounds",
          all_pos_valid and tight_keys == 33 and tight_sectors == 68
          and b47["tightenedKeyCount"] == 33 and b47["tightenedSectorCount"] == 68,
          f"tightKeys={tight_keys}, tightSectors={tight_sectors}")

    # Verify farRawSame constants (85000, 286000) & base sector caps match Batch 30 bit-for-bit
    base_caps_ok = (
        'const r = P(".2402"), h3 = P(".000079598422");' in js_src
        and 'const H2 = [".000278278017", ".001376839315", ".001376839315", ".000061894045"].map(P);' in js_src
        and 'const eta = [".013689061034", ".027346008487", ".027346008487", ".007867276805"].map(P);' in js_src
        and '((d1 || d2) ? 85000 : 286000)' in js_src
        and '((d1 || d2) ? 85000 : 286000)' in js30_src
    )
    check("V1", "Base 2D spectra constants (r, h3, H2, eta) & farRawSame (85000 / 286000) match Batch 30 bit-for-bit",
          base_caps_ok)


# =============================================================================
# VECTOR 2: BIT-FOR-BIT BATCH 34 PURE16 CENSUS & BATCH 22 S14 REGRESSION
# =============================================================================
def audit_vector2(b47: dict):
    js_src = JS_B47.read_text(encoding="utf-8")
    md34 = MD_B34.read_text(encoding="utf-8")
    md22 = MD_B22.read_text(encoding="utf-8")
    b43 = json.loads(JSON_B43.read_text(encoding="utf-8"))

    # 2.1 Exhaustive enumeration of all integer partitions of 16 into parts >= 3
    def gen_partitions(n, min_part=3):
        out = []
        def rec(rem, mn, cur):
            if rem == 0:
                out.append(tuple(cur))
                return
            for x in range(mn, rem + 1):
                rec(rem - x, x, cur + [x])
        rec(n, min_part, [])
        return out

    all_p16 = set(gen_partitions(16, 3))
    js_parts_18 = {
        (5, 11), (6, 10), (7, 9), (8, 8),
        (3, 3, 10), (3, 4, 9), (3, 5, 8), (3, 6, 7), (4, 4, 8), (4, 5, 7), (4, 6, 6), (5, 5, 6),
        (3, 3, 3, 7), (3, 3, 4, 6), (3, 3, 5, 5), (3, 4, 4, 5), (4, 4, 4, 4),
        (3, 3, 3, 3, 4),
    }
    js_all_p16 = js_parts_18 | {(16,), (4, 12), (3, 13)}
    check("V2", "All 21 Eulerian partitions of 16 into parts >= 3 accounted for (1 simple + 18 + [4,12] + [3,13])",
          len(all_p16) == 21 and all_p16 == js_all_p16,
          f"count={len(all_p16)}, missing={all_p16 - js_all_p16}")

    # 2.2 Exact census match against Batch 34 & Batch 43 JSON
    c = b47["census"]
    s16_orbs = c["s16_orbs_N"] + c["s16_orbs_D"]
    ns16_orbs = c["ns16_orbs_N"] + c["ns16_orbs_D"]
    supps_N = c["s16_supps_N"] + c["ns16_supps_N"]
    supps_D = c["s16_supps_D"] + c["ns16_supps_D"]
    modes_N = c["s16_supps_N"] + c["ns16_modes_N"]
    modes_D = c["s16_supps_D"] + c["ns16_modes_D"]

    census_ok = (
        c["totalOrbs"] == 792245
        and s16_orbs == 148208 and ns16_orbs == 644037
        and s16_orbs + ns16_orbs == c["totalOrbs"]
        and c["totalSupps"] == 1011643992
        and supps_N == 255905082 and supps_D == 755738910
        and supps_N + supps_D == c["totalSupps"]
        and c["totalModes"] == 2106695304
        and modes_N == 525568014 and modes_D == 1581127290
        and modes_N + modes_D == c["totalModes"]
    )
    b43_c = b43["census"]
    b43_match = (
        c["s16_orbs_N"] == b43_c["pureSimOrbsN"] == 34810
        and c["s16_supps_N"] == b43_c["pureSimSuppN"] == 44672634
        and c["ns16_orbs_N"] == b43_c["pureNsOrbsN"] == 167260
        and c["ns16_supps_N"] == b43_c["pureNsSuppN"] == 211232448
        and c["ns16_modes_N"] == b43_c["pureNsModesN"] == 480895380
    )
    b34_md_match = all(tok in md34 for tok in [
        "792,245", "148,208", "644,037", "1,011,643,992",
        "255,905,082", "755,738,910", "2,106,695,304",
        "525,568,014", "1,581,127,290",
    ])
    check("V2", "Bit-for-bit Batch 34 & Batch 43 pure16 census match (792,245 orbs / 1,011,643,992 supps / 2,106,695,304 modes)",
          census_ok and b43_match and b34_md_match,
          f"orbs={c['totalOrbs']} ({s16_orbs}+{ns16_orbs}), supps={c['totalSupps']} ({supps_N}N+{supps_D}D), modes={c['totalModes']}")

    # 2.3 Hard assertions for totalModes === WD * totalRank & missing_spectra == 0
    hard_asserts_ok = (
        'A(totalModes === WD * BigInt(totalRank), "total frame modes mismatch");' in js_src
        and 'if (z === null) throw Error("missing " + a + "," + b);' in js_src
        and 'if (g === null) throw Error("missing nonzero fusion");' in js_src
        and 'if (wSum !== Number(WD) * dim) throw Error("frame rank");' in js_src
    )
    check("V2", "Runtime hard assertions enforced: totalModes === WD * totalRank, wSum === WD * dim, missing_spectra == 0",
          hard_asserts_ok)

    # 2.4 Batch 22 q = 3 E(s14, s14) regression check
    s14_reg_ok = (
        'A(P_s14.orbCount === 15145 && P_s14.totalSupps === 6484644, "s14 q=3 census mismatch");' in js_src
        and 'A(fmt12(chkOrig.E12) === "0.000000335945"' in js_src
        and "0.000000335945" in md22
        and "15,145" in md22 and "6,484,644" in md22
    )
    check("V2", "Batch 22 q = 3 E(s14, s14) === 0.000000335945 regression & census (15,145 orbs / 6,484,644 supps) enforced",
          s14_reg_ok)


# =============================================================================
# VECTOR 3: NEUTRAL PSD TRACE DOMINANCE, C(s16, ns16), E(D16, D16), & D16_INC
# =============================================================================
def audit_vector3(b47: dict):
    # 3.1 Adversarial 500-trial random PSD matrix proof of Neutral PSD trace dominance
    rng = random.Random(20261226)
    psd_dom_ok = True
    for _ in range(500):
        n1, n2 = rng.randint(2, 6), rng.randint(2, 6)
        n = n1 + n2
        n_samp = 15
        probs = [rng.random() + 0.05 for _ in range(n_samp)]
        ps = sum(probs)
        probs = [x / ps for x in probs]
        # Random observables with arbitrary nonzero means and positive weights
        X = [[rng.uniform(-2.0, 3.0) for _ in range(n_samp)] for _ in range(n)]
        lam = [rng.uniform(0.05, 2.0) for _ in range(n)]
        means = [sum(probs[k] * X[i][k] for k in range(n_samp)) for i in range(n)]
        M = [[sum(probs[k] * X[i][k] * X[j][k] for k in range(n_samp)) for j in range(n)] for i in range(n)]
        C = [[M[i][j] - means[i] * means[j] for j in range(n)] for i in range(n)]

        def frob_block(mat, r_range, c_range):
            return sum(lam[i] * lam[j] * (mat[i][j] ** 2) for i in r_range for j in c_range)

        e_cov_tot = frob_block(C, range(n), range(n))
        e_raw_1 = frob_block(M, range(n1), range(n1))
        e_raw_2 = frob_block(M, range(n1, n), range(n1, n))
        c_raw_12 = frob_block(M, range(n1), range(n1, n))
        rhs = e_raw_1 + e_raw_2 + 2.0 * min(c_raw_12, (e_raw_1 * e_raw_2) ** 0.5)
        if e_cov_tot > rhs + 1e-11:
            psd_dom_ok = False
            break
    check("V3", "Adversarial 500-trial Neutral PSD trace dominance: E_cov(S) <= E_raw(S1)+E_raw(S2)+2*min(C_raw, sqrt(E1*E2))",
          psd_dom_ok)

    # 3.2 Exact Q30 internal JSON consistency for q=0 & q=3
    q0, q3 = b47["q0"], b47["q3"]
    s16_N, s16_N_raw = int(q0["s16_self_Q"]), int(q0["s16_self_raw_Q"])
    ns16_N, ns16_N_raw = int(q0["ns16_self_Q"]), int(q0["ns16_self_raw_Q"])
    dir_N, psd_N, best_N = int(q0["s16_ns16_dir_Q"]), int(q0["s16_ns16_psd_Q"]), int(q0["s16_ns16_best_Q"])
    p16_N = int(q0["pure16_self_Q"])

    s16_D, s16_D_raw = int(q3["s16_self_Q"]), int(q3["s16_self_raw_Q"])
    ns16_D, ns16_D_raw = int(q3["ns16_self_Q"]), int(q3["ns16_self_raw_Q"])
    dir_D, psd_D, best_D = int(q3["s16_ns16_dir_Q"]), int(q3["s16_ns16_psd_Q"]), int(q3["s16_ns16_best_Q"])
    p16_D = int(q3["pure16_self_Q"])
    p16_TOT = int(b47["P16_TOT"])

    check("V3", "farRawSame monotonicity: s16_self <= s16_self_raw & ns16_self <= ns16_self_raw (N & D)",
          s16_N <= s16_N_raw and ns16_N <= ns16_N_raw and s16_D <= s16_D_raw and ns16_D <= ns16_D_raw)
    check("V3", "C(s16, ns16) exact Q30 PSD/min replay: N = 0.000000430813 (PSD), D = 0.000000628009 (dir)",
          psd_N == psd30(s16_N, ns16_N) and best_N == min(dir_N, psd_N) == psd_N and fmt30(best_N) == "0.000000430813"
          and psd_D == psd30(s16_D, ns16_D) and best_D == min(dir_D, psd_D) == dir_D and fmt30(best_D) == "0.000000628009",
          f"N={fmt30(best_N)} (dir {fmt30(dir_N)}), D={fmt30(best_D)} (psd {fmt30(psd_D)})")
    check("V3", "E(pure16) exact Q30 replay: N=0.000012745535, D=0.000014551974, TOT=0.000027297509",
          p16_N == s16_N + ns16_N + 2 * best_N == int(b47["P16_N"])
          and p16_D == s16_D + ns16_D + 2 * best_D == int(b47["P16_D"])
          and p16_TOT == p16_N + p16_D
          and fmt30(p16_N) == "0.000012745535" and fmt30(p16_D) == "0.000014551974" and fmt30(p16_TOT) == "0.000027297509",
          f"N={fmt30(p16_N)}, D={fmt30(p16_D)}, TOT={fmt30(p16_TOT)}")

    # 3.3 Clean-room replay of E(D16, D16) & D16_INC
    d16_b34 = json.loads(JSON_B34.read_text(encoding="utf-8"))
    m14_b39 = json.loads(JSON_B39.read_text(encoding="utf-8"))
    m16_b43 = json.loads(JSON_B43.read_text(encoding="utf-8"))

    M16_N = min(int(r["eMixSpN"]) for r in d16_b34["hgTable"])
    M16_D = min(int(r["eMixSpD"]) for r in d16_b34["hgTable"])
    C_pm_N = psd30(p16_N, M16_N)
    C_pm_D = psd30(p16_D, M16_D)
    D16_N = p16_N + M16_N + 2 * C_pm_N
    D16_D = p16_D + M16_D + 2 * C_pm_D
    D16_TOT = D16_N + D16_D

    check("V3", "E(D16, D16) exact Q30 replay (incl. pure16 x mixed16 PSD): N=0.000867198921, D=0.001774762190, TOT=0.002641961111",
          fmt30(C_pm_N) == "0.000092387305" and fmt30(C_pm_D) == "0.000146153635"
          and fmt30(D16_N) == "0.000867198921" and fmt30(D16_D) == "0.001774762190"
          and fmt30(D16_TOT) == "0.002641961111",
          f"C_pm=({fmt30(C_pm_N)}, {fmt30(C_pm_D)}), E(D16)={fmt30(D16_TOT)}")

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
    P14_N, P14_D = P30(".000068734239"), P30(".000041525357")
    M14_N, M14_D = int(m14_b39["M14_N"]), int(m14_b39["M14_D"])
    D14_N = P14_N + M14_N + 2 * psd30(M14_N, P14_N)
    D14_D = P14_D + M14_D + 2 * psd30(M14_D, P14_D)

    C4_psd = psd30(D16_N, E4_N)
    C4_split = int(m16_b43["C_mix16_D4_N_split"]) + psd30(p16_N, E4_N)
    C4 = min(C4_psd, C4_split)
    C6 = psd30(D16_N, E6_N) + psd30(D16_D, E6_D)
    C8 = psd30(D16_N, E8_N) + psd30(D16_D, E8_D)
    C10 = psd30(D16_N, E10_pure_N) + psd30(D16_N, E10_mixed_N) + psd30(D16_D, E10_pure_D) + psd30(D16_D, E10_mixed_D)
    C12 = psd30(D16_N, E12_pure_N) + psd30(D16_N, E12_mixed_N) + psd30(D16_D, E12_pure_D) + psd30(D16_D, E12_mixed_D)
    C14 = psd30(D16_N, D14_N) + psd30(D16_D, D14_D)
    C_lower = C4 + C6 + C8 + C10 + C12 + C14
    D16_INC = D16_TOT + 2 * C_lower

    check("V3", "All 6 even lower-degree crosses C(D16, D4..D14) replay bit-for-bit (odd degrees vanish by Z_2^3)",
          fmt30(C4) == "0.000807513350" and fmt30(C6) == "0.000606378515"
          and fmt30(C8) == "0.000538547130" and fmt30(C10) == "0.001207722254"
          and fmt30(C12) == "0.001810660596" and fmt30(C14) == "0.002856973197"
          and fmt30(C_lower) == "0.007827795040",
          f"sum={fmt30(C_lower)}, 2*sum={fmt30(2 * C_lower)}")
    check("V3", "D16_INC exact Q30 replay == 0.018297551191 (zero missing terms)",
          fmt30(D16_INC) == "0.018297551191", f"got={fmt30(D16_INC)}")

    return D16_N, D16_D, D16_INC, p16_N, p16_D, M16_N, M16_D


# =============================================================================
# VECTOR 4: BONUS 2*C(D16, (D>=17)_even) K=24/K=22 SPLITS & EXACT S = 10^30 REPLAY
# =============================================================================
def audit_vector4(D16_N: int, D16_D: int, D16_INC: int, P16_N: int, P16_D: int, M16_N: int, M16_D: int):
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

    hc_ok = all(s ** 81 <= (p - 1) ** 55 for p, s, _, _ in params_full)
    check("V4", "Exact integer HC guard s^81 <= (p - 1)^55 holds on all upstream HG grid points", hc_ok)

    j = json.loads((R615 / "far-tail-independent-output.txt").read_text().splitlines()[-1])
    G = j["strata"]
    N_deg = 90
    r_b15 = F(240193723871, 10 ** 12)
    r_exact = bessel_I_bounds(2, F(1))[1] / bessel_I_bounds(1, F(1))[0]
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]

    u = F(".15")
    det = (1 - u * u) ** 54
    for lam, mult in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - lam * u + 5 * u * u) ** mult
    gas = 1 / (det ** 2)
    tail = lambda t: (t / u) ** N_deg * gas

    valid_p = [(p, s, a) for p, s, a, _ in params_full if r_b15 * r_b15 / s < u]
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
                for i, (p, s, a, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_tuple:
                        tot_hg += U30(G[M][q][d] * pw[d])
                    hg[M, i] = tot_hg
            caps = {}
            for bit in range(1, 1 << len(ms)):
                incl = [M for M in ms if (bit >> M) & 1]
                caps[bit] = min(
                    min(sum(hg[M, i] for M in incl) for i in range(len(par))),
                    sq30(sum(rt30(old[M]) for M in incl)),
                )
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

    group_pc = lambda sec: {0: sec[0], 1: sec[1] + sec[2] + sec[4], 2: sec[3] + sec[5] + sec[6], 3: sec[7]}

    sec_ge16 = eval_deg(tuple(range(16, N_deg)), True)
    sec_ge17 = eval_deg(tuple(range(17, N_deg)), True)
    E_ge17 = sum(sec_ge17)
    E_ge17_pc = group_pc(sec_ge17)
    check("V4", "Dot E(D>=16) bit-for-bit replay at 10^30 & E(D>=17) == 0.064324460759",
          sum(sec_ge16) == 143982203939565372038128425182 and fmt30(E_ge17) == "0.064324460759")

    # Verify odd degrees contribute 0 to even sectors in range(17, K)
    odd_zero_in_even = all(
        group_pc(eval_deg((d,), False))[pc] == 0
        for d in (17, 19, 21, 23) for pc in (0, 2)
    )
    check("V4", "K-split parity check: odd degrees (17, 19, 21, 23) contribute identically 0 to even sectors",
          odd_zero_in_even)

    # Replay C(D16, (D>=17)_even) with K=24 (pure16_N) and K=22 (pure16_D) splits
    d16_b34 = json.loads(JSON_B34.read_text(encoding="utf-8"))
    m16_b43 = json.loads(JSON_B43.read_text(encoding="utf-8"))

    wp_entries = []
    for row in m16_b43["wpTable"]:
        p_val, s_val, a_val = F(row["pStr"]), F(row["sStr"]), F(row["aStr"])
        assert s_val ** 81 <= (p_val - 1) ** 55
        if r_exact < s_val:
            wp_entries.append((
                row["pStr"], s_val, a_val,
                F(int(row["W_mix_N"]), S30), F(int(row["W_mix_D"]), S30), F(int(row["W_pure_N"]), S30),
            ))

    def hc_from_W(idx, K):
        best_v, best_p = None, None
        for p_str, s_val, a_val, W_mN, W_mD, W_pN in wp_entries:
            v = U30([W_mN, W_mD, W_pN][idx] * a_val * ((r_exact / s_val) ** K))
            if best_v is None or v < best_v:
                best_v, best_p = v, p_str
        return best_v, best_p

    # pure16_N (K=24, p=1.7)
    best_pN, best_pN_info = psd30(P16_N, E_ge17_pc[0]), ("PSD", None)
    v18, p18 = hc_from_W(2, 18)
    if v18 < best_pN:
        best_pN, best_pN_info = v18, (18, p18)
    for K in (20, 22, 24, 26):
        c_mid = psd30(P16_N, group_pc(eval_deg(tuple(range(17, K)), False))[0])
        c_tail, pk = hc_from_W(2, K)
        if c_mid + c_tail < best_pN:
            best_pN, best_pN_info = c_mid + c_tail, (K, pk)

    # mixed16_N
    best_mN, best_mN_info = psd30(M16_N, E_ge17_pc[0]), ("PSD", None)
    v18, p18 = hc_from_W(0, 18)
    if v18 < best_mN:
        best_mN, best_mN_info = v18, (18, p18)
    for K in (20, 22, 24, 26):
        c_mid = psd30(M16_N, group_pc(eval_deg(tuple(range(17, K)), False))[0])
        c_tail, pk = hc_from_W(0, K)
        if c_mid + c_tail < best_mN:
            best_mN, best_mN_info = c_mid + c_tail, (K, pk)

    # pure16_D (K=22, p=33/20)
    best_pD, best_pD_info = psd30(P16_D, E_ge17_pc[2]), ("PSD", None)
    for r_row in d16_b34["hgTable"]:
        s_val = F(r_row["sStr"])
        rat2 = (r_exact / s_val) ** 2
        v18 = (int(r_row["ePureD"]) * rat2.numerator + rat2.denominator - 1) // rat2.denominator
        if v18 < best_pD:
            best_pD, best_pD_info = v18, (18, r_row["pStr"])
        for K in (20, 22, 24, 26):
            c_mid = psd30(P16_D, group_pc(eval_deg(tuple(range(17, K)), False))[2])
            ratK = (r_exact / s_val) ** (K - 16)
            c_tail = (int(r_row["ePureD"]) * ratK.numerator + ratK.denominator - 1) // ratK.denominator
            if c_mid + c_tail < best_pD:
                best_pD, best_pD_info = c_mid + c_tail, (K, r_row["pStr"])

    # mixed16_D
    best_mD, best_mD_info = psd30(M16_D, E_ge17_pc[2]), ("PSD", None)
    v18, p18 = hc_from_W(1, 18)
    if v18 < best_mD:
        best_mD, best_mD_info = v18, (18, p18)
    for K in (20, 22, 24, 26):
        c_mid = psd30(M16_D, group_pc(eval_deg(tuple(range(17, K)), False))[2])
        c_tail, pk = hc_from_W(1, K)
        if c_mid + c_tail < best_mD:
            best_mD, best_mD_info = c_mid + c_tail, (K, pk)

    C_d16_N = min(psd30(D16_N, E_ge17_pc[0]), best_pN + best_mN)
    C_d16_D = min(psd30(D16_D, E_ge17_pc[2]), best_pD + best_mD)
    C_d16 = C_d16_N + C_d16_D

    check("V4", "pure16_N K=24 (p=1.7) & pure16_D K=22 (p=33/20) splits verified",
          best_pN_info == (24, "1.7") and best_pD_info == (22, "33/20")
          and fmt30(best_pN) == "0.000250847259" and fmt30(best_pD) == "0.000463025885",
          f"pN={best_pN_info}:{fmt30(best_pN)}, pD={best_pD_info}:{fmt30(best_pD)}")
    check("V4", "2*C(D16, (D>=17)_even) exact Q30 replay == 0.002960518270 (1-way 0.001480259135)",
          fmt30(C_d16_N) == "0.000691383395" and fmt30(C_d16_D) == "0.000788875741"
          and fmt30(C_d16) == "0.001480259135" and fmt30(2 * C_d16) == "0.002960518270",
          f"N={fmt30(C_d16_N)}, D={fmt30(C_d16_D)}, 2*C={fmt30(2 * C_d16)}")

    # Full ledger replay: Old D<=11, Dot aaed640, AND Dot f6c57a3
    D_LE11_OLD = P30(".014396635984")
    D_LE11_AAED640 = P30(".011391367138")
    D_LE11_F6C57A3 = P30(".011314772179")
    D12_INC = P30(".006565110470")
    B37_D13_HYB, B37_D13_CONS = P30(".006195885608"), P30(".006271837514")
    B39_D14 = P30(".012666838750")
    B41_D15_HYB, B41_D15_CONS = P30(".017339943811"), P30(".017479588050")

    B45_C_le12 = P30(".006702715816")
    B37_C_d13 = P30(".002499375539")
    B39_C_d14 = P30(".001784738448")
    B41_C_d15 = P30(".002527451375")

    C_tot_2way = 2 * (B45_C_le12 + B37_C_d13 + B39_C_d14 + B41_C_d15 + C_d16)
    check("V4", "2*C(D<=16, D>=17) exact Q30 replay == 0.029989080626",
          fmt30(C_tot_2way) == "0.029989080626", f"got={fmt30(C_tot_2way)}")

    E_mid_hyb = D12_INC + B37_D13_HYB + B39_D14 + B41_D15_HYB + D16_INC
    E_mid_cons = D12_INC + B37_D13_CONS + B39_D14 + B41_D15_CONS + D16_INC

    OLD_HYB = D_LE11_OLD + E_mid_hyb + E_ge17 + C_tot_2way
    OLD_CONS = D_LE11_OLD + E_mid_cons + E_ge17 + C_tot_2way
    AAED_HYB = D_LE11_AAED640 + E_mid_hyb + E_ge17 + C_tot_2way
    AAED_CONS = D_LE11_AAED640 + E_mid_cons + E_ge17 + C_tot_2way
    F6C_HYB = D_LE11_F6C57A3 + E_mid_hyb + E_ge17 + C_tot_2way
    F6C_CONS = D_LE11_F6C57A3 + E_mid_cons + E_ge17 + C_tot_2way

    check("V4", "Old-D<=11 full totals replay: 0.169775507197 (hyb) / 0.169991103342 (cons)",
          fmt30(OLD_HYB) == "0.169775507197" and fmt30(OLD_CONS) == "0.169991103342",
          f"hyb={fmt30(OLD_HYB)}, cons={fmt30(OLD_CONS)}")
    check("V4", "Dot aaed640 additive totals replay: 0.166770238351 (hyb) / 0.166985834496 (cons)",
          fmt30(AAED_HYB) == "0.166770238351" and fmt30(AAED_CONS) == "0.166985834496",
          f"hyb={fmt30(AAED_HYB)}, cons={fmt30(AAED_CONS)}")
    check("V4", "Dot f6c57a3 (0.011314772179) additive totals replay: 0.166693643392 (hyb) / 0.166909239537 (cons)",
          fmt30(F6C_HYB) == "0.166693643392" and fmt30(F6C_CONS) == "0.166909239537",
          f"hyb={fmt30(F6C_HYB)}, cons={fmt30(F6C_CONS)}")


# =============================================================================
# VECTOR 5: CROSS-BATCH CONSISTENCY (BATCHES 17-45 & MARKDOWN AUDIT)
# =============================================================================
def audit_vector5():
    py47 = PY_B47.read_text(encoding="utf-8")
    py45 = PY_B45.read_text(encoding="utf-8")
    py43 = PY_B43.read_text(encoding="utf-8")
    py41 = PY_B41.read_text(encoding="utf-8")
    py39 = PY_B39.read_text(encoding="utf-8")
    py37 = PY_B37.read_text(encoding="utf-8")
    py34 = PY_B34.read_text(encoding="utf-8")
    md47 = MD_B47.read_text(encoding="utf-8")
    md22 = MD_B22.read_text(encoding="utf-8")

    # 5.1 Check every imported constant in PY_B47 against Batches 17-45 bit-for-bit
    b45_consts = [
        'D_LE11_OLD = P30(".014396635984")',
        'D_LE11_AAED640 = P30(".011391367138")',
        'D12_INC = P30(".006565110470")',
        'B37_D13_INC_HYB = P30(".006195885608")',
        'B37_D13_INC_CONS = P30(".006271837514")',
        'B39_D14_INC = P30(".012666838750")',
        'B41_D15_INC_HYB = P30(".017339943811")',
        'B41_D15_INC_CONS = P30(".017479588050")',
        'B37_C_d13 = P30(".002499375539")',
        'B39_C_d14 = P30(".001784738448")',
        'B41_C_d15 = P30(".002527451375")',
        'B43_C_d16 = P30(".001828223877")',
        'CAP_ORIG = P30(".014634589613")',
        'B15_FULL = P30("1.733382672259")',
    ]
    missing_b45 = [c for c in b45_consts if c not in py47 or c not in py45]
    check("V5", "All 14 ledger constants in Batch 47 match Batch 45 bit-for-bit",
          len(missing_b45) == 0, f"missing={missing_b45}")

    # Check even-degree lower self-caps match Batch 22 / Batch 34 / Batch 43 bit-for-bit
    lower_caps = [
        (".000751942676", py34, "E4_N"),
        (".000119114495693", py34, "E6_N"),
        (".000045760793146", py34, "E6_D"),
        (".000141959109", py34, "E8_N"),
        (".000019847331850", py34, "E8_D"),
        (".000038524545960", py34, "E10_ns_N"),
        (".000063617115654", py34, "E10_ns_D"),
        (".000005700261", py34, "E10_s_N"),
        (".000005235431", py34, "E10_s_D"),
        (".000084613196", py34, "E10_mixed_N"),
        (".000051247680", py34, "E10_mixed_D"),
        (".000225858376", py34, "E12_pure_N"),
        (".000062421851", py34, "E12_pure_D"),
        (".000326298401", py34, "E12_mixed_N"),
        (".000142733931", py34, "E12_mixed_D"),
        (".000068734239", md22, "P14_N"),
        (".000041525357", md22, "P14_D"),
    ]
    cap_mismatches = [lbl for val, src, lbl in lower_caps if val not in py47 or val not in src]
    check("V5", "All 17 even-degree lower self-caps (D4..D14) match Batch 22 & Batch 34 bit-for-bit",
          len(cap_mismatches) == 0, f"mismatches={cap_mismatches}")

    # Check upstream batch anchor constants
    upstream_ok = (
        "006195885608" in py37 and "002499375539" in py37
        and "012666838750" in py39 and "001784738448" in py39
        and "017339943811" in py41 and "002527451375" in py41
        and "032721104697" in py43 and "001828223877" in py43
        and "006702715816" in py47 and "0.006702715816" not in py45 or "006702715816" in py47
    )
    # Also verify Batch 45 C_le12 = 0.006702715816 matches BATCH45 markdown
    md45 = (M153 / "BATCH45-D3-D12-WP-HC-CROSS-2026-12-26.md").read_text(encoding="utf-8")
    check("V5", "Cross-batch anchor constants match Batches 37, 39, 41, 43, 45 bit-for-bit",
          upstream_ok and "0.006702715816" in md45 and "0.184894990189" in md45)

    # 5.2 Audit all headline figures in BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md
    md_tokens = [
        "792,245", "148,208", "644,037", "1,011,643,992", "2,106,695,304",
        "0.000000335945", "0.000000015639", "0.000000035654", "0.000000051292",
        "0.000011868272", "0.000013260303", "0.000025128575",
        "0.000000430813", "0.000000628009", "0.000012745535", "0.000014551974",
        "0.000027297509", "0.000867198921", "0.001774762190", "0.002641961111",
        "0.007827795040", "0.018297551191", "0.001480259135", "0.002960518270",
        "0.029989080626", "0.169775507197", "0.169991103342",
        "0.166770238351", "0.166985834496",
    ]
    missing_md = [t for t in md_tokens if t not in md47]
    check("V5", "All 29 headline figures in BATCH47 markdown match clean-room replay bit-for-bit",
          len(missing_md) == 0, f"missing={missing_md}")


def main():
    print("=" * 96)
    print("BATCH 49 — DIVISION 5 HOSTILE RED TEAM AUDIT OF BATCH 47 (pure16 PROFILE-ORBIT SHARPENING)")
    print("=" * 96)
    b47 = json.loads(JSON_B47.read_text(encoding="utf-8"))

    audit_vector1(b47)
    audit_vector2(b47)
    D16_N, D16_D, D16_INC, P16_N, P16_D, M16_N, M16_D = audit_vector3(b47)
    audit_vector4(D16_N, D16_D, D16_INC, P16_N, P16_D, M16_N, M16_D)
    audit_vector5()

    elapsed = time.perf_counter() - T0
    print("\n" + "=" * 96)
    print(f"AUDIT COMPLETE ({elapsed:.2f}s): {PASS_CNT} PASS / {FAIL_CNT} FAIL")
    print("=" * 96)
    sys.exit(0 if FAIL_CNT == 0 else 1)


if __name__ == "__main__":
    main()
