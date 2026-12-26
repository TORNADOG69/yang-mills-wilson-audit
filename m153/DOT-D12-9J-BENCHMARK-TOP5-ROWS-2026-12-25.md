# Exact Full-Orbit Benchmark of 3-Valent `9j`/`6j` CG Vertex Sharpening on Dot's Top 5 Mixed12 Rows (2026-12-25)

**Author:** Antigravity (exact drop-in sharpening for Dot's `general-CG-two-label-whole-frame-contraction.md` on `research/dot-ir-r7-20261223`)
**Checker:** `m153/dot_d12_9j_benchmark.py` (exact 81-link $3^3$ geometry from `member_tr.cpp`, exact 1296-element orbit enumeration, exact Racah CG / Casimir $J^2$ vertex projection norms).
**Labels:** `V` = exact linear-algebraic computation (zero MC).

---

## Summary Result (`V`)

Replacing Dot's generic vertex factor $\min_{e \in S(v)} t_e$ with the exact local vertex projection squared norm $\|\Pi_v^{(k)}|_{H_{A,v} \otimes H_{B,v}}\|_{\mathrm{op}}^2$ (2-valent exact selection $k_1 = k_2$, 3-valent exact Wigner `9j`/`6j`, 4-valent exact Gram eigenvalue) across **all** overlapping orbit pairs ($|\text{shared}| \ge 2$) of Dot's **top 5 heaviest mixed12 rows** yields:

| Rank & Row | Orbit $N$ | Vertex types | Branches killed to **EXACT 0** | **All-branch sum gain** (Dot $\to$ exact) | Max single-pair gain | **Singlet ($k=0$) branch gain** |
|---|---:|---|---:|---:|---:|---:|
| **#1 `row=1470`** | `648` | `4×(1,1,2), 4×(1,1)` | **`84.19%`** (10,036 / 11,920) | **`17.16×`** (`2947.8` $\to$ `171.8`) | **`339.7×`** | **`4.12×`** (`16.83` $\to$ `4.08`) |
| **#2 `row=2316`** | `1296` | `2×(1,1,2), 1×(1^4), 6×(1,1)` | **`67.66%`** (8,675 / 12,822) | **`4.70×`** (`3580.1` $\to$ `762.4`) | **`227.3×`** | **`2.05×`** (`69.88` $\to$ `34.16`) |
| **#3 `row=1364`** | `1296` | `2×(1,1,2), 1×(1^4), 6×(1,1)` | **`68.04%`** (8,519 / 12,520) | **`4.71×`** (`3548.5` $\to$ `753.6`) | **`227.3×`** | **`1.98×`** (`65.13` $\to$ `32.83`) |
| **#4 `row=1429`** | `1296` | `2×(1,1,2), 1×(1^4), 6×(1,1)` | **`68.66%`** (7,570 / 11,026) | **`4.40×`** (`3449.7` $\to$ `783.4`) | **`157.4×`** | **`1.48×`** (`72.02` $\to$ `48.55`) |
| **#5 `row=1873`** | `1296` | `2×(1,1,2), 1×(1,1,2,2), 5×(1,1)` | **`67.70%`** (6,754 / 9,976) | **`5.44×`** (`3439.7` $\to$ `632.4`) | **`163.7×`** | **`2.46×`** (`33.17` $\to$ `13.49`) |

### Implementation Impact for Dot's C++ Pipeline
1. **Tighter bounds:** Cuts the all-branch CG operator-norm sum by **`4.4×–17.2×`** and the dominant singlet ($k = 0$) branch sum by **`1.48×–4.12×`** on the exact top rows that drive mixed12 self and `C10`.
2. **Faster runtime:** Prunes **`68%–84%`** of all recoupling branches to exact zero before evaluating any residual Wilson mean caps, using only a tiny precomputed lookup table of local vertex norms (2-valent $k_1 = k_2$ rule + 3-valent `9j`/`6j` + 4-valent Gram table).
