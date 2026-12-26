# Batch 39 — Exact 3-Slice External-Profile & Direct-Cross Sharpening of `mixed14` and Sub-`0.25` Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & Rigorous Directed-Rounding Arithmetic):**
  - Clean-room `mixed14` profile & direct-cross engine: [mixed14_sharpen_batch39.js](file:///D:/yang-mills-wilson-audit/m153/mixed14_sharpen_batch39.js) (`1043.1s` = `17m 23s` on `D:\node.exe --max-old-space-size=16384`, exit `0`, exact `BigInt` scale `Q = 10^30`, outward-rounded positive `Float64` summation `FUP = 1 + 2^-48`, `FROUND = 1 + 2^-20` with normal-range `>= 1e-180` and `<= 10^7`-term guards, spot-checked against uncanonicalized pure-`BigInt` Q30 on `20/20` self rows and `5/5` rows per lower cross with **100% `float_up >= exact_bigint` PASS**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [mixed14_ledger_update_batch39.py](file:///D:/yang-mills-wilson-audit/m153/mixed14_ledger_update_batch39.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [mixed14_batch39_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed14_batch39_q30.json).
  - **Built-in clean-room sanity & regression checks (`V`):**
    - Exact replay of `even[12]` base Eulerian pool: `5,769` base orbits, `6,631,956` supports — **exact match** with Batch 12 & 26.
    - Exact replay of Batch 26 `mixed14` census: `49,418` raw symmetry orbits (`61,350` `splitModes` rows, `44,773` split-eligible theta/bridge orbits, `0` bridge-closed fallbacks), `59,864,751` supports (`18,183,528` Neutral `q = 0` + `41,681,223` Double `q in {3, 5, 6}`), `77,169,672` SU(2) intertwiner modes (`23,138,784` Neutral + `54,030,888` Double) — **exact match**.
    - Exact lower even-degree censuses (`pure + mixed`): `D4 = (N: 81, D: 0)`, `D6 = (N: 729, D: 702)`, `D8 = (N: 12,636, D: 20,898)`.
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)`: `143982203939565372038128425182 === 143982203939565372038128425182` (**exact match**), exact bit-for-bit replay of Batch 34's `C_D16_lower_sum` (`16124126108520866021447424734`) and `D16_INC` (`39505906377786602839081834632`), plus Batch 37 baseline replay (`0.295104438693` vs `0.295104438692`, `+1e-12` conservative rounding).
  - **Headline `E(mixed14, mixed14)` Bound (`3.51x` Cut vs Batch 26):**
    - **`E(mixed14, mixed14) <= 0.002078648836`** (`Neutral`: `0.000765792632`, `Double`: `0.001312856204`) — down **`3.51x`** from Batch 26's `0.007296524035` (`3.31x` in Neutral, `3.63x` in Double).
  - **Headline Full `E(D14, D14)` Bound (`2.93x` Cut vs Batch 26, `110.95x` vs Batch 15 `HG`):**
    - **`E(D14, D14) <= 0.003114736683`** (`Neutral`: `0.001293378366`, `Double`: `0.001821358317`) — down **`2.93x`** from Batch 26's `0.009130862664`.
  - **Headline Full `D14` Lower-Degree Increment (`2.20x` Cut vs Batch 26):**
    - **`0.012666838750`** (down **`-0.015235855242`** from Batch 26's `0.027902693991`), combining exact centered pairwise local-smoothing + 3-axis profile crosses `C(m14, D4) = 0.000412206137` (`3.35x` cut), `C(m14, D6) = 0.000130046451` (`7.81x` cut), greedy row-partition PSD `C(m14, D8) = 0.000487463175` (`1.86x` cut), and sector PSD on `D10, D12`.
  - **Headline `2*C(D14, (D>=17)_even)` Cross (`7.49x` Cut vs Batch 34/37):**
    - **`2*C(D14, (D>=17)_even) <= 0.003569476896`** (down **`-0.023150809993`** from Batch 34/37's `0.026720286887`), using exact centered `p`-tilted variance weights $W_N^{(p)} = \sum_{a \in \text{m14}_0} \lambda_a (2V_a^{(p)} + 2V_a^{(1)})$ and $W_D^{(p)} = \sum_{a \in \text{m14}_D} \lambda_a V_a^{(p)}$ for direct Gauge-Tree HC on `mixed14 × (D>=17)_even` (`p = 31/20`, $d_q = 18$: `Neutral = 0.000256893577`, `Double = 0.000155881481`).
  - **Propagated `C(D16, D14)` Bonus inside `D16_INC`:**
    - Replacing Batch 26's `D14` self cap with Batch 39's sharpened `D14` cuts `C_PSD(D16, D14)` from `0.008104013745` to **`0.004711613031`**, reducing `D16_INC` from `0.039505906378` to **`0.032721104951`** (`-0.006784801428`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total BREAKS BELOW `0.25`:**
    - **Hybrid `D9` (with propagated `D16_INC`):** **`0.249932972032`** (`17.08x` Dot's cap `0.014634589613`, **`-0.045171466661` / `-15.31%`** vs Batch 37 `0.295104438692`, **`-85.58%`** vs Batch 15 `1.733382672259`).
    - **Conservative `D9` (with propagated `D16_INC`):** **`0.250105093660`** (`17.09x` cap, **`-0.045171466661` / `-15.30%`** vs Batch 37 `0.295276560320`).
    - *(With `D16_INC` frozen at Batch 34: **`0.256717773459`** hybrid `D9` / **`0.256889895087`** conservative `D9`, `-0.038386665234` from `D14` alone.)*
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's certified 2D transfer-matrix Schatten-3 norm tables (`16` base norms + `213` certified 2D sector norms from `pure15_profile_sharpen_batch30.js`, `229` exact 2D norms total), Dot's directly pressure-certified `08:15` hypercontractive points (`HG-direct-grid.json`, exact integer check `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` even-degree self caps (`E4..E12`), Batch 19 `pure12`, Batch 22 `pure14`, Batch 30 `D15`, Batch 34 `D16`, and Batch 37 `D13`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `D14`'s direct ledger footprint (`D14_INC + 2*C(D14, >=17_even)`) has dropped **`3.36x`**, from `0.054623` down to **`0.016236`** (plus `-0.006785` propagated into `D16_INC`).
  - The remaining `0.249933` ledger is now dominated by `E(D>=17) = 0.064324` (`25.7%`), `D15_INC = 0.040119` (`16.1%`), `D16_INC = 0.032721` (`13.1%`), `2*C(D15, >=17_odd) = 0.029693` (`11.9%`), `2*C(D<=12, >=17) = 0.019164` (`7.7%`), and `2*C(D16, >=17_even) = 0.015519` (`6.2%`). Applying this exact same `mixed` 3-slice profile + $W^{(p)}$ HC-cross technology to **`mixed15`** (and propagating Batch 37's `D13` into `C(D15, D13)`) is the immediate next high-leverage Wall 1 target!
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Proof Structure (Including Centered Covariance in Neutral `q = 0`) (`V`/`C`)

For even-popcount center sectors $q \in \{0, 3, 5, 6\}$:
- In **Double** sectors ($q \in \{3, 5, 6\}$), $\mathbb{E}_\mu[\varphi_a] = 0$ identically by $\mathbb{Z}_2^3$ center symmetry, so $\operatorname{Cov}_\mu(\varphi_a, \varphi_b) = \mathbb{E}_\mu[\varphi_a \varphi_b]$.
- In **Neutral** sector ($q = 0$), $m_a = \mathbb{E}_\mu[\varphi_a]$ is generally nonzero, so every inequality handles centered covariance $\operatorname{Cov}_\mu(\varphi_a, \varphi_b) = \mathbb{E}_\mu[\varphi_a \varphi_b] - m_a m_b$ rigorously:

1. **Exact 3-Slice External-Profile Self Bound on `E_cov(mixed14, mixed14)`:**
   By PSD trace dominance $0 \preceq D^{1/2} C D^{1/2} \preceq D^{1/2} M D^{1/2}$ (which also holds on every principal submatrix $A_2 \subseteq \text{mixed14}_0$ used in greedy row-partition PSD splits),
   $$E_{\text{cov}}(\text{mixed14}_0, \text{mixed14}_0) \le E_{\text{raw}}(\text{mixed14}_0, \text{mixed14}_0) = \sum_{a, b \in \text{mixed14}_0} \lambda_a \lambda_b \mathbb{E}_\mu[\varphi_a \varphi_b]^2.$$
   Grouping all `59,864,751` supports along axis `0` into 3-slice external-cut plans (`q=0: 595,603`, `q=3: 345,198`, `q=5: 345,198`, `q=6: 214,579` groups) and applying all `229` certified 2D transfer-matrix Schatten-3 norms + `splitModes` theta/bridge factors bounds $E_{\text{raw}}$ directly. Exact torus-symmetry invariance (`72` 2D transforms $\times$ `6` slice permutations for `q = 0, 6`; `36` non-swapping 2D transforms $\times$ `6` slice permutations for `q = 3, 5`) collapses `184,050` row-axis evaluations to `5,724` unique canonical 3-slice profiles (`178,326` cache hits), verified against uncanonicalized pure-`BigInt` Q30 summation on `20/20` self rows.
2. **Rigorous Centered Off-Diagonal Lower Crosses `C_cov(mixed14, D4/D6/D8)`:**
   For every $a$ in $q = 0$, we compute an exact 1-point mean upper bound $\mu_a \ge |\mathbb{E}_\mu[\varphi_a]|$ as the minimum of: (i) the 3-slice external profile against the empty cut `""`, (ii) uniform-$r_n(4)$ local smoothing $M_a \cdot \text{attUniform}(a)$, and (iii) $\sqrt{V_a^{(1)}}$. Then by the triangle inequality and Cauchy–Schwarz,
   $$|\operatorname{Cov}_\mu(\varphi_a, \varphi_b)| \le \min\!\Big(\sqrt{V_a^{(1)} V_b^{(1)}},\; |\mathbb{E}_\mu[\varphi_a \varphi_b]| + \mu_a \mu_b\Big).$$
   - On `D4` (`81` modes, `q = 0`) and `D6` (`729` Neutral + `702` Double modes), we evaluate both the exact centered 3-slice profile cross (expanding $(R_{ab} + \mu_a \mu_b)^2 = R_{ab}^2 + 2 R_{ab}\mu_a\mu_b + \mu_a^2\mu_b^2$) and exact pairwise uniform-$r_n(4)$ local smoothing + 3-axis profile, taking the per-row minimum followed by exact greedy row-partition PSD.
   - On `D8` (`12,636` Neutral + `20,898` Double modes), we evaluate the exact centered 3-slice profile cross followed by exact greedy row-partition PSD.
3. **Exact Centered $p$-Tilted Direct Gauge-Tree HC Cross on `C(mixed14, (D>=17)_even)`:**
   Since $\operatorname{Cov}_\mu(\varphi_a, \varphi_b) = \langle \mu(\varphi_a - m_a), \varphi_b \rangle_{\text{Haar}}$, Parseval + Gauge-Tree Poisson Hypercontractivity ($s^{81} \le (p - 1)^{55}$, $p \in (1, 2]$) + Lyapunov ($p \le 2$) gives, for any even $d_q = K + (K \bmod 2)$:
   $$C_{\text{cov}}(\text{mixed14}_q, (D \ge K)_q) \le W_q^{(p)}\, N_p \left(\frac{r_1(1)}{s}\right)^{d_q},$$
   where for Double ($m_a = 0$), $W_D^{(p)} = \sum_{a \in \text{mixed14}_D} \lambda_a V_a^{(p)}$, and for Neutral ($q = 0$), $\mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] \le 2\mathbb{E}_{\mu_p}[\varphi_a^2] + 2 m_a^2 \le 2 V_a^{(p)} + 2 V_a^{(1)}$ yields
   $$W_N^{(p)} = \sum_{a \in \text{mixed14}_0} \lambda_a \big(2 V_a^{(p)} + 2 V_a^{(1)}\big),$$
   strictly tighter than $4 V_a^{(p)}$ and requiring no monotonicity assumption on $V_a^{(p)}$.

---

## 2. Exact `E(mixed14, mixed14)` & Full `E(D14, D14)` Breakdown (`V`/`C`)

### 2A. `E(mixed14, mixed14)` Breakdown by Odd-Spin Base `oc`

| Odd Base `oc` | Neutral (`q=0`) | Double (`q=3,5,6`) | **Total `E_prof(mixed14)`** | Share |
|---:|---:|---:|---:|---:|
| `0` | `0.000000020695` | `0` | `0.000000020695` | `0.0%` |
| `4` | `0.000001126064` | `0` | `0.000001126064` | `0.1%` |
| `6` | `0.000009280808` | `0.000003895800` | `0.000013176607` | `0.6%` |
| `8` | `0.000055807605` | `0.000047372196` | `0.000103179800` | `5.0%` |
| `10` | `0.000240642095` | `0.000362919877` | `0.000603561971` | `29.0%` |
| `12` | `0.000458915367` | `0.000898668333` | `0.001357583700` | `65.3%` |
| **TOTAL (Batch 39)** | **`0.000765792632`** | **`0.001312856204`** | **`0.002078648836`** | **`100.0%`** |
| *Compare: Batch 26 `HG(V^(29/20))`* | *`0.002533756318`* | *`0.004762767717`* | *`0.007296524035`* | ***`3.51x` cut*** |

### 2B. Full `E(D14, D14)` Assembly (`10^-12` Directed Ceilings)

| Component | Neutral (`q=0`) | Double (`q=3,5,6`) | **Total** | Notes |
|---|---:|---:|---:|---|
| `E(pure14, pure14)` (Batch 22) | `0.000068734239` | `0.000041525357` | `0.000110259595` | Direct profile-orbit (`V`/`C`) |
| `E(mixed14, mixed14)` (Batch 39) | `0.000765792632` | `0.001312856204` | `0.002078648836` | 3-slice profile + 229 exact 2D norms (`V`/`C`) |
| `C(pure14, mixed14)` (1-way PSD) | `0.000229425748` | `0.000233488379` | `0.000462914126` | Exact `ceil_isqrt` (`2*C = 0.000925828252`) |
| **FULL `E(D14, D14)` (Batch 39)** | **`0.001293378366`** | **`0.001821358317`** | **`0.003114736683`** | **`2.93x` smaller than Batch 26 (`0.009131`)** |
| *Compare: Batch 15 `HG(D14)`* | *`0.100936414169`* | *`0.244642609754`* | *`0.345579023923`* | ***`110.95x` cumulative reduction*** |

---

## 3. Sharpened `C(mixed14, D4..D12)`, `C(D14, (D>=17)_even)`, and Propagated `D16` (`V`/`C`)

### 3A. `C(mixed14, D4..D12)` (One-Way Directed Ceilings)

| Cross (one-way) | Batch 26 | Batch 39 PSD | **Batch 39 Best** | Method / Reduction vs Batch 26 |
|---|---:|---:|---:|---|
| `C(mixed14, D4)` | `0.001380304136` | `0.000758836057` | **`0.000412206137`** | Centered pairwise local + 3-axis profile (`18,887/18,887` rows, **`3.35x`**) |
| `C(mixed14, D6)` | `0.001016218778` | `0.000547128324` | **`0.000130046451`** | Centered pairwise (`N=0.000088601722`, `D=0.000041444729`, **`7.81x`**) |
| `C(mixed14, D8)` | `0.000907195874` | `0.000491134732` | **`0.000487463175`** | Greedy row-partition PSD (`N=0.000326661464`, `D=0.000160801711`, **`1.86x`**) |
| `C(mixed14, D10)` | `0.002015735779` | `0.001080463628` | **`0.001080463628`** | Sector PSD (`N=0.000492381618`, `D=0.000588082011`, **`1.87x`**) |
| `C(mixed14, D12)` | `0.003035507125` | `0.001634917672` | **`0.001634917672`** | Sector PSD (`N=0.000915762313`, `D=0.000719155359`, **`1.86x`**) |
| **Sum `C(m14, D4..D12)` (1-way)** | **`0.008354961690`** | — | **`0.003745097061`** | **`2*C = 0.007490194121` (`2.23x` cut vs `0.016710`)** |

- **Full `D14` lower-degree increment:** **`0.012666838750`** (down **`-0.015235855242`** / **`2.20x` cut** from Batch 26 `0.027902693991`).

### 3B. `C(D14, (D>=17)_even)` (One-Way Directed Ceilings, $d_q = 18$)

| Sector | Whole `D14` PSD | `pure14` Best | `mixed14` Best (`W^(p)` HC at `p=31/20`) | **Batch 39 Best (1-way)** | Batch 34/37 (1-way) |
|---|---:|---:|---:|---:|---:|
| Neutral (`q=0`) | `0.002531845896` | `0.000583661486` (`PSD`) | `0.000256893577` (`HC >= 17`, centered) | **`0.000840555063`** | `0.004127671147` |
| Double (`q=3,5,6`) | `0.005222048883` | `0.000788301905` (`K=26`) | `0.000155881481` (`HC >= 17`) | **`0.000944183386`** | `0.009232472297` |
| **TOTAL `C(D14, >=17_even)`** | `0.007753894779` | `0.001371963391` | `0.000412775058` | **`0.001784738448`** | **`0.013360143444`** |

- **`2*C(D14, (D>=17)_even)`:** **`0.003569476896`** (down **`-0.023150809993`** / **`7.49x` cut** from Batch 34/37 `0.026720286887`).

### 3C. Propagated `C(D16, D14)` inside `D16_INC`
- Exact bit-for-bit replay of Batch 34's `C_D16_lower_sum` (`16124126108520866021447424734`) verified.
- Updating `C_PSD(D16, D14)` from `0.008104013745` (`B26 D14`) to **`0.004711613031`** (`B39 D14`) cuts `D16_INC` from `0.039505906378` to **`0.032721104951`** (saving **`-0.006784801428`**).

---

## 4. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

| Piece | Batch 37 (`10^-12` ceil) | **Batch 39 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12` + `pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| `D13` (`pure13` B17 + `mixed13` B37, hyb `D9`) | `0.006195885608` | `0.006195885608` | `0` | `V`/`C` |
| **`D14` (`pure14` B22 + `mixed14` B39)** | `0.027902693991` | **`0.012666838750`** | **`-0.015235855242`** | **`V`/`C`** |
| `D15` (B30 `pure15` + B27 `mixed15`, hyb `D9`) | `0.040119112565` | `0.040119112565` | `0` | `V`/`C` |
| **`D16` (B34 direct + B39 `D14` propagated)** | `0.039505906378` | **`0.032721104951`** | **`-0.006784801428`** | **`V`/`C`** |
| **Subtotal `E(D <= 16)` (prop, hyb `D9`)** | **`0.134685344996`** | **`0.112664688327`** | **`-0.022020656669`** | — |
| `E(D >= 17)` (Dot `HG` tail, exact replay) | `0.064324460759` | `0.064324460759` | `0` | `V` replay / `C` upstream |
| **`2 * C(D <= 16, D >= 17)` (5-block HC + PSD)** | `0.096094632937` | **`0.072943822946`** | **`-0.023150809993`** | **`V`/`C`** |
| **FULL ZERO-MISSING-PIECES TOTAL (prop, hyb `D9`)** | **`0.295104438692`** | **`0.249932972032`** | **`-0.045171466661` (`-15.31%`)** | **`17.08x` cap (`-85.58%` vs B15)** |
| **FULL ZERO-MISSING-PIECES TOTAL (prop, cons `D9`)** | **`0.295276560320`** | **`0.250105093660`** | **`-0.045171466661` (`-15.30%`)** | **`17.09x` cap** |
| *With `D16_INC` frozen at Batch 34 (hyb `D9`)* | *`0.295104438692`* | *`0.256717773459`* | *`-0.038386665234`* | *`17.54x` cap (`0.256889895087` cons)* |

Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.
