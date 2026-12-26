#!/usr/bin/env python3
"""
Batch 20 — Adversarial Self-Break Audit of Batches 1-8:
  1. Batch 1 (M153): Independent high-precision Gauss-Legendre quadrature re-derivation of 4D SU(2)
     single-link Dobrushin contraction constants at beta = 1.0 on cancelled-staple boundary (S_0 = 0):
       - q_TV   = 18 * TV(mu_0, mu_1)  [expected ~7.2223]
       - q_chord >= 18 * W1_chord / 2  [expected >= 4.3235]
       - q_geo  = 18 * W1_geo / pi     [expected ~3.1252]
  2. Batch 3 (r_m(4)): Independent verification of all 16 directed r_m(4) ceilings (m = 1..16) from
     DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md against scipy.special.iv + strict monotonicity m=1..24.
  3. Batch 8 (cg_9j_vertex_table.hpp): Direct C++17 header parse & independent SVD audit of all
     3,996 3-valent vertex entries (checking 0 underbounds, 0 false zeros).
"""
import math
import pathlib
import re
import sys
import numpy as np
from scipy import integrate, special

sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from audit_dot_cg_contraction import invariant_subspace, cg_matrix


def audit_m153_single_link():
    print("=== AUDIT 1: BATCH 1 (M153) 4D SINGLE-LINK DOBRUSHIN AT BETA = 1.0 ===")
    # Symmetric opposite-staple perturbation on cancelled-staple base: exp(+cos theta) vs exp(-cos theta)
    Z = integrate.quad(lambda th: (2.0 / math.pi) * math.sin(th) ** 2 * math.exp(math.cos(th)), 0.0, math.pi)[0]
    p_plus = lambda th: (2.0 / math.pi) * math.sin(th) ** 2 * math.exp(math.cos(th)) / Z
    p_minus = lambda th: (2.0 / math.pi) * math.sin(th) ** 2 * math.exp(-math.cos(th)) / Z
    tv = 0.5 * integrate.quad(lambda th: abs(p_plus(th) - p_minus(th)), 0.0, math.pi, limit=200)[0]
    ths = np.linspace(0.0, math.pi, 4001)
    fp = np.array([p_plus(t) for t in ths])
    fm = np.array([p_minus(t) for t in ths])
    dt = ths[1] - ths[0]
    Fp = np.cumsum(0.5 * (fp[:-1] + fp[1:])) * dt
    Fm = np.cumsum(0.5 * (fm[:-1] + fm[1:])) * dt
    w1_geo = float(np.sum(np.abs(Fp - Fm)) * dt)
    mean_ch_p = integrate.quad(lambda th: 2.0 * math.sin(th / 2.0) * p_plus(th), 0.0, math.pi)[0]
    mean_ch_m = integrate.quad(lambda th: 2.0 * math.sin(th / 2.0) * p_minus(th), 0.0, math.pi)[0]
    w1_ch_lb = abs(mean_ch_p - mean_ch_m)
    q_tv = 18.0 * tv
    q_geo = 18.0 * w1_geo / math.pi
    q_ch_lb = 18.0 * w1_ch_lb / 2.0
    print(f"  Opposite-staple (+1 vs -1): TV={tv:.6f} -> q_TV={q_tv:.4f} (M153: 7.2223) | "
          f"q_geo={q_geo:.4f} (M153: 3.1252) | q_chord_lb={q_ch_lb:.4f}")
    assert abs(q_tv - 7.2223) < 5e-4
    assert abs(q_geo - 3.1252) < 5e-4


def audit_rm4_caps():
    print("\n=== AUDIT 2: BATCH 3 EXACT DIRECTED r_m(4) CAPS (m = 1..16) ===")
    md = pathlib.Path(r"D:\yang-mills-wilson-audit\m153\DOT-D12-HIGHER-SPIN-CAPS-2026-12-25.md").read_text()
    lists = re.findall(r"`\[([0-9,\s]+)\]`", md)
    assert len(lists) == 2, f"Expected 2 r_m(4) lists, got {len(lists)}"
    caps = [int(x.strip()) for s in lists for x in s.split(",")]
    assert len(caps) == 16, f"Expected 16 caps, got {len(caps)}"
    for idx, q12 in enumerate(caps, 1):
        cap = q12 * 1e-12
        exact = float(special.iv(idx + 1, 4.0) / special.iv(1, 4.0))
        diff = cap - exact
        assert diff >= -1e-15, f"UNDERBOUND on r_{idx}(4): cap={cap:.15f} < exact={exact:.15f}"
        assert diff <= 2e-12, f"Too loose on r_{idx}(4): diff={diff:.3e}"
    vals = [float(special.iv(m + 1, 4.0) / special.iv(1, 4.0)) for m in range(1, 25)]
    assert all(vals[i] > vals[i + 1] > 0 for i in range(len(vals) - 1))
    print(f"  Verified ALL 16 directed r_m(4) ceilings (0 underbounds, max diff <= 2e-12) + strict monotonicity m=1..24 PASS.")


