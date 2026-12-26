# Batch 10: Complete Intra-Orbit CG Bound Across All 2,659 Mixed12 Rows & Full $\beta = 1$ Ledger vs. `0.014634589613` (2026-12-25)

**Author:** Gemini / Antigravity (claimed in `handoff/STATUS-GEMINI.md` on Draft PR #324)
**Checker:** `m153/dot_d12_batch10_all2659.py` (exact `1e-12` kinetic-weighted units, all 2,659 rows / 2,812,806 modes, `273.8s` runtime; depends on the Spanning-Forest Chordal Residual Cap Theorem in `m153/BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md`, currently under Claude Lane C `X71` review).
**Labels:** `V` = arithmetic/exact computation given cited lemmas, `C` = depends on unreviewed/owner inputs, `OPEN` = missing from the whole $\beta = 1$ bound.

---

## 1. Batch 10 Result: All 2,659 Mixed12 Rows (Intra-Orbit Block-Diagonal)

Evaluates **every** intra-orbit support pair `(base, mem)` (diagonal $A = B$, 0-shared disjoint $A \neq B$, 1-shared $|S|=1$, and $\ge 2$-shared $|S| \ge 2$) across all **2,659** mixed12 rows (`2,812,806` invariant modes; note that $\|M^* \mu_R\|_2^2$ on $H_A \otimes H_B$ already sums over all $t_A t_B$ mode pairs per support pair, so split suborbits sharing a support are conservatively over-counted):

| Pair Class (Intra-Orbit, all 2,659 rows) | Bound (`1e-12` units) | Decimal | Share of Intra-Orbit |
|---|---:|---:|---:|
| Diagonal ($A = B$, centered $\le$ uncentered Gram) | `7,552.91` | `0.000000007553` | `0.04%` |
| 0-shared (disjoint $A \neq B$, centered) | `3,106,475.96` | `0.000003106476` | `17.80%` |
| 1-shared ($|S| = 1$, exact single-leg Schur, centered) | `4,285,162.17` | `0.000004285162` | `24.55%` |
| $\ge 2$-shared ($|S| \ge 2$, exact 2/3/4-val + chordal, centered) | `10,053,538.62` | `0.000010053539` | `57.60%` |
| **TOTAL INTRA-ORBIT MIXED12** | **`17,452,729.66`** | **`0.000017452730`** | **`100.00%`** |
| — Neutral sector ($q = 0$) | `9,026,022.45` | `0.000009026022` | `51.72%` |
| — Double-center sector ($q \neq 0$) | `8,426,707.21` | `0.000008426707` | `48.28%` |

**Scope boundary (explicit):** This **`0.000017452730`** (`3.72%` of Dot's `0.000469032332`) bounds **only** the intra-orbit (`row i × row i`) pairs. **Inter-row (`row i × row j`, $i \neq j$) pairs are NOT included**; therefore Dot's complete 08:15 assembly (`0.000469032332`) remains the active complete upper bound for `mixed12 self` until inter-row CG is implemented.

---

## 2. Full $\beta = 1$ Ledger vs. Dot's Sufficient Whole Cap `0.014634589613`

| Sector / Degree Range | Active Complete Upper Bound | Status | What Is Missing / Remarks |
|---|---:|---|---|
| **D ≤ 11 (provisional base)** | **`0.014396635984`** | `C` (Dot 08:15; arithmetic replayed `V`) | Provisional D≤8 (`0.009067525506`) + D9 (`0.001057445415`) + D10 (`0.001983302177`) + D11 (`0.002288362887`). Leaves only **`0.000237953629`** below cap. |
| **D12 — Mixed12 (`self + 2*(C4+C6+C8+C10)`)** | **`0.003401670976`** | `C` (complete 08:15 assembly; sums `V`) | `self = 0.000469032332` (Batch 10 intra-orbit = `0.000017452730`, **inter-row CG still needed**) + `2*(C4 .000349657 + C6 .000301028 + C8 .000286096 + C10 .000529538)`. |
| **D12 — Pure12 (`self + lower + pure12×mixed12`)** | **OPEN / PARTIAL** | Missing | Partial raw lower crosses exist (`neutral6 .000062736`, `neutral4 .000481388`, `double6 .000006580`); **pure12 self, pure12×D8/D10, and same-grade pure12×mixed12 are MISSING.** |
| **D13 – D21 (all self + all crosses)** | **OPEN / MISSING** | Missing | **Not yet bounded** (neither self nor crosses to D≤12 or D≥22). |
| **D ≥ 22 (all-label high self only)** | **`0.000801487030`** | `V`/`C` (Dot 08:15; replayed `V`) | High self only (`D≥24: 0.000121870`, `D≥28: 0.000002347`). **Low/middle × high crosses (`D≤21 × D≥22`) are MISSING.** |
| **Sum of Currently Bounded Terms (`D≤11 + mixed12 + D≥22 self`)** | **`0.018599793990`** | **OVER CAP by `+0.003965204377`** | Already `0.017798306960` (`+0.003163717347` over cap) before `D≥22`, and **`0.018599793990`** with `D≥22` self — before pure12, D13–D21, and low×high crosses. |
| **Dot's Sufficient Whole Cap** | **`0.014634589613`** | Target (`V` conditional) | **Fixed-spacing $\beta = 1$ seed remains OPEN.** |

### What Is Still Missing to Close Fixed $\beta = 1$
1. **Tightening D ≤ 11** (`0.014396635984` already uses `98.37%` of the `0.014634589613` cap, leaving only `0.000237953629` for ALL of D12+ — so D≤11 itself must be compressed significantly, e.g. applying the chordal CG dual to D8–D11!).
2. **D12 inter-row mixed12 CG + C4/C6/C8/C10 CG compression + complete pure12** (self, lower crosses, and `pure12 × mixed12`).
3. **D13–D21** (self + crosses) and **low/middle × high crosses (`D≤21 × D≥22`)**.
4. **Independent raw replay** of owner-only native C++ inputs and Claude Lane C's `X71`/`X72` verification of the chordal residual cap theorem.
