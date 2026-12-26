# Batch 38 — Hostile Red Team Audit of Batch 37 (`mixed13` 3-Slice External-Profile Sharpening + $W^{(p)}$ Direct HC Cross, `0.295104438692` Full Ledger) (2026-12-25)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- [mixed13_sharpen_batch37.js](file:///D:/yang-mills-wilson-audit/m153/mixed13_sharpen_batch37.js)
- [mixed13_batch37_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed13_batch37_q30.json)
- [mixed13_ledger_update_batch37.py](file:///D:/yang-mills-wilson-audit/m153/mixed13_ledger_update_batch37.py)
- [BATCH37-MIXED13-SHARPENING-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH37-MIXED13-SHARPENING-2026-12-25.md)

**Clean-Room Verification Script:** [redteam_audit_b37_batch38.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b37_batch38.py) (`py`, exit code `0`, `19 PASS / 0 FAIL`, `6.87s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | 3-slice external-profile grouping, cyclic-axis rotation (`eSlice, eSite, rotq`), `229` certified 2D transfer-matrix Schatten-3 norms, Clebsch–Gordan $\ell_3$ fusion, `r_n(4)` vs `r_n(1)` | **PASS** *(1 minor conservative merge note)* | `V` / `C` |
| **Vector 2** | IEEE-754 outward rounding (`FUP = 1 + 2^-48`, `FROUND = 1 + 2^-20`) worst-case proof, static audit, and 200-trial adversarial skewed Float64 vs exact `Fraction` stress test | **PASS** | `V` |
| **Vector 3** | Direct lower crosses `C(mixed13, D3/D5/D7)` — clean-room `D3/D5/D7` census (`27 / 324 / 7,047`, zero `q = 7`), uniform-`r_n(4)` local smoothing, 3-axis profile, `greedyRowPsdSplit` | **PASS** | `V` / `C` |
| **Vector 4** | $W_S^{(p)}, W_T^{(p)}$ direct Gauge-Tree HC cross on `mixed13 × (D>=17)_odd` (`2*C = 0.004998751077` at `p = 31/20`) & exact `S = 10^30` replay of `0.295104438692` (hyb) / `0.295276560320` (cons) | **PASS** *(1 minor print-string note)* | `V` / `C` |
| **Vector 5** | Support census (`12,404,421` supports / `15,051,177` modes) vs Batch 21, clean-room `oc = 3, 5, 7` enumeration, `maxLabel <= 4` proof, and `splitModes` conservation | **PASS** | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND.**  
Batch 37's `E(mixed13) <= 0.000810664800`, `E(D13, D13) <= 0.001461029241`, `D13_INC = 0.006195885608` (hyb) / `0.006271837514` (cons), `2*C(D13, (D>=17)_odd) <= 0.004998751077`, and sub-`0.30` zero-missing-pieces $\beta = 1$ full ledger totals (**`0.295104438692`** hybrid `D9`, **`0.295276560320`** conservative `D9`, `20.16x` Dot's cap `0.014634589613`) are mathematically sound and independently verified (conditional `C` on Dot's upstream `07:45`/`08:15` certified inputs). Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — 3-Slice External-Profile Grouping & `229` Certified 2D Schatten-3 Norms (`V` / `C` — PASS)

- **Symmetry Group & Cyclic-Axis Rotation (`V`):** Independently reconstructed $C_3^3$ (`27` vertices, `81` edges) and `|ts| = 1296`, confirming `tr[p[0]] % 3 == 0` for all `1,296` elements and proving the exact cyclic-axis bijection: for every axis $t \in \{0, 1, 2\}$ and all `81` edges, $\rho_t$ maps axis-$t$ cuts `(eSlice, eSite)` identically to axis-`0` cuts and transforms center charge via `charge[ne] === rotq(charge[e], t)`. Both `profHFacs` and `spatialRatio` (`facWalk`, `arcOf`) are invariant under all reflections and transverse swaps.
- **`229` Certified 2D Schatten-3 Norm Table (`V` / `C`):** Clean-room parsing reproduces `16` base norms in `mixed13_sharpen_batch37.js` + `213` additional canonical 2D keys from `pure15_profile_sharpen_batch30.js` (`1` base key tightened, `229` distinct keys total). Unit alignment verified: `norm["0:2"] = 1216049830 * 10^48` matches Batch 30 `sum(adjSec^3)` to `7.96e-13`. Strong-coupling lower bounds strictly hold: $1 + 108 r_1(1)^6 \le L_3 = 1.020882984 < Z_{\text{up}} = 1.049250899$, $r_1(1)^3 = 0.013858 < \|T_{0:1,1:1}\|_3^3 = 0.027102$, and $2 r_1(1)^6 < \|T_{0:1,4:1}\|_3^3 = 0.001513$.
- **Clebsch–Gordan $\ell_3$ Orthogonality (`V`):** Clean-room `fuseNorm` on `6` physical cut pairs confirms exact symmetry and block-diagonal $\ell_3$ aggregation across orthogonal gauge-covariance sectors (e.g., $\|T_{0:1+0:1}\|_3 = (Z_{\text{up}} + \|T_{0:2}\|_3^3)^{1/3} = 1.016547003 \equiv \text{gs}[0]$).
- **Spin Weights & Directed Denominators (`V`):** Confirmed `r_n(1)` is used exclusively for kinetic weights $\lambda_a$ and `r_n(4)` / `r_n(4p)` exclusively for conditional staple bounds ($r_n(1) < r_n(4)$ for all $n = 1 \dots 9$), `sqrtD[d] < sqrt(d)*Q` strictly for $d = 1 \dots 5$, and `twoOverRt3 > 2/sqrt(3)*Q` strictly.
- *Non-blocking conservative merge note:* On `45` keys overlapping between `fallback` and `sectorData` in `pure15_profile_sharpen_batch30.js`, `Object.assign({}, fb1, fb2, sd)` keeps `sectorData`, which is slightly larger (more conservative) than `fallback` on `20` keys — 100% sound, and taking per-key `min` is a small free tightening for future `mixed14`/`mixed15` runs.

### Vector 2 — IEEE-754 Outward Rounding vs Exact Arithmetic (`V` — PASS)

- **Formal IEEE-754 Binary64 Worst-Case Proof (`V`):** With unit roundoff $u = 2^{-53}$, `FUP = 1 + 2^-48 = 1 + 32u`, and `FROUND = 1 + 2^-20`:
  - `fl(x) = Number(x) / 1e30 * FUP` satisfies $\mathrm{fl}(x) \ge (x/10^{30})(1 - u)^4 (1 + 32u) > (x/10^{30})(1 + 3.11 \times 10^{-15})$.
  - Each 4-factor positive product `w * f * g * h` satisfies $x_{\mathrm{fl}} \ge x_{\mathrm{exact}}(1 + 3.11 \times 10^{-15})^4(1 - u)^3 > x_{\mathrm{exact}}$.
  - Summing $N$ strictly positive terms (`>= 1e-180`, zero catastrophic cancellation) loses at most $(1 - Nu)$ by Higham's theorem, and `flRound` multiplies by `FROUND` with at most `5u` final rounding (including integer representation above $2^{53}$), yielding a worst-case lower bound factor of $1 + 9.53 \times 10^{-7} > 1$ at the guard limit $N = 10^7$ (**`859.0x` safety margin** at $N = 10^7$, **`38,642x` margin** at the actual max `nG = 222,294`).
- **Static & Adversarial Stress Checks (`V`):** Confirmed zero `Math.sqrt` or `Math.pow` calls in `mixed13_sharpen_batch37.js`, strict subnormal guards (`>= 1e-180`), and active `BigInt` spot-check assertions. A 200-trial adversarial skewed Float64 vs exact `Fraction` stress test passed **200/200** with minimum relative margin `+9.537e-07`.

### Vector 3 — Direct Lower Crosses `C(mixed13, D3/D5/D7)` (`V` / `C` — PASS)

- **Clean-Room Lower Odd-Degree Enumeration (`V`):** Independently enumerated all odd-degree spin networks on $C_3^3$ for $D \in \{3, 5, 7\}$: **`D3 = 27`** (`9` per Single sector `q = 1, 2, 4`, `0` Triple), **`D5 = 324`** (`0` Triple), and **`D7 = 7,047`** (`0` Triple) — exact match with Batch 37.
- **Uniform-`r_n(4)` Local Smoothing & Conflict Mask (`V`):** Verified `|L4| = 81` plaquettes and `popcount(conf[e]) == 13` (`1` self + `4 × 3` coplaquette edges) for all `81` links. Because $\mathbb{E}[D^{(n_e/2)}(U_e) \mid U_{E \setminus I}] = r_{n_e}(c_e) D^{(n_e/2)}(V_e^\dagger)$ multiplies by a scalar $0 \le r_{n_e}(c_e) \le r_{n_e}(4)$ while leaving $V_e^\dagger \in \mathrm{SU}(2)$ unitary, `vBoth`, `vA`, `vB`, and Cauchy–Schwarz `vCS` are all airtight.
- **Exact Q30 PSD & Reduction Check (`V`):** Independently replayed `C_m13_D3_psd`, `C_m13_D5_psd`, `C_m13_D7_psd` bit-for-bit at `Q = 10^30`, confirming `C_m13_D3 = 0.000118201609` (`62.53x` cut vs B21), `C_m13_D5 = 0.000050515106` (`32.20x` cut), and `C_m13_D7 = 0.000438026526` (`4.62x` cut), with exact `2x` accounting in `D13_INC` and sound `greedyRowPsdSplit` (`E(R, R) <= sum_{i in R} selfRowVals[i]` by nonnegativity).

### Vector 4 — $W_S^{(p)}, W_T^{(p)}$ Direct HC Cross & Exact `S = 10^30` Replay (`V` / `C` — PASS)

- **Analytical Inequalities (`V`):** Verified exact integer $s^{81} \le (p - 1)^{55}$ across all `9` `wpTable` points (and all `HG-grid.json` / `HG-direct-grid.json` points), Bessel submultiplicativity $r_n(1) \le r_1(1)^n$ ($n = 1 \dots 15$), and strict monotonicity $r_m(4) < r_m(4p)$ ($m = 1 \dots 8$) for all `9` $p > 1$. Confirmed `W_S^(p)` already sums over all `3` Single sectors (`om.N` is full `ts`-orbit size), so no factor of `3` is omitted.
- **Exact `S = 10^30` Full Ledger Replay (`V` / `C`):** Independently replayed:
  - `E(D >= 16) === 143982203939565372038128425182` (exact bit-for-bit match) and `E(D >= 17) = 0.064324460759`.
  - `E(D13, D13) = 0.001461029241`, `D13_INC_HYB = 0.006195885608`, `D13_INC_CONS = 0.006271837514`.
  - `2*C(D13, (D>=17)_odd) = 0.004998751077` (winning `p = 31/20` on both `mixed13` Single and Triple).
  - **Full totals:** **`0.295104438692`** (hyb `D9`) and **`0.295276560320`** (cons `D9`), with all `5` Batch 34 cross blocks matching `BATCH34.md` bit-for-bit.
- *Non-blocking cosmetic note:* Line 400 of `mixed13_ledger_update_batch37.py` prints `0.381477826394 === 0.381477826389 (EXACT MATCH)` for the Batch 34 baseline check, whereas the actual difference is `+5e-12` conservative rounding from promoted 12-digit ceilings (already accurately described in `BATCH37.md`).

### Vector 5 — Support Census & `splitModes` Completeness (`V` — PASS)

- **Bit-for-Bit Batch 21 Match (`V`):** `10,607` raw orbits (`12,691` `splitRows`), `10,255,167` Single + `2,149,254` Triple = **`12,404,421`** supports, `12,416,895` Single + `2,634,282` Triple = **`15,051,177`** modes — exact match with Batch 21.
- **Clean-Room Python Enumeration (`V`):** Independently enumerated `mixed13` for `oc in {3, 5, 7}` in Python, reproducing Batch 21 Table 2 bit-for-bit: `oc = 3`: `(33, 19116, 0, 21708, 0)`, `oc = 5`: `(118, 89424, 0, 107892, 0)`, `oc = 7`: `(601, 580689, 0, 708831, 0)`.
- **`maxLabel <= 4` Proof & Conservation Guards (`V`):** Because $C_3^3$ is a simple graph (no parallel edges), every edge $e' \ne e$ is incident to at most one endpoint of $e$; by the SU(2) triangle inequality at both endpoints of $e$, $D = n_e + \sum_{e' \ne e} n_{e'} \ge 3 n_e$, hence $n_e \le \lfloor 13 / 3 \rfloor = 4$ universally on `mixed13`. Verified `splitModes` rank guard (`sel.length <= t`), residual bucket conservation (`t - sel.length`), and exact `Gsupp`/`Gmode` assertions.
