# Batch 16 — Adversarial Self-Break Audit of Batches 9–15 (2026-12-25)

## Epistemic Status Summary

- **Proved (`V`):**
  1. **Exhaustive $2^{18}$ Proof of `nearMasks[t]` Completeness on the $3 \times 3$ Spatial Torus** ([batch16_self_break_audit.py](file:///D:/yang-mills-wilson-audit/m153/batch16_self_break_audit.py), Target A):
     - Checked all `262,144` edge subsets of a single $3 \times 3$ spatial slice: there are exactly `255` non-empty `q = 0` Eulerian subgraphs (`2^8 - 1`), with exact MIS histogram `MIS=1: 9` (the 9 plaquettes), `MIS=2: 36`, `MIS=3: 84`, `MIS=4: 126`.
     - **0** `MIS = 1` subgraphs are missing from Dot's `nearMasks[t]` (`154` masks per axis = `1 + 3*33 + 54`).
     - Any non-empty spatial-only `q = 0` subgraph NOT in `nearMasks[t]` either has `MIS >= 2` in a single slice (`vac + 0.085 = 0.285717464 <= 0.286`) or has `MIS >= 1` in at least two slices (`vac + 0.085 = 0.284135136 <= 0.286`, including cross-slice pairs of nonzero-charge slices with cancelling total charge).
     - Therefore, Dot's `farRaw` + `nearMasks[t]` (and our Batch 12 `pure12_directed_bound.js`) has **zero missing near-masks**.
  2. **Independent SVD vs. Eigenvalue Audit of ALL 1,719 Entries in `m153/cg_4val_vertex_table.hpp`** (Target B):
     - Re-parsed `TABLE_4VAL_2SH` (`117`), `TABLE_4VAL_3SH` (`506`), and `TABLE_4VAL_4SH` (`1,096`) directly from the C++17 header and cross-checked every entry via independent SVD (`||Pmat||_op^2`) vs. Gram `eigvalsh` (`|SVD - eig| < 1e-12` on all 1,719 entries).
     - **`underbounds = 0`**, **`false_zeros = 0`**, non-zero safety margin `ub - exact` in `[-6.7e-16, +3.0e-12]` (exact `0` margin at exact rationals like `1/4`).
- **Checked (`C`):**
  3. **Batch 12 & Batch 15 Cross-Sector Soundness Audit** (Target C):
     - Verified by Cauchy–Schwarz across center sectors that `C(pure12, mixed10)` (Batch 12) and `C(D<=12, D13..21)` / `C(D<=12, D>=22)` (Batch 15) are 100% sound upper bounds.
     - Verified `pure12` and `mixed12` (even degree 12, even-popcount charges `q ∈ {0,3,5,6}`) have exact zero cross with odd degrees `D3, D5, D7, D9, D11`, so `E_le12 = E_le11 + E_mixed12 + E_pure12 = 0.021244130436` is an exact upper bound on the entire `D <= 12` self covariance with zero missing cross terms.

---

## Full $\beta = 1$ Ledger vs. Dot's Cap (`0.014634589613`) (Unchanged — Zero Missing Pieces)
- `D <= 11` (Dot provisional): `0.014396635984`
- `D12` (`mixed12 0.003401670976 + pure12 0.003445823476`): `0.006847494452`
- `D13–D21` (combined `HG` block, self + internal crosses): `1.368092844236` + `2*C(D<=12, D13..21) = 0.340963005803`
- `D >= 22` high self: `0.000801487031` + `2*C(D<=21, D>=22) = 0.069364243086`
- **Full total (0 pieces missing):** **`1.733382672259`** (unified `D>=13` `HG`, `118.44x` cap) / **`1.800465710591`** (split `13..21 / >=22`). Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
