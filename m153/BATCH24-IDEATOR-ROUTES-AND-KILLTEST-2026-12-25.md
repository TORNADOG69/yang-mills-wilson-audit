# Batch 24 — Ideator Division: High-Leverage Attack Routes & Quantitative Kill-Tests for the Two Deepest Walls (2026-12-25)

**Division:** Ideator (Scout & Synthesizer)  
**Kill-Test Script:** [ideator_killtest_batch24.py](file:///D:/yang-mills-wilson-audit/m153/ideator_killtest_batch24.py) (pure Python stdlib, exact `Fraction` Bessel series + composite Gauss–Legendre quadrature, runtime `< 2s`)  
**Status Labels:** `V` = proved / exact rational arithmetic or converged quadrature (`< 10^-8`), `C` = conditional / structural scaling argument, `N` = open / not yet computed, `FAILED` = falsified by kill-test.  
**Epistemic Guardrails:** Fixed $\beta = 1$ seed remains **OPEN**; continuum mass gap is **NOT** proved; no claim that $\beta = 1/2$ is new or first.

---

## Executive Verdict (Kill-Test Summary)

| Hypothesis / Route | Verdict | Key Quantitative Result | Action for Chief of Staff / Theorist |
|---|---|---|---|
| **Kill-Test 1 / Route 1C:** Beat Dot's `s^81 <= (p-1)^55` via exact $SU(2)$ heat-kernel / Rothaus-Log-Sobolev / Bonami–Beckner hypercontractivity | **`FAILED`** (`V` obstruction) | On $S^3$, $\lambda_{\text{LS}} = \lambda_1 = 3$ (zero slack); $f_\epsilon = 1 + \epsilon \chi_{1/2}$ forces $\lambda_1^2 \le p-1$ for **any** unital $L^p \to L^2$ contraction. Heat kernel $(p-1)^{n(n+2)/6}$ is **worse** than Poisson $(p-1)^{n/2}$ for $n \ge 2$. Dot's $s^{81} \le (p-1)^{55}$ is **sharp** for unital gauge-tree semigroups. | **DO NOT** spend time trying to tighten unital $s(p)$ on $S^3$. *(Only narrow surviving sub-lead: non-unital projection onto $q \neq 0$ center sectors using $\|\mu_q\|_p^2$.)* |
| **Kill-Test 1C (Diagnostic):** Where does the `6,871x` gap in `HG` `D13` (`0.6599` vs Batch 17 `pure13 = 9.60e-5`) live? | **`V` (Root cause found)** | At $d=13$: raw Haar sum $G_{\text{tot}} r^{26} = 1.01 \times 10^{-7}$, inflated **`6.76 × 10^6x`** by `HG` ($N_p s^{-13}$) vs **`3.35 × 10^4x`** true Wilson inflation on `pure13`. Crucially, **`97.3%`** of `G_HG(d=13)` (`346.0M` vs `9.22M` `pure13_rank` in `q=1`, **`37.52x`**) is **`mixed13`** ($n_e \ge 2$ edges)! | Attack the `97.3%` `mixed` weight inside `HG` directly (Route 1A) + direct profile-orbit compression (Route 1B). |
| **Kill-Test 2 / Route 1A:** Spin-weighted `HG` generating function (`w_n(s) = r_n(1)^2 / s^n` instead of `r_1(1)^{2n} / s^n`) | **LIVE — #1 PRIORITY** (`V` ratios) | At $\beta = 1$, **every** higher-spin edge $n \ge 2$ is strictly kinetically suppressed: $r_n(1)/r_1(1)^n = 0.680$ ($n=2$), $0.349$ ($n=3$), $0.144$ ($n=4$), $0.050$ ($n=5$). In $L^2$: **`2.16x`** ($n=2$), **`8.19x`** ($n=3$), **`48.0x`** ($n=4$), **`404x`** ($n=5$) suppression **per edge** — with zero chordal $(n+1)$ penalty inside `HG`! | **IMMEDIATE NEXT BATCH:** Re-weight the $3^3$ torus `HG` generating function by $r_n(1)^2 / s^n$ per spin-$n/2$ edge to slash `D13–D21` (`1.368`) and push cutoff `K` down. |
| **Route 1B:** Direct profile-orbit compression for `mixed13` + `pure14/15` + `D13..15 × D>=22` HC cross | **LIVE — #2 PRIORITY** (`C` on Batch 17/18) | Batch 17 crushed `HG` on `pure13` by **`6,871x`** in `117s`; Batch 18 crushed PSD on `D<=12 × D>=22` by **`82.5x`**. Extending `P2` + direct profile-orbit to `mixed13` and `D14–D15` attacks the exact residual of Route 1A. | Run in parallel once Route 1A reveals the true spin-weighted `D13–D21` profile. |
| **Route 2A (Wall 2):** Gauge-invariant $2^4$ block-spin RG contraction to localize the physical-scale purity seed `(B1)` | **LIVE — WALL 2 PRIORITY** (`C`/`N`) | M153 (`BOX-BDY`) closed fixed-$\beta=1$ small-box raw-link gluing (`q >= 1.74–7.22`) and Bianchi-blocked plaquette gluing. The UV/IR bridge must couple Balaban weak-coupling blocking ($\beta \approx 2.2 \to \beta_{\text{eff}} \lesssim 1.0$) to a coarse-grained finite-covariance seed. | Run 1-day MC measurement of 1-step $2^4$ gauge-invariant block-spin $(\beta_{\text{eff}}, \delta S_{\text{eff}})$ at $\beta \in [1.0, 2.3]$. |

---

## 1. Kill-Test 1 Results: Exact $SU(2)$ Character $L^p$ Norms & Hypercontractivity (`V`)

### 1A. Exact $\|\chi_{n/2}\|_{L^p(SU(2))} / \|\chi_{n/2}\|_{L^2(SU(2))}$ vs. Poisson, Heat, and Dot's $s^{n/2}$

Computed via composite Gauss–Legendre quadrature split at the exact zeros $\theta_k = \frac{k\pi}{n+1}$ of $\chi_{n/2}(\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$ under Haar measure $\frac{2}{\pi}\sin^2\theta\,d\theta$ (`max |GL48 - GL96| = 3.75e-9` at $p=1.1$; all $L^2$ norms $= 1.000000000000$).

#### Fundamental representation ($n = 1$, $j = 1/2$, $p \in [1.1, 2.0]$):

| $p$ | $\|\chi_{1/2}\|_{L^p(SU(2))}$ | Single-link $(p-1)^{1/2}$ | Dot gauge-tree $s^{1/2} = (p-1)^{55/162}$ | Ratio $\|\chi_{1/2}\|_p / s^{1/2}$ |
|---:|---:|---:|---:|---:|
| `1.10` | `0.86682900` | `0.31622777` | `0.45760823` | `1.8943` |
| `1.20` | `0.88406278` | `0.44721360` | `0.57902241` | `1.5268` |
| `1.30` | `0.90058470` | `0.54772256` | `0.66447621` | `1.3553` |
| `1.42` | `0.91954261` | `0.64807407` | `0.74488771` | `1.2345` |
| `1.50` | `0.93169126` | `0.70710678` | `0.79031179` | `1.1789` |
| `1.60` | `0.94636267` | `0.77459667` | `0.84077730` | `1.1256` |
| `1.65` | `0.95349480` | `0.80622577` | `0.86393870` | `1.1037` |
| `1.70` | `0.96049703` | `0.83666003` | `0.88595126` | `1.0841` |
| `1.80` | `0.97412804` | `0.89442719` | `0.92703995` | `1.0508` |
| `1.90` | `0.98728637` | `0.94868330` | `0.96486166` | `1.0232` |
| `2.00` | `1.00000000` | `1.00000000` | `1.00000000` | `1.0000` |

#### Higher spins ($n = 1..6$) at $p = 1.50$ and $p = 1.65$ (the optimal `HG` window for `D13–D22`):

| $n$ | $p = 1.50$: $\|\chi_{n/2}\|_p$ | Poisson $(p-1)^{n/2}$ | Heat $(p-1)^{n(n+2)/6}$ | Dot $s^{n/2}$ | $p = 1.65$: $\|\chi_{n/2}\|_p$ | Heat $(p-1)^{n(n+2)/6}$ | Dot $s^{n/2}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.931691` | `0.707107` | `0.707107` | `0.790312` | `0.953495` | `0.806226` | `0.863939` |
| `2` | `0.915535` | `0.500000` | `0.396850` | `0.624593` | `0.941155` | `0.563055` | `0.746390` |
| `3` | `0.908838` | `0.353553` | `0.176777` | `0.493623` | `0.935727` | `0.340630` | `0.644835` |
| `4` | `0.905319` | `0.250000` | `0.062500` | `0.390116` | `0.932755` | `0.178506` | `0.557098` |
| `5` | `0.903205` | `0.176777` | `0.017538` | `0.308313` | `0.930911` | `0.081033` | `0.481299` |
| `6` | `0.901818` | `0.125000` | `0.003906` | `0.243664` | `0.929669` | `0.031864` | `0.415813` |

### 1B. Why Route 1C (Stronger Unital Linear Hypercontractivity on $SU(2)$) is `FAILED` (`V`)

1. **Universal Local-Linearization Obstruction (`V`):** For $f_\epsilon = 1 + \epsilon \chi_{1/2}$, any unital $L^p \to L^2$ contraction $T$ ($T 1 = 1$, $T \chi_{1/2} = \lambda_1 \chi_{1/2}$) must satisfy
   $$\lambda_1^2 \le \frac{\|1 + \epsilon \chi_{1/2}\|_{L^p(SU(2))}^2 - 1}{\epsilon^2} \xrightarrow{\epsilon \to 0} p - 1.$$
   Verified numerically at $\epsilon = 10^{-4}$: `0.20000006` vs `0.20`, `0.49999997` vs `0.50`, `0.65000001` vs `0.65`, `0.79999993` vs `0.80`. Since the Wilson density $\mu$ has $\mathbb{E}_{\text{Haar}}[\mu] = 1$, **no** unital semigroup on $SU(2)$ can ever beat $\lambda_1^2 \le p - 1$ per independent link.
2. **Zero Log-Sobolev Slack on $S^3$ (`V`):** On the round 3-sphere $SU(2) \cong S^3$, the Mueller–Weissler / Bakry–Émery / Rothaus log-Sobolev constant equals the spectral gap ($\lambda_{\text{LS}}(S^3) = \lambda_1(S^3) = 3$). Furthermore, for $n \ge 2$, the heat semigroup multiplier $(p-1)^{n(n+2)/6}$ is **strictly smaller** (giving a **looser** upper bound) than the Poisson multiplier $(p-1)^{n/2}$.
3. **Dot's $s^{81} \le (p-1)^{55}$ Is Already Sharp (`V`):** Averaging over the 26-link maximal spanning trees of the $3^3$ torus ($81 - 26 = 55$ independent co-tree links) already yields the optimal unital gauge-tree exponent $s = (p-1)^{55/81}$.
4. **Why $\|\chi_{n/2}\|_p \gg s^{n/2}$ Cannot Be Plugged Directly Into `HG` (`V`):** If one *illegally* substituted $s_{\text{hyp}} = \|\chi_{1/2}\|_p^{2 \cdot 55/81}$ into `HG`, `D13` would drop from `0.684` to `5.08e-6` — **but** that fails on $f = 1 + \epsilon \chi_{1/2}$. The **only** mathematically valid way to access the mean-zero character norm gap is on **non-neutral sectors $q \neq 0$** (where $\mathbb{E}_{\text{Haar}}[\mu_q] = 0$), replacing $N_p = \|\mu\|_p^2$ by $\|\mu_q\|_p^2$ and using a non-unital $L^p \to L^2$ operator on $L^p_0(SU(2))$ (`C` — narrow sub-lead, lower priority than Route 1A).

### 1C. Direct Diagnosis of the `6,871x` Gap in `HG` `D13–D21` (`V`)

Evaluating `G[M][q][d]` from Dot's `far-tail-independent-output.txt` alongside Batch 17's exact `pure13` census:

| Degree $d$ | Total `G_HG(d)` | Raw Haar $G \cdot r_1^{2d}$ | Dot `HG` bound | Inflation `HG / Haar` | Optimal $(p, N_p, s)$ |
|---:|---:|---:|---:|---:|:---:|
| `12` | `244,236,573` | `3.321e-07` | `1.305` | `3.93 × 10^6x` | `(1.45, 5861, 0.5814)` |
| `13` | `1,290,366,288` | `1.012e-07` | `0.684` | `6.76 × 10^6x` | `(1.45, 5861, 0.5814)` |
| `14` | `6,864,865,668` | `3.107e-08` | `0.356` | `1.15 × 10^7x` | `(1.50, 15715, 0.6245)` |
| `15` | `36,190,976,688` | `9.450e-09` | `0.173` | `1.83 × 10^7x` | `(1.50, 15715, 0.6245)` |
| `16` | `190,031,059,341` | `2.863e-09` | `0.082` | `2.87 × 10^7x` | `(1.55, 43248, 0.6663)` |
| `21` | `739,587,179,099,232` | `7.122e-12` | `1.246e-03` | `1.75 × 10^8x` | `(1.65, 375136, 0.7463)` |

**The smoking gun at $d = 13$ (`V`):**
- `q = 1` (per charge): `G_HG(d=13) = 346,020,336` vs Batch 17 `pure13_rank = 9,223,092` $\implies$ **`37.52x`** (`97.3%` is `mixed13`!).
- `q = 7`: `G_HG(d=13) = 252,305,280` vs Batch 17 `pure13_rank = 8,841,555` $\implies$ **`28.54x`** (`96.5%` is `mixed13`!).
- Meanwhile, the true Wilson inflation on `pure13` (`9.603e-5` vs Haar `2.864e-9`) is **`33,526x`** — **`201.6x` smaller** than `HG`'s `6.76 × 10^6x`!
- Thus `HG` `D13` (`0.6599`) loses by **`~35x`** from lumping `97%` higher-spin `mixed13` states at worst-case `r_1^{26}`, and by **`~200x`** from global $N_p s^{-13}$ overhead (`35 × 200 ≈ 7,000x`, matching Batch 17's observed `6,871x`!).

---

## 2. Kill-Test 2 Results: Exact Higher-Spin Kinetic Suppression $r_n(\beta) / r_1(\beta)^n$ (`V`)

Exact rational Bessel ratios $r_n(\beta) = I_{n+1}(\beta) / I_1(\beta)$ (bracket width $< 10^{-30}$):

### At $\beta = 1$ (Plaquette / Temporal Transfer Eigenvalue; $r_1(1) = 0.240193723870$):

| $n$ | $j = n/2$ | $d = n+1$ | $r_n(1)$ | $r_1(1)^n$ | $r_n(1) / r_1(1)^n$ | $(r_n(1) / r_1(1)^n)^2$ | $L^2$ Suppression | $(n+1) r_n(1) / r_1(1)^n$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `1` | `0.5` | `2` | `0.2401937239` | `0.2401937239` | `1.000000` | `1.000000` | `1.00x` | `2.000000` |
| `2` | `1.0` | `3` | `0.0392251045` | `0.0576930250` | **`0.679893`** | **`0.462255`** | **`2.16x`** | `2.039680` |
| `3` | `1.5` | `4` | `0.0048430968` | `0.0138575025` | **`0.349493`** | **`0.122145`** | **`8.19x`** | `1.397971` |
| `4` | `2.0` | `5` | `0.0004803305` | `0.0033284851` | **`0.144309`** | **`0.020825`** | **`48.02x`** | `0.721545` |
| `5` | `2.5` | `6` | `0.0000397917` | `0.0007994812` | **`0.049772`** | **`0.002477`** | **`403.7x`** | `0.298632` |
| `6` | `3.0` | `7` | `0.0000028297` | `0.0001920304` | **`0.014736`** | **`0.000217`** | **`4,608x`** | `0.103149` |
| `7` | `3.5` | `8` | `0.0000001762` | `0.0000461245` | **`0.003821`** | **`0.000015`** | **`68,493x`** | `0.030569` |
| `8` | `4.0` | `9` | `0.0000000098` | `0.0000110788` | **`0.000881`** | **`0.000001`** | **`1.29 × 10^6x`** | `0.007932` |

### Contrast with $\beta = 4$ (3D Conditional Single-Link Staple Cap; $r_1(4) = 0.658047267359$):
At $\beta = 4$, $r_n(4)/r_1(4)^n$ is still $< 1$ (`0.7897`, `0.5093`, `0.2758`, `0.1283` for $n = 2..5$), **but** the chordal-multiplicity product $(n+1) r_n(4)/r_1(4)^n$ exceeds `1` for $n = 2, 3, 4$ (`2.369`, `2.037`, `1.379`). This explains why naive chordal residual caps look enhanced on low-spin `mixed` graphs, whereas the **true $\beta = 1$ kinetic weight inside `HG`** (which has **no** chordal $(n+1)$ factor!) **strongly suppresses every higher-spin edge $n \ge 2$**.

---

## 3. Three Concrete, Falsifiable Attack Routes Across the Two Walls

### Route 1A (Wall 1 — #1 Recommended): Spin-Weighted `HG` Generating Function (`w_n(s) = r_n(1)^2 / s^n`)
- **Idea:** In Dot's `far-tail-independent-output.txt`, `G[M][q][d]` counts all $3^3$ torus spin-network basis states of total degree $d = \sum_e n_e$ and weights every state uniformly by $(r_1(1)^2 / s)^d$. Because `97.3%` of `G_HG(d=13)` consists of `mixed13` states with higher-spin edges $n_e \ge 2$, and every $n_e = 2, 3, 4$ edge is suppressed by `2.16x`, `8.19x`, `48.0x` in $L^2$ (`V`, Kill-Test 2), replacing the link generating polynomial $\sum_n c_n t^n$ by the **exact spin-weighted polynomial** $\sum_n c_n \bigl(\frac{r_n(1)^2}{r_1(1)^{2n}}\bigr) t^n$ preserves the exact same `HG` proof (`P_{\sqrt{s}}` acts as $s^{n_e/2}$ on spin $n_e/2$, squared $s^{n_e}$) while eliminating the artificial `r_1^{2n}` inflation on all higher-spin edges!
- **Also fixes `pure`/`mixed` double-counting:** Once `pure13` is bounded directly (`9.60e-5`, Batch 17), subtract `pure13` from the $n_e \in \{0,1\}$ stratum of the spin-weighted generating function so `HG` only covers `mixed13` + `D >= 14`.
- **Fast Falsifiable Kill-Test (0.5–1 day):** Re-run the exact $3^3$ torus character-polynomial transfer DP with edge weight $\alpha_n := r_n(1)^2 / r_1(1)^{2n}$ (`1.0`, `0.462255`, `0.122145`, `0.020825`, ...) and compare `HG_spin(D13..D21)` against `1.36809` and `HG_spin(D>=K)` for $K = 16, 18, 20, 22$.
  - **Success criterion:** `HG_spin(D13..D21)` drops by $\ge 10\times$ (and `HG_spin(D>=18)` drops below `0.001`, shifting the cutoff from $K = 22$ down to $K = 18$!).
  - **Kill criterion:** If `HG_spin(D13..D21)` drops by $< 3\times$ (meaning `G_HG` is dominated by states with only a single $n=2$ edge), then `HG` alone cannot close `D13–D16` and Route 1B must carry `D13–D15`.

### Route 1B (Wall 1 — #2 Recommended): Direct Profile-Orbit Compression for `mixed13` + `pure14/15` + `D13..15 × D>=K` HC Cross
- **Idea:** Batch 17 proved that exact profile-orbit compression (`farRaw + nearRank`) crushes `HG` on `pure13` by **`6,871x`** (`9.60e-5` vs `0.6599`) in `117s`, and Batch 18 proved that direct gauge-tree HC crosses crush PSD by **`82.5x`** on `D<=12 × D>=22` (and already beat PSD at $K = 15$). Combining Route 1A (which pushes the `HG` tail cutoff down to $K \approx 18$) with direct profile-orbit bounds on `mixed13` and `D14–D15` (plus exact `P2[13..15, q]` for direct HC crosses against `D>=K`) closes the entire middle gap `D13–D17`.
- **Fast Falsifiable Kill-Test (1–2 days):** Compute exact `pure14` self bound (even sectors $q \in \{0,3,5,6\}$, expected `< 5e-5` by `r_1^2` scaling from `pure12 = 2.88e-4` and `pure13 = 9.60e-5`) and exact `mixed13` top-orbit self bound (single $n=2$ adjoint bridge + fundamental loop).
  - **Success criterion:** `mixed13` self `< 3e-4` (so `D13` total self drops from `0.6599` to `< 5e-4`, a `> 1,300x` reduction!) and `D13` lower-degree increment `< 0.002`.
  - **Kill criterion:** If `D<=12` itself (`0.02096`–`0.02124`, already `1.43x` Dot's cap `0.01463`) cannot be tightened below `0.012` (via Batch 19 `pure12` sharpening + `D<=11` sharpening), then closing `D13+` alone is insufficient without simultaneous `D<=12` tightening.

### Route 2A (Wall 2 — Finite-to-Infinite Volume & Continuum UV/IR Lift): Gauge-Invariant $2^4$ Block-Spin RG Contraction to Localize `(B1)`
- **Idea:** M153 (`BOX-BDY`) closed fixed-$\beta = 1$ small-box raw-link Dobrushin–Shlosman (`q >= 1.74–7.22`) and showed plaquette-only metrics fail Dot §3(ii) due to non-abelian Bianchi constraints. To lift a finite-covariance seed to the **infinite-volume continuum** mass gap, we must localize the **physical-scale purity seed `(B1)`**: start at the Balaban UV-accessible weak-coupling crossover $\beta \in [2.2, 2.3]$ (where 4D $SU(2)$ enters scaling) and apply $1$–$2$ steps of **gauge-invariant $2^4$ block-spin RG** (Balaban/Swendsen covariant block links $U^{(1)}_b \in SU(2)$). The key question is quantitative: how fast does 1 blocking step contract the effective plaquette coupling $\beta_{\text{eff}}(\beta)$ into the certified finite-covariance regime ($\beta_{\text{eff}} \lesssim 1.0$) while keeping non-plaquette terms ($\beta_{\text{adj}}, \beta_{\text{rect}}, \beta_{\text{chair}}$) small enough for a finite-volume transfer-trace seed?
- **Fast Falsifiable Kill-Test (1 day MC + Schwinger–Dyson / Demon extraction):** Run a $4^4$ / $6^4$ 4D $SU(2)$ heat-bath simulation at $\beta \in \{1.0, 1.5, 2.0, 2.2, 2.3\}$, construct gauge-invariant $2^4$ block links $U^{(1)}_b$, and measure:
  1. The RG contraction factor $\beta_{\text{eff}}(\beta) / \beta$ (via microcanonical demon or Schwinger–Dyson equations on the blocked lattice),
  2. The ratio of non-plaquette couplings $|\beta_{\text{adj}}/\beta_{\text{eff}}|$ and $|\beta_{\text{rect}}/\beta_{\text{eff}}|$, and
  3. The blocked $1 \times 1$ vs $2 \times 2$ Creutz ratio contraction.
  - **Success criterion:** At $\beta = 2.2$, 1–2 blocking steps land at $\beta_{\text{eff}} \le 1.0$ with $|\beta_{\text{non-plaq}} / \beta_{\text{eff}}| < 0.15$ — proving that a $\beta = 1$-level finite-covariance seed (with small adjoint/rectangle perturbation) is directly reachable from the Balaban UV regime!
  - **Kill criterion:** If $|\beta_{\text{adj}}| / \beta_{\text{eff}} > 0.4$ after 1 blocking step, then the blocked effective action leaves the fundamental-plaquette basin and any `(B1)` seed must be proved directly for a **mixed fundamental–adjoint** Wilson action (which our Kill-Test 2 shows is still tractable because $r_2$ is strongly suppressed!).

---

## 4. Concrete Recommendation to the Chief of Staff & Theorist

1. **Immediate Kill:** Formally close **Route 1C** (unital $L^p \to L^2$ hypercontractivity tightening on $SU(2)$) — Kill-Test 1 proves Dot's $s^{81} \le (p-1)^{55}$ is already sharp for unital semigroups.
2. **Immediate Priority #1 (Wall 1):** Dispatch **Route 1A** (spin-weighted `HG` generating function with $w_n(s) = r_n(1)^2 / s^n$ and `pure13` subtracted). It reuses the exact existing $3^3$ torus DP infrastructure and directly attacks the `97.3%` `mixed13+` inflation discovered in Kill-Test 1C/2.
3. **Parallel Priority #2 (Wall 1):** Remember that `D<=12` (`0.02096`–`0.02124`) is STILL `1.43x` above Dot's cap `0.014634589613`. Closing Wall 1 requires **both** Route 1A/1B (crushing `D13–D21` from `1.368` to `< 0.002`) **and** sharpening `D<=12` below `~0.011`.
4. **Wall 2 Scout:** Run the 1-day **Route 2A** block-spin contraction kill-test at $\beta \in [1.0, 2.3]$ to locate the exact effective coupling $(\beta_{\text{eff}}, \beta_{\text{adj}}, \beta_{\text{rect}})$ where `(B1)` actually sits.
