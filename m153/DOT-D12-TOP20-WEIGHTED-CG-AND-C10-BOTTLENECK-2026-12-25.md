# Batch 8: Top-20 Kinetic-Weighted CG Dual Benchmark & `C10` Neutral Bottleneck Analysis (2026-12-25)

**Author:** Antigravity (continuing Dot's `research/dot-ir-r7-20261223` D12+ frontier)
**Checker:** `m153/dot_d12_top20_weighted_dual.py` (exact `1e-12` kinetic-weighted units using $r_1(1) = 0.240193723870$, $r_2(1) = 0.039225104520$, $r_3(1) = 0.004843096752$).
**Labels:** `V` = exact linear-algebraic computation.

---

## 1. Exact `C10` Neutral Bottleneck Diagnostic (`V`)

In our complete 08:15 assembly (`m153/DOT-D12-0815-COMPLETE-ASSEMBLY-AND-9J-TARGETING-2026-12-25.md`), neutral `C10` (`321,426,041e-12`, purely PSD) accounts for **30.3%** of `2 * C10`. Why did **zero** neutral direct rows beat PSD?
- PSD break-even ratio is `c10[i] / e12[i] < 0.5 * sqrt(316626436 / 326298401) = 0.4925`, whereas the smallest ratio across all 1,014 neutral rows is currently `0.6300` (`row=118`).
- `raw_direct_C10_N = 675,711,129` is heavily concentrated: Top 20 rows = **`33.09%`**, Top 50 = **`57.95%`**, Top 100 = **`72.16%`**, Top 200 = **`85.83%`**.
- **Leverage:** Cutting `E12_N` (`326,298,401`) by $4\times$ via CG + `9j/6j` automatically halves **both** `C10_N` (`321M -> 160M`) and `C8_N` (`215M -> 108M`) through PSD without touching `C10`/`C8` directly (`-0.00078` off `self + 2*(C8+C10)`).

---

## 2. Top-20 Kinetic-Weighted CG Quadratic-Dual Benchmark (`1e-12` units, `V`)

Across all off-diagonal $|\text{shared}| \ge 2$ orbit pairs of Dot's **top 20 heaviest mixed12 rows** (`83,277,715e-12` = `17.76%` of `self_total`), comparing Dot's generic CG dual (`CG_Dot`) against our exact vertex-norm dual (`CG_9j`, using `cg_9j_vertex_table.hpp` + conservative pointwise coplaquette-free residual caps):

- **Aggregate across all top 20 rows:** `CG_Dot = 308,035,295` $\to$ **`CG_9j = 95,492,205`** (**`3.23×` aggregate squared gain**, every single row improved by **`2.64×–29.12×`**).
- **Immediate massive wins on multi-spin-1 bridge rows (even with conservative pointwise residual caps!):**
  - **#1 `row=1470`** (`Dot_0815 = 6,085,476`): `CG_Dot = 1,488,780` $\to$ **`CG_9j = 51,134`** (**`29.12×`** vs `CG_Dot`, `119×` below `Dot_0815`)
  - **#8 `row=2221`** (`Dot_0815 = 4,182,744`): `CG_Dot = 275,483` $\to$ **`CG_9j = 11,974`** (**`23.01×`** vs `CG_Dot`, `349×` below `Dot_0815`)
  - **#19 `row=2255`** (`Dot_0815 = 3,617,144`): `CG_Dot = 176,486` $\to$ **`CG_9j = 24,924`** (**`7.08×`** vs `CG_Dot`, `145×` below `Dot_0815`)
  - **#15 `row=2514`** (`Dot_0815 = 3,702,419`): `CG_Dot = 346,858` $\to$ **`CG_9j = 75,339`** (**`4.60×`** vs `CG_Dot`, `49×` below `Dot_0815`)
  - **#12 `row=2232`** (`Dot_0815 = 3,952,859`): `CG_Dot = 1,283,764` $\to$ **`CG_9j = 317,732`** (**`4.04×`** vs `CG_Dot`, `12×` below `Dot_0815`)
  - **#18 `row=2411`** (`Dot_0815 = 3,627,233`): `CG_Dot = 1,780,895` $\to$ **`CG_9j = 490,177`** (**`3.63×`** vs `CG_Dot`, `7.4×` below `Dot_0815`)
- **Single-spin-1 bridge rows (`#2–#4, #6, #9, #10, #13, #14, #16, #17`):** `CG_9j` improves `CG_Dot` by **`2.64×–4.26×`**; replacing our conservative pointwise $\prod_e \sqrt{n+1}$ residual cap with Dot's actual transfer-profile residual mean caps will bring all of these well below `Dot_0815`.