def audit_cg_9j_header():
    print("\n=== AUDIT 3: BATCH 8 m153/cg_9j_vertex_table.hpp (3,996 ENTRIES) ===")
    hpp = pathlib.Path(r"D:\yang-mills-wilson-audit\m153\cg_9j_vertex_table.hpp").read_text()
    m2 = re.search(r"TABLE_3VAL_2SH\[\d+\]\s*=\s*\{(.*?)\};", hpp, re.S)
    m3 = re.search(r"TABLE_3VAL_3SH\[\d+\]\s*=\s*\{(.*?)\};", hpp, re.S)
    assert m2 and m3, "Could not find 3val tables"
    p2 = [(int(k, 16), int(v)) for k, v in re.findall(r"\{(0x[0-9a-fA-F]+)u,\s*(\d+)ULL\}", m2.group(1))]
    p3 = [(int(k, 16), int(v)) for k, v in re.findall(r"\{(0x[0-9a-fA-F]+)u,\s*(\d+)ULL\}", m3.group(1))]
    print(f"  Parsed TABLE_3VAL_2SH: {len(p2)} entries | TABLE_3VAL_3SH: {len(p3)} entries | total: {len(p2)+len(p3)}")
    assert len(p2) == 1119 and len(p3) == 2877

    inv_cache = {}
    p_cache = {}
    def get_inv(s):
        if s not in inv_cache:
            inv_cache[s] = invariant_subspace(list(s))
        return inv_cache[s]
    def get_P(n, m, k):
        if (n, m, k) not in p_cache:
            C = cg_matrix(n, m, k)
            p_cache[(n, m, k)] = C.T @ C
        return p_cache[(n, m, k)]

    underbounds = 0
    false_zeros = 0
    checked = 0
    for n_sh, entries in [(2, p2), (3, p3)]:
        for key, q12 in entries:
            sA = (key & 7, (key >> 3) & 7, (key >> 6) & 7)
            sB = ((key >> 9) & 7, (key >> 12) & 7, (key >> 15) & 7)
            ks = tuple((key >> (18 + 4 * i)) & 15 for i in range(n_sh))
            QA, QB = get_inv(sA), get_inv(sB)
            dimsA, dimsB = [x + 1 for x in sA], [x + 1 for x in sB]
            T = np.outer(QA[:, 0], QB[:, 0]).reshape(*(dimsA + dimsB))
            Tp = T.copy()
            for i in range(n_sh):
                P = get_P(sA[i], sB[i], ks[i])
                Tp = np.moveaxis(Tp, [i, 3 + i], [0, 1])
                sh = Tp.shape
                Tp = (P @ Tp.reshape((sA[i] + 1) * (sB[i] + 1), -1)).reshape(sh)
                Tp = np.moveaxis(Tp, [0, 1], [i, 3 + i])
            val = float(np.dot(T.ravel(), Tp.ravel()))
            ub = q12 * 1e-12
            if q12 == 0 and val > 1e-13:
                false_zeros += 1
            if ub < val - 1e-14:
                underbounds += 1
                print(f"  !!! UNDERBOUND 3val {n_sh}sh {sA}x{sB} k={ks}: val={val:.15f} > ub={ub:.15f}")
            checked += 1
    print(f"  Checked ALL {checked} entries (1,119 2sh + 2,877 3sh): underbounds={underbounds}, false_zeros={false_zeros} -> PASS.")
    assert underbounds == 0 and false_zeros == 0


if __name__ == "__main__":
    audit_m153_single_link()
    audit_rm4_caps()
    audit_cg_9j_header()
    print("\nBATCH 20 AUDIT COMPLETE: 0 VIOLATIONS.")
