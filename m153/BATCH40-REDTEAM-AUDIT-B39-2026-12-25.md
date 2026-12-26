# Batch 40 — Hostile Red Team Audit of Batch 39 (`mixed14` Exact 3-Slice External-Profile Sharpening + Centered Neutral Covariance & $W_N^{(p)}, W_D^{(p)}$ HC Cross, `0.249932972032` Full Ledger) (2026-12-25)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- [mixed14_sharpen_batch39.js](file:///D:/yang-mills-wilson-audit/m153/mixed14_sharpen_batch39.js)
- [mixed14_batch39_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed14_batch39_q30.json)
- [mixed14_ledger_update_batch39.py](file:///D:/yang-mills-wilson-audit/m153/mixed14_ledger_update_batch39.py)
- [BATCH39-MIXED14-SHARPENING-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH39-MIXED14-SHARPENING-2026-12-25.md)

**Clean-Room Verification Script:** [redteam_audit_b39_batch40.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b39_batch40.py) (`py`, exit code `0`, `20 PASS / 0 FAIL`, `11.04s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | Centered Neutral covariance (`q = 0`), principal-submatrix PSD trace dominance $E_{\text{cov}}(A_2, A_2) \le E_{\text{raw}}(A_2, A_2)$, off-diagonal centered bound $\min(\sqrt{V_a V_b}, |\mathbb{E}[ab]| + \mu_a \mu_b)$, and all 3 prongs of `computeMuBound` | **PASS** | `V` / `C` |
| **Vector 2** | Centered $W_N^{(p)} = \sum \lambda_a (2V_a^{(p)} + 2V_a^{(1)})$ & $W_D^{(p)}$ direct Gauge-Tree HC cross: exact proof of constant `2` (via Lyapunov $p \le 2$, no $2^{2p-1}$ needed), $s^{81} \le (p - 1)^{55}$, `IvalFrac` tail convergence, `3x` Double sector accounting | **PASS** | `V` / `C` |
| **Vector 3** | 3-slice external-profile grouping, `q = 0` vs `q = 3` orbit symmetry (`|ts| = 1296`, `|ts_q3| = 432`, `kMax = 72` vs `36`), `59,864,751` supports / `77,169,672` modes exact match with Batch 26, clean-room `D4/D6/D8` & `oc = 0, 4` census, IEEE-754 outward rounding (`FUP`, `FROUND`) | **PASS** | `V` / `C` |
| **Vector 4** | Propagated `D16_INC` (`0.039505906378 -> 0.032721104951`), `2*C(D14, (D>=17)_even) = 0.003569476896`, and exact `S = 10^30` replay of **`0.249932972032`** (hyb) / **`0.250105093660`** (cons) | **PASS** | `V` / `C` |
| **Vector 5** | Cross-batch consistency across Batches 17–37 bit-for-bit at `10^-12` | **PASS** *(2 minor cosmetic print notes)* | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND.**  
Batch 39's `E(mixed14) <= 0.002078648836`, `E(D14, D14) <= 0.003114736683`, `D14_INC = 0.012666838750`, `2*C(D14, (D>=17)_even) <= 0.003569476896`, propagated `D16_INC = 0.032721104951`, and sub-`0.25` zero-missing-pieces $\beta = 1$ full ledger totals (**`0.249932972032`** hybrid `D9`, **`0.250105093660`** conservative `D9`, `17.08x` Dot's cap `0.014634589613`) are mathematically sound and independently verified (conditional `C` on Dot's upstream `07:45`/`08:15` certified inputs). Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — Centered Neutral Covariance (`q = 0`) & 1-Point Mean Bounds `mu_a` (`V` / `C` — PASS)

- **Principal-Submatrix PSD Trace Dominance (`V`):** For any principal submatrix $A_2 \subseteq \text{mixed14}_0$, $C = M - m m^T \succeq 0$ and $m m^T \succeq 0$ imply $0 \preceq A := D_{A_2}^{1/2} C_{A_2 A_2} D_{A_2}^{1/2} \preceq D_{A_2}^{1/2} M_{A_2 A_2} D_{A_2}^{1/2} =: B$. Writing $B = A + \Delta$ ($\Delta \succeq 0$), $\operatorname{Tr}(B^2) - \operatorname{Tr}(A^2) = 2\operatorname{Tr}(A^{1/2}\Delta A^{1/2}) + \operatorname{Tr}(\Delta^2) \ge 0$. Because every term $\lambda_a \lambda_b M_{ab}^2 \ge 0$, summing `selfRowVals[i]` over $i \in A_2$ satisfies $E_{\text{cov}}(A_2, A_2) \le E_{\text{raw}}(A_2, A_2) \le \sum_{a \in A_2} \sum_{b \in \text{m14}_0} \lambda_a \lambda_b M_{ab}^2$. Verified across **500/500** adversarial random positive-weight covariance matrices with large nonzero means, negative correlations, and random principal submatrices (including block Schur/operator Cauchy–Schwarz $C_{\text{cov}}(A_2, B) \le \sqrt{E_{\text{cov}}(A_2, A_2) E_{\text{cov}}(B, B)}$; max $E_{\text{cov}}/E_{\text{raw}} = 0.976856 \le 1$).
- **Centered Off-Diagonal Bounds & Cache Synchronization (`V`):** Verified $|\operatorname{Cov}_\mu(\varphi_a, \varphi_b)| \le \min(\sqrt{V_a^{(1)} V_b^{(1)}}, |\mathbb{E}_\mu[\varphi_a \varphi_b]| + \mu_a \mu_b)$ in `evalPairwiseCross`, and exact quadratic expansion $(R_{ab} + \mu_a \mu_b)^2 = R_{ab}^2 + 2 R_{ab}\mu_a\mu_b + \mu_a^2\mu_b^2$ in `evalProfileCross` (`centeredOffDiag = true`, `withMeanTerms = true` on `PlansD4/D6/D8`). Confirmed `raw1Cache` cannot desynchronize from `raw2Cache`: `ckey` is prefixed by `qRot + ":"`, and `useCenter = centeredOffDiag && a.q === 0` is identically `true` on every `qRot === 0` lookup whenever `centeredOffDiag === true`.
- **All 3 Prongs of `computeMuBound` (`V` / `C`):**
  1. $\sqrt{V_a^{(1)}}$: uses `V1 = b1V.Vmax`, which upper-bounds $\mathbb{E}_\mu[\varphi_a^2]$ for every split and unsplit mode in the orbit; Jensen gives $|\mathbb{E}_\mu[\varphi_a]| \le \sqrt{V_a^{(1)}}$.
  2. Uniform-$r_n(4)$ attenuation `M1 * attUniform(fm[1..4])`: verified `|L4| = 81` plaquettes and `popcount(conf[e]) == 13` for all `81` edges; plaquette-disjoint edges are conditionally independent given $U_{E \setminus I}$ with SU(2) staple norm $\le 4$, and $r_n(c) \le r_n(4)$ by monotonicity.
  3. 3-slice empty-cut profile `facs[axis] * n0 * n1 * n2 / normExt.den`: valid 3-slice Hölder bound on $|\langle \varphi_a, 1 \rangle_\mu|$. On the fundamental `D4` plaquette (`oc = 4, q = 0`), $2 r_1(1) = 0.4804 < m_{\text{prof}} = 0.6076 < m_{\text{att}} = 1.3161 < \sqrt{V_1} = 1.4233$ — strictly above the true expectation.

### Vector 2 — Centered $W_N^{(p)} = \sum \lambda_a (2V_a^{(p)} + 2V_a^{(1)})$ & $W_D^{(p)}$ Direct Gauge-Tree HC Cross (`V` / `C` — PASS)

- **Exact Proof of Constant `2` (Not `2^{2p-1}`!) (`V`):** For $f_a = \mu(\varphi_a - m_a)$ and $p \in (1, 2]$, Gauge-Tree Poisson Hypercontractivity ($s^{81} \le (p - 1)^{55}$) gives:
  $$\sum_{b \in (D \ge K)_q} \lambda_b \operatorname{Cov}_\mu(\varphi_a, \varphi_b)^2 \le \left(\frac{r_1(1)}{s}\right)^{d_q} \|f_a\|_{L^p(\text{Haar})}^2 = \left(\frac{r_1(1)}{s}\right)^{d_q} \left(\frac{Z(p)}{Z(1)^p}\right)^{2/p} \big(\mathbb{E}_{\mu_p}[|\varphi_a - m_a|^p]\big)^{2/p}.$$
  Crucially, the norm on $\varphi_a - m_a$ is $L^p(\mu_p)$ (not $L^{2p}$!). Since $p \le 2$, **Lyapunov's inequality** bounds $(\mathbb{E}_{\mu_p}[|\varphi_a - m_a|^p])^{2/p} \le \mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] \le 2\mathbb{E}_{\mu_p}[\varphi_a^2] + 2 m_a^2 \le 2 V_a^{(p)} + 2 V_a^{(1)}$, with **exact constant `2`** and zero monotonicity assumption between $V_a^{(1)}$ and $V_a^{(p)}$. Verified across **1,000/1,000** adversarial skewed two-measure trials (including `521` cases where $V_a^{(p)} < V_a^{(1)}$; max LHS/RHS $= 0.951534 \le 1$).
- **Exact HC, Bessel, and Tail Guards (`V`):** Verified exact integer $s^{81} \le (p - 1)^{55}$ across all `9` `wpTable` entries plus all `HG-grid.json` and `HG-direct-grid.json` points; verified strict interval-separated Bessel submultiplicativity $r_n(1)^{\text{up}} \le (r_1(1)^{\text{lo}})^n$ for $n = 2 \dots 14$; verified `IvalFrac(4*pn, pd, n+1)` tail ratio at $k = 46$ for max $p = 9/5$ ($4p = 7.2$, $x = 3.6$) is $x^2 / 47^2 = 0.005867 \ll 1/2$.
- **Double Sector `3x` Accounting & Monotonicity (`V`):** Confirmed `W_D^(p)` sums over all `3` Double sectors ($q \in \{3, 5, 6\}$) via full `ts`-orbit size `N` (matching `hc_m14` without an extra `comb(3, 2)` factor, while `hc_pc` on `pure14` multiplies single-sector `gq` by `comb(3, 2) = 3`), and both `W_N^(p)` and `W_D^(p)` are strictly increasing across all `9` sorted $p$ values.

### Vector 3 — 3-Slice External-Profile Grouping, `q = 0` vs `q = 3` Symmetry & Outward Rounding (`V` / `C` — PASS)

- **Orbit Symmetry (`V`):** Independently reconstructed $C_3^3$ (`27` vertices, `81` edges) and `|ts| = 1296`. Confirmed `|stab(q=0)| = 1296`, `|stab(q=3)| = |stab(q=5)| = |stab(q=6)| = 432` (`1296 / 3` across the `3` Double sectors). Among the `432 = 72 × 6` axis-0-preserving transforms, all `432` (`kMax = 72`) preserve `qRot in {0, 6}`, whereas on `qRot in {3, 5}` exactly the `216 = 36 × 6` non-swapping transforms (`kMax = 36`) preserve `qRot` while the `216` swapping transforms exchange `q = 3 <-> 5`. Verified `rotq(q, j)` matches cyclic axis rotation on all `81` edges and all `3` axes.
- **Exact Census & Clean-Room Enumeration (`V`):** `mixed14_batch39_q30.json` matches Batch 26 bit-for-bit: `49,418` raw orbits (`44,773` split-eligible, `0` bridge fallbacks), `18,183,528` N + `41,681,223` D = **`59,864,751`** supports, `23,138,784` N + `54,030,888` D = **`77,169,672`** modes. Clean-room Python enumeration reproduced `D4 = (81, 0)`, `D6 = (729, 702)`, `D8 = (12636, 20898)` and `mixed14` `oc = 0`: `(21, 8829, 0, 9477, 0)`, `oc = 4`: `(108, 86346, 0, 104814, 0)` identically. `maxLabel <= floor(14 / 3) = 4` holds universally on simple $C_3^3$.
- **IEEE-754 Outward Rounding (`V`):** With `FUP = 1 + 2^-48` and `FROUND = 1 + 2^-20`, worst-case lower bound factor on 4-factor positive sums is $1.0000009526 > 1$ at the $N = 10^7$ guard (**`859.0x` margin**, and **`14,422x` margin** at max `nG = 595,603`). Zero `Math.sqrt`/`Math.pow` calls, strict `>= 1e-180` guards on both `sum2` and `sum1`, active `BigInt` spot-check assertions, **200/200** adversarial skewed Float64 vs exact `Fraction` trials PASS (min relative margin `+9.537e-07`), and `229` certified 2D norms verified.

### Vector 4 — Propagated `D16_INC` & Exact `S = 10^30` Replay (`V` / `C` — PASS)

- Clean-room `fractions.Fraction` + `ceil_isqrt` replay at `S = 10^30` independently reproduced every Batch 39 headline bound to `10^-12`:
  - `M14_byOc` sum `=== M14_N, M14_D, M14_TOT` bit-for-bit at `10^30` (`0.000765792632 + 0.001312856204 = 0.002078648836`).
  - `E(D >= 16) === 143982203939565372038128425182` and `E(D >= 17) = 0.064324460759`.
  - `E(D14, D14) = 0.003114736683` (`N = 0.001293378366`, `D = 0.001821358317`), all `5` Q30 PSD entries in `mixed14_batch39_q30.json` match bit-for-bit, and `D14_INC = 0.012666838750`.
  - `2*C(D14, (D>=17)_even) = 0.003569476896` (`N = 0.000840555063`, `D = 0.000944183386`, winning `p = 31/20` on `mixed14`).
  - Batch 34 `C_D16_lower_sum === 16124126108520866021447424734` and `D16_INC_B34 === 39505906377786602839081834632` exact bit-for-bit replay; propagated `C_PSD(D16, D14)`: `0.008104013745 -> 0.004711613031` and `D16_INC`: `0.039505906378 -> 0.032721104951`.
  - **Full totals:** **`0.249932972032`** (prop, hyb `D9`), **`0.250105093660`** (prop, cons `D9`), **`0.256717773459`** (frozen `D16`, hyb `D9`), **`0.256889895087`** (frozen `D16`, cons `D9`).

### Vector 5 — Cross-Batch Consistency (`V` — PASS)

- Verified bit-for-bit at `10^-12` across Batches 17–37: Batch 22 `pure14`, Batch 26 `D14` baselines, Batch 30 `D15_INC_CONS`, Batch 34 unchanged cross blocks (`C_le12`, `C_d14`, `C_d15`, `C_d16`) & `d16_batch34_q30.json`, and Batch 37 ledger constants (`D<=11 + D12 == E_le12`, `D13_INC`, `C_d13`, `D15_INC`, Dot's cap `0.014634589613`).
- *Two non-blocking cosmetic notes (zero effect on Batch 39 bounds):*
  1. Line 425 of [mixed14_ledger_update_batch39.py](file:///D:/yang-mills-wilson-audit/m153/mixed14_ledger_update_batch39.py) prints `0.295104438693 === 0.295104438692 (EXACT MATCH)` for the Batch 37 baseline replay (actual delta `+1e-12` conservative rounding from promoted 12-digit ceilings, already accurately documented in `BATCH39.md`).
  2. `mixed14_ledger_update_batch39.py` prints `2*P30(".013360143444") = 0.026720286888` and `2*C_b37_tot = 0.096094632938` from promoted 12-digit ceilings, whereas `BATCH39.md` cites the exact `S = 10^30` Batch 34/37 values `0.026720286887` and `0.096094632937` (`+1e-12` conservative difference on baseline comparisons only).
