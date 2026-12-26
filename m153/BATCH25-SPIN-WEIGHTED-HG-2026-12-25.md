# Batch 25 — Exact Computation Division: Spin-Weighted Exact Kinetic `HG` Generating Function on the $3^3$ Torus (2026-12-25)

**Division:** Exact Computation  
**Verification Script:** [spin_weighted_hg_batch25.py](file:///D:/yang-mills-wilson-audit/m153/spin_weighted_hg_batch25.py) (pure Python stdlib, exact `Fraction` + `ceil_isqrt`, directed rounding at scale $S = 10^{30}$, output ceilings in $10^{-12}$, runtime `45.6s`)  
**Status Labels:** `V` = proved / exact rational arithmetic or exact bit-for-bit replay, `C` = exact Boltzmann/DP Monte Carlo diagnostic (`20,000` independent exact samples/degree, standard errors explicitly reported), `N` = open / not yet computed.  
**Epistemic Guardrails:** Fixed $\beta = 1$ seed remains **OPEN**; continuum mass gap is **NOT** proved; no claim that $\beta = 1/2$ is new or first.

---

## Executive Verdict

**Route 1A (Spin-Weighted `HG` Generating Function) FAILS Batch 24's `< 3x` Kill Criterion (`V` + `C`).**

1. **Critical Soundness Finding #1 — Mandatory STF Fibonacci Factor $F_{n+1}$ (`V`):**
   In Dot's pointwise STF harmonic-tensor loop bound (`2026-12-24-r7-all-spin-harmonic-loop-diagonal-tail.md`, eq. (3)), each spin-$n/2$ edge carries a **mandatory cap-restoration Fibonacci factor** $F_{n+1}$ ($F_1=1, F_2=1, F_3=2, F_4=3, F_5=5, \dots$):
   $$\lambda_n^2 D_n(U) \le \left(\prod_e r_{n_e}(1)^2 F_{n_e+1}\right) \frac{S(n)}{\prod_e n_e!}.$$
   Consequently, the **true** per-edge suppression ratio inside Dot's STF `HG` bound is **not** $\beta_n = r_n(1)^2/r_1(1)^{2n}$ (`0.4623` at $n=2$), but
   $$\alpha_n := \frac{F_{n+1} r_n(1)^2}{r_1(1)^{2n}}$$
   which gives only **`1.0817x`** (`0.92451`) suppression per $n=2$ edge (vs `2.16x` without $F_3 = 2$).
2. **Critical Soundness Finding #2 — Structural Obstruction + Exact Submultiplicative Euler-Product Bound (`V`):**
   Dot's `G[M][q][d]` is **not** a single-link character-sum generating function; it is the exact Möbius-inverted, Walsh-twisted expansion of the **4-color non-backtracking signed Ihara–Bass determinant** $\det(I - t B_{\mathrm{twist}})^{-2}$. An arbitrary nonlinear edge weight $\alpha_{n_e}$ creates loop–loop interactions across shared edges and cannot be plugged directly into $\det(I - t B)^{-2}$. However, because $\alpha_n$ is **strictly submultiplicative** ($\alpha_{a+b} \le \alpha_a \alpha_b$, proved for all $a, b \ge 0$), replacing each primitive unoriented loop factor $(1 - \sigma_\gamma t^\ell)^{-4}$ by the exact spin-weighted multi-copy factor $f_\ell(\sigma_\gamma t^\ell) = \sum_{K \ge 0} \binom{K+3}{3} \alpha_K^\ell (\sigma_\gamma t^\ell)^K$ yields a 100% rigorous, nonnegative, exact rational upper bound `G_spin[M][q][d]`.
   - **Exact directed-rounding improvement (`V`):** `D13` drops from `0.659854832896` to `0.658318447056` (**`1.00233x`**); combined `D13..D21` drops from `1.368092844236` to `1.364768645315` (**`1.00244x`**); `D >= 22` drops from `0.000801487031` to `0.000799070740` (**`1.00302x`**).
3. **Critical Soundness Finding #3 — Batch 24's "`97.3%` `mixed13`" Was an Apples-to-Oranges Comparison (`C`):**
   Exact Boltzmann/DP Monte Carlo sampling of $\det(I - t B)^{-2}$ (`20,000` exact samples/degree) reveals that **`55.72% ± 0.35%`** of `G_HG(d=13)` is actually **`pure13`** ($\max_e n_e \le 1$, zero spin suppression!). Batch 24 compared the **$4^L$-weighted** loop-gas sum `G_HG(d=13, q=1) = 346.0M` against the **unweighted** rank count `pure13_rank = 9.22M`, attributing the `~21x` average $4^L$ loop weight on `pure13` states to `mixed13`.
4. **Ideal-Oracle Ceiling Decisively Triggers the `< 3x` Kill Criterion (`C`):**
   Even an **ideal oracle** applying exact $\prod_e \alpha_{n_e}$ to every graph in $\det(I - t B)^{-2}$ reduces `G_HG` by only **`1.053x`** at $d=13$ (`0.9493 ± 0.0006`) and **`1.207x`** at $d=21$ (`0.8285 ± 0.0013`). Even **hypothetical Fibonacci-free** re-weighting ($\prod_e \beta_{n_e}$) yields only **`1.384x`** at $d=13$ and **`2.872x`** at $d=21$ (`< 3x` across the entire `D13..D21` window). Even subtracting `pure13` (`55.7%`) completely from `G_HG(d=13)` still leaves `mixed13` at `~0.29` (`~20x` Dot's cap `0.01463`).

**Bottom Line:** Do **not** invest further effort in spin-reweighting Dot's Ihara–Bass `HG` generating function. The real bottleneck inside `HG` is global $N_p s^{-d}$ + $4^L$ pointwise loop-gas inflation, which **Route 1B** (direct profile-orbit compression + direct `P2` gauge-tree HC crosses) already crushes by `6,871x` on `pure13` and `82.5x` on `D<=12 × D>=22`.

---

## 1. Exact First-Principles Replay & Per-Edge STF Spin Weights (`V`)

### 1A. First-Principles Reproduction of Dot's `G[M][q][d]` (`V`)
Rebuilt `G_orig[M][q][d]` for $N = 90$ from scratch via the 64 missing-layer subgraphs `ms in {0,1,2,3}^3`, signed Cartesian Ihara–Bass determinants $\det(I - t B_{\mathrm{twist}})^{-2}$, Walsh transforms over `tw in 0..7`, and Möbius inversion over `ts >= ms`:
- Bit-for-bit match against `far-tail-independent-output.txt` for all $M \in \{0..3\}, q \in \{0..7\}, d \in \{0..89\}$ (`PASS`).
- Exact directed-rounding `HG` + density-mark DP (`S = 10^30`) matches Dot's `HG-stratified-far-self-amgm-final.json` bit-for-bit at `D >= 13` (`1.370834110816`) and `D >= 22` (`0.000801487031`) (`PASS`).

### 1B. Exact Directed Upper Bounds on $r_n(1)$, $\beta_n$, and $\alpha_n = F_{n+1} r_n(1)^2 / r_1(1)^{2n}$ (`V`)

Using exact 40-term Bessel series brackets for $r_n(1) = I_{n+1}(1)/I_1(1)$ and Dot's certified cap $r_{1,\mathrm{cap}} = 240193723871 / 10^{12}$ (all $\alpha_n$ rounded upward to 6 significant digits):

| $n$ | $r_n(1)$ upper | $F_{n+1}$ | $\beta_n = r_n^2 / r_1^{2n}$ upper | $\alpha_n = F_{n+1} r_n^2 / r_1^{2n}$ upper | True STF suppression $1/\alpha_n$ |
|---:|---:|---:|---:|---:|---:|
| `1` | `0.240193723870` | `1` | `1.0000000000` | `1.0000000000` | `1.0000x` |
| `2` | `0.039225104520` | `2` | `0.4622550000` | `0.9245100000` | **`1.0817x`** |
| `3` | `0.004843096752` | `3` | `0.1221460000` | `0.3664360000` | **`2.7290x`** |
| `4` | `0.000480330502` | `5` | `0.0208251000` | `0.1041260000` | **`9.6037x`** |
| `5` | `0.000039791735` | `8` | `0.0024772500` | `0.0198180000` | **`50.4592x`** |
| `6` | `0.000002829678` | `13` | `0.0002171380` | `0.0028227900` | **`354.2594x`** |
| `7` | `0.000000176245` | `21` | `0.0000146006` | `0.0003066120` | `3,261.45x` |
| `8` | `0.000000009764` | `34` | `0.0000007768` | `0.0000264105` | `37,863.7x` |
| `9` | `0.000000000487` | `55` | `0.0000000335` | `0.0000018429` | `542,614x` |
| `10` | `0.000000000022` | `89` | `0.0000000012` | `0.0000001064` | `9.40 × 10^6x` |

**Submultiplicativity (`V`):** Since $q_j(1) = I_{j+1}(1)/I_j(1)$ is strictly decreasing in $j \ge 1$ and $F_{a+b+1} = F_{a+1}F_{b+1} + F_a F_b \le 2 F_{a+1}F_{b+1}$, we have $\alpha_{a+b} \le \alpha_2 \alpha_a \alpha_b < \alpha_a \alpha_b$ for all $a, b \ge 1$; also verified directly on the rounded rational caps `alpha_hi[a+b] <= alpha_hi[a] * alpha_hi[b]` for all $a + b \le 20$.

---

## 2. Exact Rigorous Spin-Weighted Euler-Product `HG` Bounds (`V`)

For any loop multiset $\{K_\gamma\}$ over primitive unoriented non-backtracking loops $\gamma$ on a missing-layer subgraph, the edge traversal count is $n_e = \sum_\gamma K_\gamma c_\gamma(e)$. By submultiplicativity of $\alpha_n$:
$$\prod_e \alpha_{n_e} \le \prod_{\gamma\text{ prim. unoriented}} \alpha_{K_\gamma}^{\ell(\gamma)}.$$
Extracting exact signed primitive loop counts $N_+(\ell), N_-(\ell)$ from $\mathrm{Tr}(B_{\mathrm{twist}}^\ell)$ via Möbius inversion over divisors of $\ell$, replacing $(1 - \sigma_\gamma t^\ell)^{-4}$ by $f_\ell(\sigma_\gamma t^\ell) = \sum_{K \ge 0} \binom{K+3}{3} \alpha_K^\ell (\sigma_\gamma t^\ell)^K$ for $d < 36$ (and keeping the exact upper bound `G_orig` for $d \ge 36$), and applying Walsh + missing-layer Möbius inversion yields exact rational strata `G_spin[M][q][d]` verified to satisfy $0 \le G_{\mathrm{spin}}[M][q][d] \le G_{\mathrm{orig}}[M][q][d]$ everywhere.

### 2A. Individual Degrees `D13..D21` and Combined Middle Block (`V`, $10^{-12}$ ceilings)

| Degree | Batch 15 (`G_orig`) | Batch 25 (`G_spin`) | Ratio |
|---|---:|---:|---:|
| `D13` | `0.659854832896` | `0.658318447056` | `1.00233x` |
| `D14` | `0.345579023923` | `0.344759950602` | `1.00238x` |
| `D15` | `0.169621096159` | `0.169204998459` | `1.00246x` |
| `D16` | `0.078580133658` | `0.078411983072` | `1.00214x` |
| `D17` | `0.035062524217` | `0.034979673584` | `1.00237x` |
| `D18` | `0.015753846405` | `0.015715051275` | `1.00247x` |
| `D19` | `0.007110757413` | `0.007092598199` | `1.00256x` |
| `D20` | `0.002908960032` | `0.002901059687` | `1.00272x` |
| `D21` | `0.001180650331` | `0.001177296948` | `1.00285x` |
| **`D13..D21` (combined)** | **`1.368092844236`** | **`1.364768645315`** | **`1.00244x`** |

### 2B. Tail Cutoffs `D >= K` (`K = 13..28`, `V`, $10^{-12}$ ceilings)

| Cutoff | Batch 15 (`G_orig`) | Batch 25 (`G_spin`) | Ratio |
|---|---:|---:|---:|
| `D >= 13` | `1.370834110816` | `1.367500454974` | `1.00244x` |
| `D >= 14` | `0.676869294487` | `0.675167555729` | `1.00252x` |
| `D >= 15` | `0.321986530483` | `0.321190241870` | `1.00248x` |
| `D >= 16` | `0.143982203940` | `0.143651689412` | `1.00230x` |
| `D >= 17` | `0.064324460759` | `0.064166331814` | `1.00246x` |
| `D >= 18` | `0.028513637974` | `0.028440761765` | `1.00256x` |
| `D >= 19` | `0.012072580711` | `0.012040516525` | `1.00266x` |
| `D >= 20` | `0.004900755148` | `0.004887040654` | `1.00281x` |
| `D >= 21` | `0.001984908567` | `0.001979125627` | `1.00292x` |
| `D >= 22` | `0.000801487031` | `0.000799070740` | `1.00302x` |
| `D >= 24` | `0.000121869977` | `0.000121480524` | `1.00321x` |
| `D >= 26` | `0.000017611099` | `0.000017552266` | `1.00335x` |
| `D >= 28` | `0.000002347140` | `0.000002339031` | `1.00347x` |

---

## 3. Exact Boltzmann/DP X-Ray of $\det(I - t B)^{-2}$: Why Even an Ideal Oracle Fails `< 3x` (`C`)

To test whether the tiny `1.003x` gain in Section 2 is merely an artifact of ignoring shared edges between *distinct* loops, we performed exact Boltzmann/DP sampling (`20,000` independent exact samples per degree directly from the distribution of $\det(I - t B)^{-2}$ on $3^3$):

| $d$ | Pure fraction ($\max n_e \le 1$) | Ideal STF oracle $\mathbb{E}[\prod \alpha_{n_e}]$ | Hypothetical no-$F_{n+1}$ $\mathbb{E}[\prod \beta_{n_e}]$ | Vertex-factorial slack $\mathbb{E}[\frac{\prod(n_e+1)!}{\prod(k_v+1)!}]$ | Combined $\mathbb{E}[\alpha \cdot \text{fac}]$ | Combined $\mathbb{E}[\beta \cdot \text{fac}]$ |
|---:|---:|---:|---:|---:|---:|---:|
| `6` | `0.9747 ± 0.0011` | `0.9947 ± 0.0002` | `0.9772 ± 0.0010` | `0.9390 ± 0.0009` | `0.9337 ± 0.0009` | `0.9162 ± 0.0013` |
| `8` | `0.8718 ± 0.0024` | `0.9884 ± 0.0002` | `0.9249 ± 0.0014` | `0.8847 ± 0.0011` | `0.8767 ± 0.0012` | `0.8338 ± 0.0018` |
| `10` | `0.7440 ± 0.0031` | `0.9755 ± 0.0004` | `0.8488 ± 0.0019` | `0.7816 ± 0.0014` | `0.7663 ± 0.0015` | `0.6872 ± 0.0022` |
| `12` | `0.6256 ± 0.0034` | `0.9590 ± 0.0005` | `0.7676 ± 0.0022` | `0.6713 ± 0.0015` | `0.6488 ± 0.0016` | `0.5406 ± 0.0022` |
| **`13`** | **`0.5572 ± 0.0035`** | **`0.9493 ± 0.0006`** (`1.053x`) | **`0.7223 ± 0.0023`** (`1.384x`) | **`0.6190 ± 0.0015`** (`1.615x`) | **`0.5935 ± 0.0016`** (`1.685x`) | **`0.4746 ± 0.0021`** (`2.107x`) |
| `14` | `0.4924 ± 0.0035` | `0.9377 ± 0.0007` (`1.066x`) | `0.6748 ± 0.0024` (`1.482x`) | `0.5601 ± 0.0015` (`1.785x`) | `0.5317 ± 0.0015` (`1.881x`) | `0.4044 ± 0.0020` (`2.473x`) |
| `16` | `0.3681 ± 0.0034` | `0.9127 ± 0.0009` (`1.096x`) | `0.5781 ± 0.0024` (`1.730x`) | `0.4525 ± 0.0014` (`2.210x`) | `0.4199 ± 0.0014` (`2.381x`) | `0.2848 ± 0.0017` (`3.511x`) |
| **`21`** | **`0.1404 ± 0.0025`** | **`0.8285 ± 0.0013`** (`1.207x`) | **`0.3482 ± 0.0022`** (`2.872x`) | **`0.2283 ± 0.0009`** (`4.380x`) | **`0.1949 ± 0.0009`** (`5.131x`) | **`0.0895 ± 0.0008`** (`11.17x`) |

### Key Conclusions for Next Batch (`V` + `C`)
1. **Close Route 1A:** Neither exact Euler-product re-weighting (`1.0024x`) nor even an ideal oracle for $\prod \alpha_{n_e}$ (`1.053x` at $d=13$, `1.207x` at $d=21$) can meaningfully move the `D13..D21` wall (`1.365` vs cap `0.01463`). Because `D13..D21` only shifts by `0.24%`, the Batch 15 full $\beta = 1$ zero-missing-pieces ledger (`1.737`, `118.7x` cap) is essentially unchanged (`1.733`, `118.4x` cap).
2. **Pivot Wall 1 to Route 1B + `D<=12` Tightening:** The `6,871x` gap between `HG` `D13` (`0.6599`) and Batch 17 `pure13` (`9.60e-5`) comes overwhelmingly from (i) `~21x` $4^L$ pointwise loop-gas overcounting per basis state and (ii) `~200x` global $N_p s^{-13}$ hypercontractive overhead — NOT from higher-spin `r_n` slack. Only direct profile-orbit compression (Batch 17/19) and direct `P2` gauge-tree HC crosses (Batch 18) eliminate both overheads.
