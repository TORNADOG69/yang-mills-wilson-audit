# Batch 32 — Hostile Red Team Audit of Batches 21, 22, 26, and 27 (2026-12-25)

**Division:** Adversarial Red Team Division (Breaker)  
**Targets Audited:**
- [mixed13_directed_bound_batch21.js](file:///D:/yang-mills-wilson-audit/m153/mixed13_directed_bound_batch21.js) (`mixed13` & full `D13`, ledger `1.096558819405`)
- [pure14_directed_bound_batch22.js](file:///D:/yang-mills-wilson-audit/m153/pure14_directed_bound_batch22.js) (`pure14`, self `0.000110259595`, lower inc `0.002172167543`)
- [mixed14_directed_bound_batch26.js](file:///D:/yang-mills-wilson-audit/m153/mixed14_directed_bound_batch26.js) (`mixed14` & full `D14`, ledger `0.755516152493`)
- [d15_directed_bound_batch27.js](file:///D:/yang-mills-wilson-audit/m153/d15_directed_bound_batch27.js) (unified `D15`, ledger `0.593238121455`)

**Clean-Room Verification Script:** [redteam_audit_b21_27_batch32.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b21_27_batch32.py) (`py`, exit code `0`, `35s`).

---

## Executive Verdict (`V / FAIL / C`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | `splitModes` SU(2) theta/bridge variance formulas, intertwiner orthonormality, projected-Haar soundness (`B21, B26, B27`) | **PASS** | `V` |
| **Vector 2** | `(p, s, N_p)` hypercontractive condition $s^{81} \le (p-1)^{55}$, `IvalFrac` / `r_n(1)` / `r_n(4p)` / `capTab` outward ceilings (`B21, B26, B27`) | **PASS** *(1 minor provenance note, non-blocking)* | `V` / `C` |
| **Vector 3** | Centered vs. uncentered Neutral `q = 0` PSD trace dominance & off-diagonal PSD Cauchy–Schwarz (`B26`) | **PASS** | `V` |
| **Vector 4** | Exact `Fraction` + `isqrt_ceil` replay of `B21, B26, B27` ledgers, `E(D >= 14/15/16)`, parity-aware crosses, and $7 \times 7$ `D<=15` completeness | **PASS** | `V` / `C` |
| **Vector 5** | `WD = 243n` integrality/cancellation & two-axis-type `t = 2` (`Hsize = 432`, `perm[3] === 3`) on `q = 3` (`B22`) | **PASS** | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND.**  
The drop in the zero-missing-pieces $\beta = 1$ ledger from `1.733382672259` (Batch 15) to **`0.593238121455`** (Batch 27) is mathematically sound and arithmetically verified (conditional `C` on Dot's upstream `08:15` certified inputs: `HG-direct-grid.json`, `HG-grid.json`, `far-tail-independent-output.txt`, `D<=12` caps, and 2D/3D transfer spectra). The fixed $\beta = 1$ seed remains **OPEN** (`40.54x` Dot's cap `0.014634589613`), and no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — `splitModes` SU(2) Theta/Bridge Formula & Intertwiner Soundness (`V` — PASS)

- **Exact Fourier Decomposition via 24-Point Hurwitz 5-Design:** Because $|\varphi(g_1, g_2, g_3)|^2$ is quadratic in $g_1 \in SU(2)$ and quadratic in $g_2 \in SU(2)$, the 24-element binary tetrahedral group $2T$ integrates every Haar expectation over $S^3$ identically (exact spherical 5-design). Writing $|\varphi(g_1, g_2, g_3)|^2 = F_{00} + F_{10}(g_1) + F_{01}(g_2) + F_{11}(g_1, g_2)$ into $(j_1, j_2) \in \{0, 1\}^2$ channels and maximizing over $4{,}216$ triples $(g_1, g_2, g_3) \in SU(2)^3$ (extremal Pauli/identity points + $4{,}000$ random Haar triples) across $(x, y) \in [0, 1]^2$:
  - **Bridge:** $F_{00} = 1$, $\sup F_{10} = \sup F_{01} = \frac{1}{3}$, $\sup F_{11} = \frac{11}{3}$ — exact match to `Q + ce(x + y, 3n) + ce(11n * mul(x, y), 3n)`. Worst `exact - code_ub = +8.882e-16`.
  - **Theta:** $F_{00} = 1$, $\sup F_{10} = \sup F_{01} = 2$, $\sup F_{11} = 7$ — exact match to `Q + 2n * (x + y) + 7n * mul(x, y)`. Worst `exact - code_ub = +3.553e-15`.
  - **Monotonicity under arbitrary staple couplings $\beta_e \le 4p$:** Although $F_{10}, F_{11}$ can be negative ($\min F_{10} = -1$ for bridge, $-2/3$ for theta), each term is bounded separately by its positive supremum $c_1, c_2 > 0$, so $F_{00} + x_{\text{act}} F_{10} + y_{\text{act}} F_{01} + x_{\text{act}} y_{\text{act}} F_{11} \le 1 + c_1(x + y) + c_2 xy$ holds for all $0 \le x_{\text{act}} \le x$, $0 \le y_{\text{act}} \le y$, and all $g_3 \in SU(2)$ (no independent edges needed on the adjoint path `ae`).
- **Entangled / Multi-Cycle / Internal Crossing Intertwiners:**
  - Verified directly from exact SU(2) Clebsch–Gordan matrices and Casimir $J^2$ invariant subspaces:
    - Multi-cycle endpoint `(1, 1, 1, 1, 2)` ($\dim = 3$): the 2 `splitModes` vectors have exact Gram matrix $I_2$, leaving 1 orthogonal complement mode bounded by `Vgen`.
    - Triple-cycle endpoint `(1^6, 2)` ($\dim = 9$): the 3 `splitModes` vectors have exact Gram matrix $I_3$.
    - Internal adjoint-fundamental crossing `(1, 1, 2, 2)` ($\dim = 2$): decoupled singlet mode is a unit invariant vector, leaving 1 complement mode bounded by `Vgen`.
  - **Edge-case guards verified:** `walkPath(ae, u)` throws on any disconnected adjoint cycle (so `splits` never fires on disconnected adjoint components); `f3 = f4 = 0` prevents parallel spin-1/spin-2 overlap; `mult4` packed 4-bit keys in Batch 27 stay strictly below $16^{13} = 2^{52} < 2^{53} = \text{MAX\_SAFE\_INTEGER}$.

---

### Vector 2 — `(p, s, N_p)` Hypercontractive Condition & Bessel Ceilings (`V` / `C` — PASS)

- **Hypercontractive Condition:** All `109` `(p, s, N_p)` tuples across `HG-direct-grid.json`, `HG-grid.json`, and hardcoded entries in Batches 21, 26, and 27 were verified in exact Python `Fraction` to satisfy $p \in (1, 2]$ and $s^{81} \le (p - 1)^{55}$:
  - `p = 29/20`, `s = 2907/5000`, `N_p = 5861` (winner in Batches 21 & 26): $s^{81} / (p - 1)^{55} = 0.990350589764 \le 1$.
  - `p = 3/2`, `s = 1249/2000`, `N_p = 15715` (winner in Batch 27): $s^{81} / (p - 1)^{55} = 0.988047039103 \le 1$.
  - `p = 31/20`, `s = 6663/10000`, `N_p = 43248`: $s^{81} / (p - 1)^{55} = 0.993818215396 \le 1$.
- **Exact Bessel Enclosures:** Clean-room Python `Fraction` Taylor series ($K = 65$ + rigorous geometric tail bound) verified that JS `IvalFrac(num, den, n)` and `r_n(x)` strictly enclose $I_n(x)$ and strictly upper-bound $I_{n+1}(x)/I_1(x)$ for all $x \in \{1, 4\cdot 1.42, 4\cdot\frac{29}{20}, 6, 4\cdot\frac{31}{20}, 8\}$ and $n = 1 \dots 15$.
- **Minor Provenance Hygiene Note (Non-Blocking):** Batches 21 and 26 include the hardcoded `0745-direct` point `["1.42", "0.5545", "3500"]` alongside `HG-direct-grid.json`, whereas `HG-grid.json` lists `["71/50", "1387/2500", 3501]` (`s = 0.5548`, `N_p = 3501`). Both satisfy $s^{81} \le (p - 1)^{55}$, `1.42` never won in Batches 21 or 26 (`29/20` beat it cleanly), and Batch 27 dropped it from `evalList` entirely. It remains in `hgParams` for `E(D >= 14/15/16)` only to reproduce Dot's `08:15` tail replay bit-for-bit.

---

### Vector 3 — Centered vs. Uncentered Neutral `q = 0` in `mixed14` Batch 26 (`V` — PASS)

- **Algebraic Proof:** For any finite set $S$ of observables with weights $\lambda_a > 0$, $D = \mathrm{diag}(\lambda_a) \succ 0$, raw Gram matrix $M_{ab} = \mathbb{E}_\mu[\varphi_a \overline{\varphi_b}]$, and centered covariance $C_{ab} = \mathrm{Cov}_\mu(\varphi_a, \varphi_b) = M_{ab} - \mu_a \overline{\mu_b}$:
  - Both $A = D^{1/2} C D^{1/2}$ and $B = D^{1/2} M D^{1/2}$ are **Hermitian PSD** with $B - A = (D^{1/2}\mu)(D^{1/2}\mu)^* \succeq 0$.
  - Therefore $\mathrm{Tr}(B^2) - \mathrm{Tr}(A^2) = (D^{1/2}\mu)^*(B + A)(D^{1/2}\mu) \ge 0$, giving $E_{\text{cov}}(S, S) = \sum_{a,b} |A_{ab}|^2 = \mathrm{Tr}(A^2) \le \mathrm{Tr}(B^2) = E_{\text{raw}}(S, S)$.
  - And for any off-diagonal block $C(S, T)$, block-PSD Cauchy–Schwarz gives $\|C_{ST}\|_{\mathrm{HS}}^2 \le \|C_{SS}\|_{\mathrm{HS}} \|C_{TT}\|_{\mathrm{HS}} \le \|B_{SS}\|_{\mathrm{HS}} \|C_{TT}\|_{\mathrm{HS}}$, so `psdQ(M14_N, E_B)` is 100% sound.
- **Numerical Stress Test:** 1,000/1,000 random nonzero-mean PSD covariance matrices passed with $\max(E_{\text{cov}} - E_{\text{raw}}) = -0.3326 \le 0$ and $\max(C_{\text{cov}}(A, B) - \sqrt{E_{\text{raw}}(A) E_{\text{cov}}(B)}) = -0.8341 \le 0$.

---

### Vector 4 — Parity-Aware Cross Assembly & `D<=15` Completeness (`V` / `C` — PASS)

- **Bit-for-Bit Tail Replay:** Clean-room Python `Fraction` + `BigInt` replay of `far-tail-independent-output.txt` matches Dot's exact $Q = 10^{30}$ ceilings identically:
  - `E(D >= 14) = 676869294486087075614794613748` (`0.676869294487`)
  - `E(D >= 15) = 321986530482854296144002575620` (`0.321986530483`)
  - `E(D >= 16) = 143982203939565372038128425182` (`0.143982203940`)
- **Promoted-Ceiling Consistency (`B21 -> B26 -> B27`):** Replaying every ledger from promoted `10^-12` ceilings yields values `+0` to `+5 ulp` (`<= 5e-12`) **above** each batch's exact Q30 ceiling, confirming zero under-rounding anywhere in the chain:
  - `FULL_B21`: `1.096558819405` (from promoted `10^-12` ceilings: `1.096558819410`, `+5 ulp`).
  - `FULL_B26`: `0.755516152493` (from promoted `10^-12` ceilings: `0.755516152495`, `+2 ulp`).
  - `FULL_B27`: `0.593238121455` (from promoted `10^-12` ceilings: `0.593238121458`, `+3 ulp`).
- **Completeness Matrix:** Verified all $7 \times 7 = 49$ pairs over `{D<=12, pure13, mixed13, pure14, mixed14, D15, D>=16}`:
  - Exact center-parity orthogonality ($\deg(a) \equiv \mathrm{popcount}(q(a)) \pmod 2$ on the non-bipartite $3^3$ torus) zeroes all odd $\times$ even pairs.
  - Every surviving off-diagonal pair has its `2x` factor accounted for exactly once; `D15 = pure15 ⊔ mixed15` is bounded inside one unified linear `HG(V^(3/2))` sum (legitimately eliminating any `2*sqrt(pure15 * mixed15)` cross).
  - Sector-summed PSD crosses (`S = q in {1,2,4}`, `D = q in {3,5,6}`) satisfy $\sum_{q \in S} \sqrt{a_q b_q} \le \sqrt{(\sum a_q)(\sum b_q)}$ (with exact equality by 3-fold symmetry).

---

### Vector 5 — `WD = 243n` and Two-Axis-Type `t = 2` on `q = 3` in `pure14` Batch 22 (`V` — PASS)

- **`WD = 243 = 3^5`:** Verified exact integrality of `WD * 2^k * 5^l / (3^k * 15^l) = 3^(5 - k - l) * 2^k` for all $k + l \le 5, l \le 1$, and verified exact `WD^2` cancellation in `den = WD * td`.
- **Two-Axis-Type `t = 2` on `q = 3`:**
  - All 72 2D spatial transforms satisfy `perm[3] === 3` and preserve the $q = 3$ spatial homology class along the uncharged axis `t = 2`.
  - Group orders match identically: `type 0` (`Taxes = [0, 1]`, `perm[1] === 1`, `Hsize = 36 * 6 = 216`, `Taxes * Hsize = 432`) and `type 1` (`Taxes = [2]`, all 72 transforms, `Hsize = 72 * 6 = 432`, `Taxes * Hsize = 432`), both equal to $|G_{q=3}| = 432$.
  - Clean-room invariance test on 5 random `q = 3` profile pairs $\times$ all 432 elements of $H_1$ (`2,160` checks): `delta[0] ^ delta[1] ^ delta[2] == 3` preserved identically, `432 % |orb| == 0`, and $\max |\text{raw}(g(a), g(b)) - \text{raw}(a, b)| = 4.547 \times 10^{-13}$ (machine zero).
