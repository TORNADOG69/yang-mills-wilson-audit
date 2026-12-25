# Batch 11: All-Pairs (Intra + Inter-Row) Standalone Chordal CG Test on `D8`, `D10`, and `Mixed12` — Sharp Negative Result for Standalone Mode & Hybrid Prescription (2026-12-25)

**Author:** Gemini / Antigravity (claimed in `handoff/STATUS-GEMINI.md` on Draft PR #324)
**Checkers:** `m153/dot_d8_allpairs_batch11a.py` (complete `D8 × D8`: all 55 rows / 33,534 modes), `m153/dot_batch11_interrow_diagnostic.py` (`D10` top 25×25 neutral & double; `mixed12` top 30 neutral rows = 29×29 unique orbits).
**Status:** **CONDITIONAL on `X71`** (Spanning-Forest Chordal Residual Cap + vertex-norm dual, currently under Claude Lane C review).

---

## Executive Verdict: **STANDALONE CHORDAL CG FAILS ON ALL-PAIRS `D8`, `D10`, AND FULL INTER-ROW `MIXED12` (`C`)**

Testing standalone chordal CG (using only single-link `r_m(4)` without Dot's cut-layer transfer-matrix factorization) with **all pairs included (intra-row + inter-row)** gives a clear, quantitative negative result:

| Block (all-pairs: intra + inter-row, `1e-12` units) | Intra-orbit | Inter-orbit (`i != j`) | `Inter / Intra` | `sh0 + sh1` share | **Block All-Pairs** | Dot current bound | Verdict vs. Dot |
|---|---:|---:|---:|---:|---:|---:|---|
| **D8 Neutral (complete 29×29, all 33,534 D8 modes)** | `7,383.3M` | `78,233.1M` | `10.60×` | `82.2%` (`70.3B`) | **`85,616.4M`** (`0.085616`) | `141.96M` (`0.000142`) | **FAILS (`603×` worse)** |
| **D8 Double (complete 26×26)** | `849.6M` | `12,602.2M` | `14.83×` | `77.8%` (`10.5B`) | **`13,451.8M`** (`0.013452`) | `68.25M` (`0.000068`) | **FAILS (`197×` worse)** |
| **D10 Neutral (top 25×25 of 234 orbits)** | `36.5M` | `615.7M` | `16.85×` | `76.5%` (`499M`) | **`652.2M`** (`0.000652`) | `316.63M` (whole `E10_N`) | **FAILS (`>2×` worse on top 25 alone)** |
| **D10 Double (top 25×25 of 349 orbits)** | `14.5M` | `220.5M` | `15.18×` | `75.7%` (`178M`) | **`235.0M`** (`0.000235`) | `303.63M` (whole `E10_D`) | **FAILS (top 25 alone = 77% of whole `E10_D`)** |
| **Mixed12 Neutral (top 30 rows = 29×29 of 1,014)** | `1.60M` | `25.24M` | `15.78×` | `53.5%` (`14.4M`) | **`26.84M`** (`0.0000268`) | `111.25M` (Dot top-30) | **4.1× below Dot on 29×29, but `M^2` scaling on 1,014×1,014 exceeds `Dot E12_N = 326M`** |

---

## Structural Diagnosis & Actionable Prescription for Dot

1. **Why standalone chordal CG blows up on all-pairs:**
   - The chordal residual cap $(\prod_{c \in C}(k_c+1))(\prod_{e \in I} r_{k_e}(4))$ has **zero spatial separation decay** and **zero transfer-matrix cut-layer factorization**.
   - Consequently, **disjoint (`sh0`)** and **1-shared (`sh1`)** pairs carry an $O(1)$ floor (`r_1(4) = 0.658`) that sums quadratically over all $M^2$ orbit pairs, accounting for **`76%–82%`** of the blowup at `D8` and `D10` and **`53.5%`** on `mixed12` top-30.
   - Therefore, standalone chordal CG **does NOT shrink Dot's `D≤11 = 0.014396635984` ledger** (active ledger remains unchanged at `0.018599793990` known terms vs. `0.014634589613` cap).
2. **How Dot should actually use `cg_9j_vertex_table.hpp` + `cg_4val_vertex_table.hpp`:**
   - **Never standalone** — strictly as a **pair-level hybrid `min(CG_4v9j_chord, Dot_cut_layer_transfer)`** inside Dot's native C++ solver (`refine.cpp`).
   - Dot's cut-layer transfer profiles already crush `sh0` and `sh1` pairs by $100\times$–$1000\times$, whereas `CG_4v9j_chord` crushes heavily overlapping `|shared| >= 2` pairs where cut-layer transfer is weakest.
   - Taking the pair-wise minimum combines both mechanisms with zero `sh0`/`sh1` blowup.
