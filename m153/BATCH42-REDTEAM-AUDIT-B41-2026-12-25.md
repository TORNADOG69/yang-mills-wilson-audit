# Batch 42 — Hostile Red Team Audit of Batch 41 (`mixed15` 12-Thread 3-Slice Sharpening + $W_S^{(p)}, W_T^{(p)}$ Direct HC Cross, `0.202515975005` Full Ledger) (2026-12-25)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- [mixed15_sharpen_batch41.js](file:///D:/yang-mills-wilson-audit/m153/mixed15_sharpen_batch41.js)
- [mixed15_batch41_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed15_batch41_q30.json)
- [mixed15_ledger_update_batch41.py](file:///D:/yang-mills-wilson-audit/m153/mixed15_ledger_update_batch41.py)
- [BATCH41-MIXED15-SHARPENING-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH41-MIXED15-SHARPENING-2026-12-25.md)

**Clean-Room Verification Script:** [redteam_audit_b41_batch42.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b41_batch42.py) (`py`, exit code `0`, `34 PASS / 0 FAIL`, `41.99s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | Batch 38 `min(fallback, sectorData)` 21-key tightening (`229` certified 2D Schatten-3 norms), 12-thread `SharedArrayBuffer` concurrency & shard boundaries, cyclic-axis `kMax` (`72` vs `36`), and IEEE-754 outward rounding (`FUP = 1 + 2^-48`, `FROUND = 1 + 2^-20`) | **PASS** | `V` / `C` |
| **Vector 2** | Sector-by-sector best (`B41 prof` Single + `B27 HG` Triple) validity via $\mathbb{Z}_2^3$ center-charge orthogonality ($q \in \{1, 2, 4\}$ vs $q = 7$), `byOc` Q30 summation, and full `E(D15, D15) = 0.004675354498` | **PASS** | `V` / `C` |
| **Vector 3** | Direct lower crosses `C(D15, D3/D5/D7)` & propagated `C(D15, D13_B37)`, plaquette conflict mask (`popcount == 13`), exact `D15_INC = 0.017339943811` (hyb) / `0.017479588050` (cons), zero double-subtraction or missing `pure15` terms | **PASS** | `V` / `C` |
| **Vector 4** | $W_S^{(p)}, W_T^{(p)}$ direct Gauge-Tree HC cross on `mixed15 × (D>=17)_odd`, `2*C(D15, (D>=17)_odd) = 0.005054902748` (`p = 31/20`), `2*C(D<=16, D>=17) = 0.048305994672`, and exact `S = 10^30` replay of **`0.202515975005`** (hyb) / **`0.202731571150`** (cons) | **PASS** | `V` / `C` |
| **Vector 5** | Support census exact match with Batch 27 (`222,994` raw orbits, `278,878,275` supports, `385,390,656` modes), clean-room `oc = 3, 5` enumeration, `maxLabel <= 5` proof, and bit-for-bit cross-batch consistency (Batches 17–39) | **PASS** | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND.**  
Batch 41's `E(mixed15) <= 0.003693543205` (sector-best), `E(D15, D15) <= 0.004675354498`, `D15_INC = 0.017339943811` (hyb) / `0.017479588050` (cons), `2*C(D15, (D>=17)_odd) <= 0.005054902748`, `2*C(D<=16, D>=17) <= 0.048305994672`, and zero-missing-pieces $\beta = 1$ full ledger totals (**`0.202515975005`** hybrid `D9`, **`0.202731571150`** conservative `D9`, `13.84x` Dot's cap `0.014634589613`) are mathematically sound and independently verified (conditional `C` on Dot's upstream `07:45`/`08:15` certified inputs). Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — Batch 38 21-Key Tightening, 12-Thread `SharedArrayBuffer` Concurrency & IEEE-754 Rounding (`V` / `C` — PASS)

- **`min(fallback, sectorData)` 21-Key Tightening (`V` / `C`):** Clean-room parsing of `pure15_profile_sharpen_batch30.js` (`|fb1| = 170`, `|fb2| = 54`, `|sd| = 45`, all valid strictly positive 4-sector tuples) plus the `16` base norms in `mixed15_sharpen_batch41.js` reproduces `229` canonical 2D Schatten-3 norms (`213` loaded + `16` base) and exactly **`21` tightened keys** (`20` keys where `fallback < sectorData` among the `45` overlapping keys, plus `1` base key tightened). Because every table entry is an independent certified upper bound on $\|T_{\text{ext}}\|_3^3 = \sum_{s=0}^3 \|T_{\text{ext}, s}\|_{\text{op}}^3$, taking per-key `min` is 100% mathematically sound. Strong-coupling lower bounds strictly hold ($L_3 = 1.020883 < Z_{\text{up}} = 1.049251$, $r_1(1)^3 = 0.013858 < \|T_{0:1,1:1}\|_3^3 = 0.027102$).
- **12-Thread `SharedArrayBuffer` Concurrency & Shard Boundaries (`V`):**
  - `gen_mixed15` shards `21,839` `odd[3..13]` base orbits round-robin across `12` workers; because `+2` additions preserve edge parity, odd-spin bases uniquely partition `mixed15` with zero overlap or omissions.
  - `SharedArrayBuffer` buffers (`weightsBuf`, `i0Buf`, `i1Buf`, `i2Buf`) are allocated and populated strictly on the main thread prior to launching `eval_prof_tasks`, and are strictly **read-only** inside all worker threads (`0` SAB write matches).
  - `eval_pairwise` slices `rowsM15` (`N = 288,758`) via `Math.floor(i * N / 12)` .. `Math.floor((i + 1) * N / 12)`, verified to be an exact gapless, overlap-free partition of `0..N-1` (tested on `N = 288,758` and edge cases `1..100`).
  - Cyclic axis rotation `rotq(q, j)` and 3-slice canonicalization (`kMax = 72` for `qRot in {1, 7}` where $y \leftrightarrow z$ preserves $q_y = q_z$; `kMax = 36` for `qRot in {2, 4}` where $y \leftrightarrow z$ exchanges $q = 2 \leftrightarrow 4$) verified directly across all `81` edges × `3` axes (`|TS| = 1296`, `|TS1| = 432`).
- **IEEE-754 Outward Rounding (`V`):** Static audit confirms zero `Math.sqrt` calls, `Math.pow` used only in 2 integer hash-key loops (`16^i` with max key `< 15 * 16^12 < 2^52 < 2^53`, never in any numerical bound), strict `>= 1e-180` and `<= 10^7` guards, and active uncanonicalized `BigInt` spot-check assertions (`20/20` self, `5/5` per lower cross). Worst-case binary64 lower-bound factor is `1.0000009526 > 1` at the `N = 10^7` guard (**`859.0x` margin**) and `1.0000009535 > 1` at actual max `nG = 1,570,152` (**`5,470.8x` margin**). A 200-trial adversarial skewed Float64 vs exact Q30 `BigInt` stress test passed **200/200** (min relative margin `+9.537e-07`).

### Vector 2 — Sector-by-Sector Best (`B41 prof` Single + `B27 HG` Triple) & Full `E(D15, D15)` (`V` / `C` — PASS)

- **$\mathbb{Z}_2^3$ Center-Charge Orthogonality (`V`):** Explicitly verified on $C_3^3$ that all `81` plaquettes cross each center slab an even number of times (`0` or `2`), so the Wilson measure $\mu$ is strictly $\mathbb{Z}_2^3$-invariant. Every odd-degree spin network in Single ($q \in \{1, 2, 4\}$, popcount `1`) or Triple ($q = 7$, popcount `3`) has exact zero mean $\mathbb{E}_\mu[\varphi_a] = 0$, and any two distinct sectors $q \ne q'$ are separated by at least one center generator $Z_k$, forcing $\operatorname{Cov}_\mu(\varphi_a, \varphi_b) = 0$ identically. Hence $E(\text{m15}, \text{m15}) = E(\text{m15}_S) + E(\text{m15}_T) \le \min(U_S^{\text{B41}}, U_S^{\text{B27}}) + \min(U_T^{\text{B41}}, U_T^{\text{B27}})$ is 100% rigorous (verified on `200/200` trials). Moreover, `greedyRowPsdSplit` on `D3/D5/D7` touches only Single (`D3_T = D5_T = D7_T = 0`), where `B41 prof` wins, never mixing `B27 HG` Triple into `selfRowVals`.
- **Exact Q30 Replay (`V` / `C`):** `byOc` sums bit-for-bit to `M15_S_prof = 0.002953056374`, `M15_T_prof = 0.000901632794`, `M15_TOT_prof = 0.003854689167`. Taking sector-best gives `M15_S = 0.002953056374` (`B41 prof`), `M15_T = 0.000740486831` (`B27 HG`), `M15_TOT = 0.003693543205`. Combining with Batch 30 `pure15` gives **`E(D15, D15) = 0.004675354498`** (`S = 0.003750933311`, `T = 0.000924421188`; the `+9e-12` conservative increase in `T` over Batch 30's `0.000924421179` is due to importing `P15_T` and `B27_M15_T` as `10^-12` ceilings — strictly conservative).

### Vector 3 — Direct Lower Crosses `C(D15, D3..D13)` & Full `D15_INC` (`V` / `C` — PASS)

- Verified `81` plaquettes and `popcount(conf[e]) == 13` for all `81` links (uniform-$r_n(4)$ conditional independence graph).
- Independently replayed all 3 Q30 PSD entries in `mixed15_batch41_q30.json` bit-for-bit (`D3 = 0.003919267570`, `D5 = 0.000862479476`, `D7 = 0.001072673006`) and Batch 37's `E(D13, D13) = 0.001461029241` (`S = 0.001183115794`, `T = 0.000277913448`).
- Verified all 6 odd lower crosses include both `pure15` and `mixed15` with zero double-subtraction or missing terms: `C(D15, D3) = 0.000181516120`, `C(D15, D5) = 0.000092085786`, `C(D15, D7) = 0.000775896755`, `C(D15, D9) = 0.001271515529` (hyb) / `0.001341337648` (cons), `C(D15, D11) = 0.001397812572`, `C(D15, D13) = 0.002613467898`.
- Exact replay: **`D15_INC_HYB = 0.017339943811`** and **`D15_INC_CONS = 0.017479588050`**.

### Vector 4 — $W_S^{(p)}, W_T^{(p)}$ Direct HC Cross & Exact `S = 10^30` Full Ledger Replay (`V` / `C` — PASS)

- Verified exact integer $s^{81} \le (p - 1)^{55}$ across all `9` `wpTable` entries plus all `HG-grid.json` and `HG-direct-grid.json` points, strict monotonicity of `W_S^(p)` and `W_T^(p)` across sorted `p`, Bessel submultiplicativity $r_n(1)^{\text{up}} \le (r_1(1)^{\text{lo}})^n$ ($n = 2 \dots 14$), and `IvalFrac` tail ratio at $k = 46$, $p = 9/5$ (`0.005867 << 0.5`). Confirmed `W_S^(p)` already sums over all `3` Single sectors via full `ts`-orbit size `N` (matching `hc_m15` without an extra `3x` factor).
- Clean-room `fractions.Fraction` + `ceil_isqrt` replay at `S = 10^30` independently reproduced:
  - `E(D >= 16) === 143982203939565372038128425182` and `E(D >= 17) = 0.064324460759`.
  - **`2*C(D15, (D>=17)_odd) = 0.005054902748`** (`S = 0.002027634203`, `T = 0.000499817172`; winning `p = 31/20` on `mixed15` in both sectors).
  - **`2*C(D<=16, D>=17) = 0.048305994672`**.
  - **Full Batch 41 totals:** **`0.202515975005`** (hyb `D9`) and **`0.202731571150`** (cons `D9`).

### Vector 5 — Support Census & Cross-Batch Consistency (`V` — PASS)

- **Exact Batch 27 Census Match (`V`):** `222,994` raw orbits (`288,758` `splitRows`, `197,572` split orbits, `0` bridge fallbacks, `maxLabel = 5`), `219,209,760` Single + `59,668,515` Triple = **`278,878,275`** supports, `301,558,302` Single + `83,832,354` Triple = **`385,390,656`** modes, and `D3 = 27`, `D5 = 324`, `D7 = 7,047`.
- **Clean-Room Python Enumeration & `maxLabel <= 5` Proof (`V`):** Independently enumerated `mixed15` for `oc = 3` (`(27, 185, 118206, 148014)`) and `oc = 5` (`(324, 547, 506736, 652212)`), matching Batch 27 Table 2A bit-for-bit, and verified `|stab_ts(m)| === |stab_ts1(m)|` for `q = 1` supports (validating `extractOrbitsFromE0`). On simple graph $C_3^3$ (`81` edges, no parallel edges or self-loops), the SU(2) triangle inequality at both endpoints of any edge $e$ enforces $D \ge 3 n_e \implies n_e \le \lfloor 15 / 3 \rfloor = 5$ universally.
- **Cross-Batch Consistency (`V`):** Verified every imported constant across Batches 17–39 (`D<=11 + D12 == E_le12`, Batch 27 `mixed15`, Batch 30 `pure15` & `C_p15_D3..D11`, Batch 34 unchanged HC blocks, Batch 37 `D13` & `C_d13`, Batch 39 `D14/D16` & baseline totals) bit-for-bit at `10^-12`.
