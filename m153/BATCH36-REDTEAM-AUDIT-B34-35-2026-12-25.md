# Batch 36 — Hostile Red Team Audit of Batch 34 (`D16` & `D<=16 × D>=17` HC Cross) and Batch 35 (Wall 2 2-Slice OS Disproof & UV OS-Positivity Inheritance) (2026-12-25)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- **Batch 34:** [d16_directed_bound_batch34.js](file:///D:/yang-mills-wilson-audit/m153/d16_directed_bound_batch34.js), [high_low_hc_cross_d16_batch34.py](file:///D:/yang-mills-wilson-audit/m153/high_low_hc_cross_d16_batch34.py), [BATCH34-D16-AND-HC-CROSS-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH34-D16-AND-HC-CROSS-2026-12-25.md)
- **Batch 35:** [wall2_os_transfer_batch35.py](file:///D:/yang-mills-wilson-audit/m153/wall2_os_transfer_batch35.py), [BATCH35-WALL2-OS-POSITIVITY-AND-RG-THEOREM-2026-12-25.md](file:///D:/yang-mills-wilson-audit/m153/BATCH35-WALL2-OS-POSITIVITY-AND-RG-THEOREM-2026-12-25.md)

**Clean-Room Verification Script:** [redteam_audit_b34_35_batch36.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b34_35_batch36.py) (`py`, exit code `0`, `4.83s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | Batch 34 `D16` partition completeness (`mixed16` + `20` `pure16` partitions, `[4,12]`/`[3,13]` streaming), `q=0` (`E0=81`) vs `q=3` (`E0=54`) symmetry, `splitModes` (`maxLabel=5`), HC constants | **PASS** | `V` |
| **Vector 2** | Batch 34 `E(D>=17)` (`0.064324460759`), `pure16` $N_p$-free HC cancellation at `p=31/20`, and exact `10^30` replay of `0.381477826389` (hyb) / `0.381649948017` (cons) | **PASS** | `V` / `C` |
| **Vector 3** | Batch 35 8-link 3D spatial loop $\Gamma$ & `L_s=2` / `L_s=3` Polyakov loop counterexamples | **FAIL (8-link loop $\Gamma$ broken; Theorem 1(2) repairable)** | `V` |
| **Vector 4** | Batch 35 Lüscher–Weisz ghost dispersion (`w_ghost = -6 - bp/br`, collision at `-1/8`), 1+1D strip $\mathcal{K}$, and UV OS-Positivity Inheritance Theorem (Theorem 3) | **PASS** *(2 minor caveats documented)* | `V` / `C` |
| **Vector 5** | Cross-batch bit-for-bit `10^-12` consistency of all `23` imported Batch 34 constants against Batches 17–30 & Dot | **PASS** | `V` / `C` |

**Overall Verdict:**
- **Batch 34 (`D16` & sub-`0.40` ledger):** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND.** The zero-missing-pieces $\beta = 1$ full ledger totals (**`0.381477826389`** hybrid `D9`, **`0.381649948017`** conservative `D9`, `26.07x` Dot's cap `0.014634589613`) are mathematically sound and independently replayed bit-for-bit at `S = 10^30` (conditional `C` on Dot's upstream `07:45`/`08:15` certified inputs).
- **Batch 35 (Wall 2 OS Disproof & UV OS-Positivity Inheritance):** **1 GENUINE COUNTEREXAMPLE BUG EXPOSED (NON-FATAL TO THEOREM 1(2)).** The specific 8-link 3D spatial loop $\Gamma$ claimed in Batch 35 Theorem 1(2) does **NOT** give $\mathrm{Cov}(W_\Gamma(1), W_\Gamma(0)) < 0$ — Batch 35 omitted `5` pinched-cap connected tilings at the exact same $O(\epsilon^8)$ order, making the true leading-order covariance **strictly positive for all real $\beta_r$** (discriminant `-23 < 0`). However, Theorem 1(2) itself **still holds**: both the $L_s = 2$ Polyakov-loop counterexample (with minor `O(\beta_r^3)` precision note on $T \ge 4$) and a repaired 18-link 2D planar L-shape loop $\Gamma_{\mathrm{rep}}$ on $\mathbb{Z}^4$ genuinely break link-reflection positivity for $\beta_r < 0$. Theorem 2 (Lüscher–Weisz ghost) and Theorem 3 (UV OS-Positivity Inheritance) **PASS**.
- Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — Batch 34 `D16` Partition Completeness, Symmetry & HC Constants (`V` — PASS)

- **Exhaustive Partition Completeness:**
  - Every valid `D16` spin-network basis function has even total doubled-spin degree $16$ and an Eulerian odd-label subgraph of even size `oc`. Because the $3^3$ torus $C_3^3$ is simple of girth 3, `oc = 2` is impossible, so `mixed16` (`oc in {0, 4, 6, 8, 10, 12, 14}`) $\sqcup$ `pure16` (`oc = 16`) is an exact partition of all `D16` supports.
  - Clean-room enumeration of all integer partitions of `16` into parts $\ge 3$ gives **`21`** partitions: **`1`** simple (`[16]`) + **`20`** nonsimple (`18` in `ns16PartsNo12_13` + `[4, 12]` + `[3, 13]`) — exact match with `d16_directed_bound_batch34.js`.
  - Verified clean-room on $C_3^3$: `|L[3]| = 27` with unique `c3_at0` (`q = 1`); `|L[4]| = 81` with **every** 4-cycle having `q = 0` (`4` at `e0`). Thus `[4, 12]` and `[3, 13]` streaming via `dfs12`/`dfs13` covers every `e0`-incident support without omission.
- **Symmetry & `e0`-Incidence Double-Counting:**
  - Verified clean-room `|ts| = 1296` (`81` edges $\times$ `16` preimages of `e0` each) and `|ts3| = 432` (`54` x/y-edges $\times$ `8` preimages each, `27` z-edges $\times$ `0`), and verified every element of `ts3` fixes `q = 3`. Every `q = 3` Eulerian graph has $\ge 6$ x/y-edges (`denom >= 6 > 0`), so $|O| = \frac{54 \cdot |O \cap \mathcal{X}_0|}{|m \cap E_0|}$ with `multQ = 3` is exact.
- **Clean-Room `mixed16` `oc = 0` Audit (`rec0` Deficit Pruning):**
  - Proved the invariant of `rec0` (at every `def == 0` node, all remaining edges in $M \setminus S$ are $\ge \text{at}$; each $+2$ edge addition reduces `def` by at most `2`, so `def > 2 * rem` never prunes a valid completion) and independently reproduced the `oc = 0` census in Python: **`83`** orbits, **`46,332`** supports, **`52,488`** modes (`maxLabel = 4`) — exact match with Batch 34.
- **`splitModes` Guard & Hypercontractive Constants:**
  - `splits` is gated by `f1 > 0 && f2 > 0 && !f3 && !f4` (`maxLabel <= 2` on every split-eligible orbit), while `MAX_LABEL_CAP = 8 >= maxLabel = 5` for `Vgen`.
  - Verified exact integer inequality $s^{81} \le (p - 1)^{55}$ across all 4 `0815-direct` points, including winning `(p = 3/2, s = 1249/2000, N_p = 15715)` (margin `3.318e-19`), and strict Bessel ratio monotonicity $r_m(4) < r_m(4p)$ for $m = 1\dots 16$.

### Vector 2 — Batch 34 `E(D>=17)`, `pure16` $N_p$-Free HC Cancellation & Full Replay (`V` / `C` — PASS)

- **Exact `E(D>=16)` & `E(D>=17)` Replay:** Clean-room `S = 10^30` replay reproduces Dot's `E(D>=16) = 143982203939565372038128425182` bit-for-bit, `E(D>=17) = 0.064324460759`, and exact odd-tail invariance `E(D>=17)_odd === E(D>=16)_odd`.
- **Exact `pure16` $N_p$-Free HC Cancellation at `p = 31/20`:**
  - Because every $a \in \text{pure16}_q$ has $\lambda_a = r^{16}$ identically, $\lambda_a (r/s)^{18} = (r/s)^2 s^{-16} \lambda_a^2$, so $N_p$ is absorbed identically into $E_{\text{HG}}^{(p)}(\text{pure16}_q)$.
  - In $q = 0$ (Neutral), $\mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] \le 2\mathbb{E}_{\mu_p}[\varphi_a^2] + 2 m_a^2 \le 2 V_a^{(p)} + 2 V_a^{(1)} \le 4 V_a^{(p)}$ (using $V_a^{(1)} \le V_a^{(p)}$ from $r_m(4) < r_m(4p)$), justifying the factor `4`.
  - Clean-room replay reproduces `cN_hc = 0.000755116594`, `cD_hc = 0.000494671395`, and `C(D16, (D>=17)_even) = 0.007759663995`.
- **Full `S = 10^30` Ledger Replay:** Independently replayed `D16_INC = 39505906377786602839081834632` (`0.039505906378`), `2*C(D<=16, D>=17) = 0.141664162015`, and full totals **`0.381477826389`** (hybrid `D9`) and **`0.381649948017`** (conservative `D9`) — exact bit-for-bit match, zero sign, factor-of-2, or rounding errors.

### Vector 3 — Batch 35 8-Link 3D Spatial Loop & Polyakov Counterexamples (`V` — FAIL on 8-Link Loop, Repairable)

- **GENUINE BUG EXPOSED — Batch 35's 8-Link 3D Spatial Loop $\Gamma$ Fails to Be Negative (`FAIL`):**
  - Batch 35 Theorem 1(2) claims that for the 8-link 3D loop $\Gamma = \partial(p_1 \cup p_2 \cup p_3) \subset \{t = 1\}$,
    $$\mathrm{Cov}\bigl(W_\Gamma(1), W_\Gamma(0)\bigr) = \frac{1}{4}\left(\frac{\beta_p}{4}\right)^6\left[\left(\frac{\beta_p}{4}\right)^2 + \frac{\beta_r}{4}\right] + \text{h.o.} < 0 \quad \text{for } \beta_r < -\frac{\beta_p^2}{4}.$$
  - **Exact Enumeration Disproof:** Letting $x = \beta_p/4 \sim \epsilon$ and $y = \beta_r/4 \sim c\epsilon^2$, exact enumeration of all connected tilings of $\Gamma(1) \cup \Gamma(0)$ with weight $w = d_x + 2 d_y \le 8$ yields `{(4, 2): 2, (6, 1): 5, (8, 0): 6}` — Batch 35 counted only the cylinder $\Gamma \times [0, 1]$ (`x^8 + x^6 y`) and **omitted `5` pinched-cap connected tilings** (pinching $p_3$, $p_2$, $p_1 \cup p_2$, $p_1 \cup p_3$, or $p_2 \cup p_3$ at $t=0,1$, all of the exact same order $O(\epsilon^8)$!).
  - The true leading-order covariance is
    $$\mathrm{Cov}\bigl(W_\Gamma(1), W_\Gamma(0)\bigr) = \frac{1}{4} x^4 \left(2 y^2 + 5 x^2 y + 6 x^4\right) + O(\epsilon^{10}) = \frac{1}{4} x^8 \left(2 u^2 + 5 u + 6\right) + O(\epsilon^{10}), \quad u = \frac{4\beta_r}{\beta_p^2}.$$
    Its discriminant is $\Delta = 5^2 - 4(2)(6) = \mathbf{-23 < 0}$, so it is **strictly positive for ALL real $\beta_r$** (minimum $+\frac{23}{32} x^8 > 0$ at $\beta_r = -\frac{5}{16}\beta_p^2$)!
- **Theorem 1(2) Still Holds — Verified Repair on $\mathbb{Z}^4$ (`V`):**
  - Replace $\Gamma$ with the 18-link 2D planar L-shape loop $\Gamma_{\mathrm{rep}} \subset \{t = 1, z = 0\}$:
    $$(0,0) \xrightarrow{+4\hat x} (4,0) \xrightarrow{+3\hat y} (4,3) \xrightarrow{-2\hat x} (2,3) \xrightarrow{+2\hat y} (2,5) \xrightarrow{-2\hat x} (0,5) \xrightarrow{-5\hat y} (0,0).$$
    Because $\Gamma_{\mathrm{rep}}$ has area $A = 16$, perimeter $L = 18$, and minimum row/column width $2$ (zero 3-edge teeth), every proper pinched-cap surface has weight $\ge 20 > 18$, making the cylinder $\Gamma_{\mathrm{rep}} \times [0, 1]$ the **unique** $O(\epsilon^{18})$ connected tiling:
    $$\mathrm{Cov}\bigl(W_{\Gamma_{\mathrm{rep}}}(1), W_{\Gamma_{\mathrm{rep}}}(0)\bigr) = \frac{1}{4} x^{18}(1+u)^3(1+2u)(1+3u+u^2)(1+4u+3u^2) + O(\epsilon^{20}),$$
    which is strictly negative for $u = -0.6$ (`-0.001802`) and $u = -2.0$ (`-15.0`).
- **`L_s = 2` & `L_s = 3` Polyakov Counterexamples (`V` — PASS with minor precision note):**
  - Verified exact $\frac{1}{4} I_2(2\beta_r)/I_1(2\beta_r) = -0.0186800806 < 0$ at $\beta_r = -0.15$ (Gauss–Legendre quadrature diff `1.04e-17`) and strictly negative for all $\beta_r < 0$. *(Minor precision note: exact on a $2\times 2$ torus / single slab; on a $2\times T$ cylinder with $T \ge 4$, integrating out the $1\times 2$ temporal rectangles adds $+ O(\beta_r^3)$ corrections, which `wall2_os_transfer_batch35.py` line 489 noted but `BATCH35.md` omitted.)*
  - Verified $L_s = 3$ Polyakov loop at $\Delta t = 2$: $\frac{1}{4}(\frac{\beta_r}{4})^3 = \frac{\beta_r^3}{256} + O(\beta_r^5) < 0$.

### Vector 4 — Lüscher–Weisz Ghost Collision & UV OS-Positivity Inheritance Theorem (`V` / `C` — PASS)

- **Lüscher–Weisz Tree-Level Dispersion (`V`):** Independently verified exact algebraic factorization $Q(w) = (\beta_p + 4\beta_r)(2-w) + \beta_r(4-w^2) = -\beta_r(w-2)(w - w_{\mathrm{ghost}})$ with $w_{\mathrm{ghost}} = -6 - \beta_p/\beta_r$, collision at $\beta_r/\beta_p = -1/8$, opposite-sign derivative (negative residue) for $-1/8 < \beta_r/\beta_p < 0$, and complex-conjugate roots for $-1/4 < \beta_r/\beta_p < -1/8$. Also reproduced the 1+1D $SU(2)$ strip transfer operator $\mathcal{K} = D_{\beta_p} C_{\beta_r} D_{\beta_p}$ and its `(-, +, -)` $C_{\mathrm{OS}}(\Delta t = 1, 2, 3)$ alternation.
- **UV OS-Positivity Inheritance Theorem (Theorem 3) Spectral Audit (`V` / `C`):**
  - **No Hidden Loophole in the Spectral-Gap Step:** At fixed $a > 0$, $\mathrm{spec}(H_a) \cap (0, m) = \emptyset$ does **NOT** require uniformity of the prefactor $C_F$ across $F$ — it requires only that for each fixed $F$ in a generating algebra $\mathcal{A}_{\mathrm{loc}}$ whose image is dense in $\mathcal{H}_a$, $C_F < \infty$ is independent of $t$. Since $d\rho_F(E) \ge 0$, $\int_0^\infty e^{-Et} d\rho_F(E) \le C_F e^{-mt}$ for all $t \in a\mathbb{Z}_{\ge 0}$ forces $\rho_F([0, m-\epsilon]) \le C_F e^{-\epsilon t} \to 0$, hence $P_{H_a}([0, m)) \psi_F = 0$ on a dense subspace of $\mathcal{H}_a \ominus \mathbb{C}|\Omega_a\rangle$.
  - **Two Minor Caveats Documented:**
    1. *Notation:* $\langle (\theta F)(t) F(0) \rangle_{\mu_a, c}$ should be written $\langle (\theta F)(-t) F(0) \rangle_{\mu_a, c} = \langle (\theta F)(0) F(t) \rangle_{\mu_a, c} = \langle \psi_F, T_a^{t/a} \psi_F \rangle_{\mathcal{H}_a}$ for $t \ge 0$.
    2. *Continuum-limit obligations:* Uniformity of $C_{F_a}$ as $a \to 0$ (along with non-triviality/wave-function renormalization so the continuum two-point function neither diverges nor collapses to zero) and control of the conditional fluctuation measure $\mu_a(dU \mid \mathcal{R}(U) = V)$ remain genuine open Wall 2 obligations (the latter is already honestly noted in Batch 35).

### Vector 5 — Cross-Batch Consistency (`V` / `C` — PASS)

- Programmatically verified all **`23`** imported constants in `d16_directed_bound_batch34.js` and `high_low_hc_cross_d16_batch34.py` (`E_le12`, `D13_INC_HYB/CONS`, `D14_INC`, `D15_INC_HYB/CONS`, `D13_S/T`, `D14_N/D`, `P14_N/D`, `M14_N/D`, `D15_S/T`, `P15_S/T`, `M15_S/T`, `B30_FULL_HYB/CONS`, `B30_CROSS_2WAY`) against Batches 17–30 — **100% bit-for-bit match at `10^-12`**.
