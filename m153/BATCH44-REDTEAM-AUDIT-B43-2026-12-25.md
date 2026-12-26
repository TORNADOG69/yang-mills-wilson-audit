# Batch 44 — Hostile Red Team Audit of Batch 43 (`D16` Centered $W_N^{(p)}, W_D^{(p)}$ Direct Gauge-Tree HC Cross + Unified `D16_N × D4` Check, `0.190653094516` / `0.187647825670` Additive with Dot `aaed640`) (2026-12-25)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- [mixed16_wp_hc_batch43.js](file:///D:/yang-mills-wilson-audit/m153/mixed16_wp_hc_batch43.js)
- [mixed16_batch43_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed16_batch43_q30.json)
- [mixed16_ledger_update_batch43.py](file:///D:/yang-mills-wilson-audit/m153/mixed16_ledger_update_batch43.py)
- [BATCH43-MIXED16-WP-HC-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH43-MIXED16-WP-HC-2026-12-25.md)

**Clean-Room Verification Script:** [redteam_audit_b43_batch44.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b43_batch44.py) (`py`, exit code `0`, `49 PASS / 0 FAIL`, `1.91s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | Zero floating-point guarantee & exact `BigInt` / `Fraction` arithmetic, exact integer $s^{81} \le (p-1)^{55}$ on all 9 direct pressure-certified points, Bessel tail & submultiplicativity, and centered `pure16_N` (`0.000567166492`) + `mixed16_N` (`0.000440536137`) + `mixed16_D` (`0.000325849856`) | **PASS** | `V` / `C` |
| **Vector 2** | Bit-for-bit Batch 34 `D16` census (`mixed16`: `985,406` orbits / `1,248,183,675` supports / `1,868,640,030` modes; `pure16_N`: `202,070` orbits) & all five `10^30` `p = 3/2` self values (`eMixSpN`, `eMixSpD`, `ePureSimN`, `ePureNsN`, `D16_N`), plus clean-room $C_3^3$ geometry & `maxLabel <= 5` proof | **PASS** | `V` |
| **Vector 3** | Unified `D16_N × D4` pairwise check (`C(D16_N, D4) <= 0.001252257806`, `477,026` Neutral orbits, plaquette $\mu_b = 0.607634241938$), `greedyRowPsdSplitRaw` soundness, and `D16_INC` (`0.032721104951 -> 0.032721104697`) with zero double-subtraction | **PASS** | `V` / `C` |
| **Vector 4** | Exact `S = 10^30` replay of `2*C(D16, (D>=17)_even) = 0.003656447754`, `2*C(D<=16, D>=17) = 0.036443114438`, Batch 43 full total **`0.190653094516`** (hyb) / **`0.190868690661`** (cons), AND strictly additive reassembly with Dot `aaed640` `D <= 11 = 0.011391367138` = **`0.187647825670`** (hyb) / **`0.187863421815`** (cons) | **PASS** | `V` / `C` |
| **Vector 5** | Cross-batch consistency of every imported constant across Batches 17–41 bit-for-bit at `10^-12` and full consistency with `BATCH43-MIXED16-WP-HC-2026-12-25.md` | **PASS** | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND (`49 PASS / 0 FAIL`).**  
Batch 43's `2*C(D16, (D>=17)_even) <= 0.003656447754`, `C(D16_N, D4) <= 0.001252257806`, `D16_INC = 0.032721104697`, `2*C(D<=16, D>=17) = 0.036443114438`, zero-missing-pieces $\beta = 1$ full ledger totals (**`0.190653094516`** hybrid `D9`, **`0.190868690661`** conservative `D9`), and strictly additive reassembly with Dot's `aaed640` `D <= 11 = 0.011391367138` (**`0.187647825670`** hybrid `D9`, **`0.187863421815`** conservative `D9`, `12.82x` Dot's cap `0.014634589613`) are mathematically sound and independently verified (conditional `C` on Dot's upstream `07:45`/`08:15`/`aaed640` certified inputs). Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — Zero Floating-Point Guarantee & Exact `BigInt`/`Fraction` Arithmetic (`V` / `C` — PASS)

- **Static Scan of [mixed16_wp_hc_batch43.js](file:///D:/yang-mills-wilson-audit/m153/mixed16_wp_hc_batch43.js) (`V`):**
  - Zero occurrences of `Math.sqrt`, `parseFloat`, `FUP`, `FROUND`, `Float32Array`, or `flRound`.
  - Every occurrence of `Math.pow` (`2` lines: `341, 564`), `Float64Array` (`4` lines: `340, 563, 730, 1303`), and `Number(...)` (`6` lines: `812, 813, 814, 823, 824, 1472`) is strictly accounted for and never enters any numerical bound:
    - `mult4 = new Float64Array(...)` with `Math.pow(16, i)` is used strictly as an exact-integer hash key for deduplicating `ksList` (`A.length <= 13` with max key `< 16^13 = 2^52 < 2^53`).
    - `hist = new Float64Array(17)` / `misHistN = new Float64Array(17)` accumulates integer orbit counts whose total is `44,672,634 << 2^53` (exact integer representation), then converts to `BigInt(misHistN[k])`.
    - `Number(...)` is used only for `ShardedSet` bucket indexing, the row-ordering sort heuristic in `greedyRowPsdSplitRaw` (where any permutation yields a rigorous `BigInt` upper bound), and JSON `runtimeSec`.
- **AST Scan of [mixed16_ledger_update_batch43.py](file:///D:/yang-mills-wilson-audit/m153/mixed16_ledger_update_batch43.py) (`V`):** Zero `float()` calls and zero non-`Fraction` `/` divisions outside `print(...)` display strings (excluding `pathlib.Path / "literal"` joins).
- **Hypercontractivity & Bessel Guards (`V` / `C`):**
  - Exact integer $s^{81} \le (p - 1)^{55}$ verified on all `9` `wpTable` entries plus all `HG-grid.json` and `HG-direct-grid.json` points.
  - `IvalFrac` `k = 46` doubled-tail validity verified at max argument $4p = 36/5$ ($p = 9/5$): tail ratio `0.005867 << 0.5`.
  - Bessel submultiplicativity $r_n(1)^{\text{up}} \le (r_1(1)^{\text{lo}})^n$ verified for all $n = 2 \dots 16$.
- **Centered $W^{(p)}$ Structural & Numerical Replay (`V` / `C`):**
  - Exact bit-for-bit `W_pure_N == W_pureSim_N + W_pureNs_N` across all `9` points, and strict monotonicity in `p` across all five `W_*` columns.
  - At optimal directly pressure-certified `p = 31/20` (`s = 6663/10000`, `N_p = 43248`, $d_q = 18$):
    - `pure16_N` centered `2 V^(p) + 2 V^(1)`: **`0.000567166492`** (exact match; strictly tighter than Batch 34's `4*(r/s)^2 * ePureN = 0.000755116594` without assuming $V^{(1)} \le V^{(p)}$).
    - `mixed16_N` centered $W_N^{(p)}$: **`0.000440536137`** (exact match).
    - `mixed16_D` zero-mean $W_D^{(p)}$ (already includes `3x` Double sectors via `ts` / `multQ = 3`): **`0.000325849856`** (exact match).

### Vector 2 — Bit-for-Bit Batch 34 `D16` Census & `p = 3/2` Self Replay (`V` — PASS)

- **`mixed16` Census (`V`):** Exact bit-for-bit match with Batch 34: `985,406` orbits (`843,224` split-eligible, `maxLabel = 5`), `343,714,752` Neutral + `904,468,923` Double = **`1,248,183,675`** supports, `507,055,302` Neutral + `1,361,584,728` Double = **`1,868,640,030`** modes.
- **`pure16_N` Census (`V`):** Exact bit-for-bit match with Batch 34: `34,810` simple + `167,260` nonsimple = **`202,070`** orbits, `44,672,634` + `211,232,448` = **`255,905,082`** supports, `44,672,634` + `480,895,380` = **`525,568,014`** modes.
- **All Five `10^30` `p = 3/2` Self Values (`V`):** Exact bit-for-bit match against `d16_batch34_q30.json`:
  - `eMixSpN`: `669678777081168773584076587`
  - `eMixSpD`: `1467902946764669978072180902`
  - `ePureSimN`: `20051918642825707554691411`
  - `ePureNsN`: `1395734032428790763343711218`
  - `D16_N`: `2085464728152785244482479215`
- **Clean-Room $C_3^3$ Geometry (`V`):** Confirmed $C_3^3$ is a simple graph (`81` edges, no parallel edges or self-loops), so the SU(2) triangle inequality at both endpoints of any edge $e$ enforces $D \ge 3 n_e \implies n_e \le \lfloor 16 / 3 \rfloor = 5$ universally. Confirmed all `81` plaquettes are $\mathbb{Z}_2^3$-invariant, `popcount(conf[e]) == 13` for all `81` links, and every pair of edges in a `D4` plaquette conflicts (validating the `MIS == 1` shortcut in `evalD4Pairwise`).

### Vector 3 — Unified `D16_N × D4` Pairwise Check & `greedyRowPsdSplit` (`V` / `C` — PASS)

- **Plaquette 1-Point Bound $\mu_b$ (`V` / `C`):** Clean-room Python replay of `computeD4Mu()` matches `607634241937846490235877877185` (`0.607634241938`) bit-for-bit, with `Zup = 1.049250899382` and `gs1 = 0.300378360200` matching Batch 39's certified 2D norms.
- **Unified `D16_N × D4` & `greedyRowPsdSplitRaw` (`V` / `C`):**
  - Verified `477,026 = 202,070 (pure16_N) + 274,956 (mixed16_N)` Neutral orbits, `C_D16_D4_N_psd == psd30(D16_N, E4_N) == 1252257932053463925508044323` (`0.001252257933`), `C_D16_D4_N_rawDir == C_mix16_D4_N_rawDir + C_pure16_D4_N_rawDir` bit-for-bit, and `C_D16_D4_N_best == 1252257805134197364183180003` (`0.001252257806`, `43 / 477,026` direct rows).
  - By symmetry of $\langle \mu \varphi_a, \varphi_b \rangle^2$ and $\lambda_a \lambda_b \le (\lambda_a^2 + \lambda_b^2)/2$ plus principal-submatrix PSD trace dominance $0 \preceq D_{A_2}^{1/2} C_{A_2} D_{A_2}^{1/2} \preceq D_{A_2}^{1/2} M_{A_2} D_{A_2}^{1/2}$, `scale32(remRaw)` is a rigorous upper bound on $E_{\text{cov}}(A_2, A_2)$ for every remainder subset $A_2 \subseteq D_{16, 0}$ (verified on `200/200` adversarial random covariance matrices).
- **`D16_INC` Replay (`V` / `C`):** Independently replayed `D16_INC_B39 = 0.032721104951` and `D16_INC_B43 = 0.032721104697`, confirming exact difference `2 * (C_d16_d4_psd - C_d16_d4_b43) = 0.000000000254` with zero double-subtraction or missing terms.

### Vector 4 — Exact `S = 10^30` Replay of `0.190653094516` & Additive Reassembly `0.187647825670` (`V` / `C` — PASS)

- Clean-room `fractions.Fraction` + `ceil_isqrt` replay at `S = 10^30` independently reproduced:
  - Dot's `E(D >= 16) === 143982203939565372038128425182` and `E(D >= 17) = 0.064324460759`.
  - **`C(D16, (D>=17)_even) = 0.001828223877`** (1-way), **`2*C(D16, (D>=17)_even) = 0.003656447754`**.
  - **`2*C(D<=16, D>=17) = 0.036443114438`**.
  - **Batch 43 Full Ledger Totals:** **`0.190653094516`** (hyb `D9`) / **`0.190868690661`** (cons `D9`).
- **Strictly Additive Reassembly with Dot `aaed640` (`D <= 11 = 0.011391367138`, `V` / `C`):**
  - Because the full ledger decomposes additively as `E(D <= 11) + D12_INC + D13_INC + D14_INC + D15_INC + D16_INC + E(D >= 17) + 2*C(D <= 16, D >= 17)`, replacing `E(D <= 11) = 0.014396635984` with Dot's tighter `aaed640` bound `0.011391367138` while keeping every high-degree and cross-block cap unchanged is strictly conservative and exact:
    - **Hybrid `D9`:** **`0.187647825670`** (`12.82x` cap, exact saving `-0.003005268846`).
    - **Conservative `D9`:** **`0.187863421815`** (`12.84x` cap, exact saving `-0.003005268846`).

### Vector 5 — Cross-Batch Consistency (`V` — PASS)

- Verified every imported constant across Batches 17–41 (`E_le12 = D<=11 + D12`, Batch 19 `D12`, Batch 22 `P14_N/P14_D`, Batch 34 `C_le12`, old `C_d16`, `CAP`, Batch 37 `D13_INC` & `C_d13`, Batch 39 `D14_INC`, `C_d14`, `D16_INC_B39`, all `17` `E4..E12` even-degree constants, and Batch 41 `D15_INC`, `C_d15`, and baseline totals) bit-for-bit at `10^-12`.
- Verified all `11` headline figures in [BATCH43-MIXED16-WP-HC-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH43-MIXED16-WP-HC-2026-12-25.md) match the clean-room replay bit-for-bit.
