# Batch 37 — Exact 3-Slice External-Profile & Direct-Cross Sharpening of `mixed13` and Sub-`0.30` Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & Rigorous Directed-Rounding Arithmetic):**
  - Clean-room `mixed13` profile & direct-cross engine: [mixed13_sharpen_batch37.js](file:///D:/yang-mills-wilson-audit/m153/mixed13_sharpen_batch37.js) (`114.9s` = `1m 55s` on `D:\node.exe --max-old-space-size=8192`, exit `0`, exact `BigInt` scale `Q = 10^30`, outward-rounded positive `Float64` summation `FUP = 1 + 2^-48`, `FROUND = 1 + 2^-20` with normal-range `>= 1e-180` and `<= 10^7`-term guards, spot-checked against pure `BigInt` Q30 on `15/15` self rows and `5/5` rows per lower cross with **100% `float_up >= exact_bigint` PASS**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [mixed13_ledger_update_batch37.py](file:///D:/yang-mills-wilson-audit/m153/mixed13_ledger_update_batch37.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [mixed13_batch37_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed13_batch37_q30.json).
  - **Built-in clean-room sanity & regression checks (`V`):**
    - Exact replay of Batch 21 `mixed13` census: `10,607` raw symmetry orbits (`12,691` `splitModes` rows, `9,765` split-eligible theta/bridge orbits, `0` bridge-closed fallbacks), `12,404,421` supports (`10,255,167` Single + `2,149,254` Triple), `15,051,177` SU(2) intertwiner modes (`12,416,895` Single + `2,634,282` Triple) — **exact match**.
    - Exact lower odd-degree censuses: `D3 = 27` modes, `D5 = 324` modes, `D7 = 7,047` modes (`pure + mixed`, matching Dot's `all27 / all324 / all7047` identically).
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)`: `143982203939565372038128425182 === 143982203939565372038128425182` (**exact match**), plus Batch 34 baseline replay (`0.381477826394` vs `0.381477826389`, `+5e-12` conservative rounding from promoted 12-digit ceilings of the 4 unchanged cross blocks).
  - **Headline `E(mixed13, mixed13)` Bound (`15.22x` Cut vs Batch 21):**
    - **`E(mixed13, mixed13) <= 0.000810664800`** (`Single`: `0.000637305851`, `Triple`: `0.000173358950`) — down **`15.22x`** from Batch 21's `0.012342118603` (`16.48x` in Single, `10.61x` in Triple).
  - **Headline Full `E(D13, D13)` Bound (`10.00x` Cut vs Batch 21, `451.6x` vs Batch 15 `HG`):**
    - **`E(D13, D13) <= 0.001461029241`** (`Single`: `0.001183115794`, `Triple`: `0.000277913448`) — down **`10.00x`** from Batch 21's `0.014614473253`.
  - **Headline Full `D13` Lower-Degree Increment (`7.59x` Cut vs Batch 21):**
    - **Hybrid `D9`:** **`0.006195885608`** (down **`-0.040803858620`** from Batch 21's `0.046999744227`), combining direct pairwise local-smoothing + 3-slice profile crosses `C(m13, D3) = 0.000118201609` (`62.53x` cut), `C(m13, D5) = 0.000050515106` (`32.20x` cut), `C(m13, D7) = 0.000438026526` (`4.62x` cut), and sector PSD on `D9, D11`.
    - **Conservative `D9`:** **`0.006271837514`** (down **`-0.040803858620`** from Batch 21's `0.047075696133`).
  - **Headline `2*C(D13, (D>=17)_odd)` Cross (`10.12x` Cut vs Batch 34):**
    - **`2*C(D13, (D>=17)_odd) <= 0.004998751077`** (down **`-0.045569529084`** from Batch 34's `0.050568280160`), using exact `p`-tilted variance weights $W_S^{(p)}, W_T^{(p)}$ for direct Gauge-Tree HC on `mixed13 × (D>=17)_odd` (`p = 31/20`: `Single = 0.000391632770`, `Triple = 0.000066164545` — **`55x` tighter** than Batch 34's `mixed13` PSD).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total BREAKS BELOW `0.30`:**
    - **Hybrid `D9`:** **`0.295104438692`** (`20.16x` Dot's cap `0.014634589613`, **`-0.086373387698` / `-22.64%`** vs Batch 34 `0.381477826389`, **`-82.98%`** vs Batch 15 `1.733382672259`).
    - **Conservative `D9`:** **`0.295276560320`** (`20.18x` cap, **`-0.086373387698` / `-22.63%`** vs Batch 34 `0.381649948017`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's certified 2D transfer-matrix Schatten-3 norm tables (`16` base norms in `makeExt` + `213` certified 2D sector norms from `pure15_profile_sharpen_batch30.js`, `229` exact 2D norms total), Dot's directly pressure-certified `08:15` hypercontractive points (`HG-direct-grid.json`, exact integer check `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` odd-degree self caps (`E3..E11`), Batch 17 `pure13`, Batch 19 `pure12`, Batch 26 `D14`, Batch 30 `D15`, and Batch 34 `D16` + unchanged cross blocks.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `D13` is now **completely solved** as a major Wall 1 contributor (`D13_INC + 2*C(D13, >=17_odd) = 0.011195`, down from `0.097568` — an **`8.72x` total reduction** on `D13`'s ledger footprint!).
  - The remaining `0.295104` ledger is now concentrated in `E(D>=17) = 0.064324` (`21.8%`), `D15_INC = 0.040119` (`13.6%`), `D16_INC = 0.039506` (`13.4%`), `2*C(D15, >=17_odd) = 0.029693` (`10.1%`), `D14_INC = 0.027903` (`9.5%`), and `2*C(D14, >=17_even) = 0.026720` (`9.1%`). Applying this exact same `mixed` 3-slice profile + $W^{(p)}$ HC-cross technology to **`mixed14`** and **`mixed15`** is the immediate next high-leverage Wall 1 target!
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Proof Ingredients (`V`/`C`)

1. **Exact 3-Slice External-Profile Bound on `E(mixed13, mixed13)`:**
   Every mode $\varphi_a \in \text{mixed13}_q$ ($q \in \{1, 2, 4, 7\}$) has odd-popcount center charge, hence **exact zero Wilson expectation** ($\mathbb{E}_\mu[\varphi_a] = 0$, $\text{Cov}_\mu(\varphi_a, \varphi_b) = \mathbb{E}_\mu[\varphi_a \varphi_b]$). For any time axis $t \in \{0, 1, 2\}$ and any pair $(a, b)$ in the same sector $q$, slicing the $3^3$ torus into 3 spatial layers yields
   $$|\mathbb{E}_\mu[\varphi_a \varphi_b]| \le \frac{\text{fac}_t(a)\,\text{fac}_t(b)}{L_3} \prod_{s=0}^{2} \left\| T_{\text{ext}_{t,s}(a) \cup \text{ext}_{t,s}(b)} \right\|_3,$$
   where $L_3 \le Z$ is the certified partition-function lower bound, $\text{fac}_t(a)$ is the exact spatial-slice operator-norm factor (`min(profMix, profH)` on the `9,765` split-eligible theta/bridge orbits, `profH` otherwise), and $\|T_{\text{ext}_a \cup \text{ext}_b}\|_3$ is upper-bounded via SU(2) Clebsch–Gordan fusion into `229` certified 2D transfer-matrix Schatten-3 tables ($\|T_{\text{ex}}\|_3^3 = \sum_{q=0}^3 \|T_{\text{ex},q}\|_3^3$) with `staticCap` fallback for spins $\ge 3$. Grouping all `12,404,421` supports by their 3-slice external cuts along axis `0` (`q=1: 222,294`, `q=2/4: 114,814`, `q=7: 55,377` groups) collapses the inner sum over $b$ to a single exact pass per orbit row `a`.
2. **Direct Pairwise Uniform-$r_n(4)$ Local Smoothing + 3-Axis Profile on `C(mixed13, D3/D5/D7)`:**
   For `D3` (`27` modes) and `D5` (`324` modes), each pair $(a, b)$ takes the minimum of the 3-axis external-profile bound and the uniform-staple coplaquette-free attenuation bound (using only exact Bessel ratios $r_n(4)$ and exact projected-Haar spanning-forest variances $V_a^{(1)}, M_a$, with zero external pin constants). For `D7` (`7,047` modes), we evaluate the exact 3-slice external-profile cross. All three crosses also check greedy row-partition PSD optimization (here `10,466 / 10,466` Single rows beat PSD directly!).
3. **Exact $p$-Tilted Direct Gauge-Tree HC Cross on `C(mixed13, (D>=17)_odd)`:**
   Since $\mathbb{E}_\mu[\varphi_a] = 0$ and $\lambda_b \le r_1(1)^{D_b} \le (r_1(1)/s)^K s^{\Gamma_b}$ for all $b \in (D \ge K)_q$ ($s \in (r_1(1), 1)$), Parseval + Gauge-Tree Poisson Hypercontractivity ($s^{81} \le (p - 1)^{55}$, $p \in (1, 2]$) + Jensen ($p \le 2$) gives:
   $$C(\text{mixed13}_q, (D \ge K)_q) \le \left(\sum_{a \in \text{mixed13}_q} \lambda_a V_a^{(p)}\right) N_p \left(\frac{r_1(1)}{s}\right)^K,$$
   where $W_S^{(p)} = \sum_{q \in \{1,2,4\}} \sum_{a \in \text{mixed13}_q} \lambda_a V_a^{(p)}$ and $W_T^{(p)}$ are evaluated exactly under $\mu_p$ (coupling $\beta' = p$, max staple $4p$) across all `9` directly pressure-certified points.

---

## 2. Exact `E(mixed13, mixed13)` & Full `E(D13, D13)` Breakdown (`V`/`C`)

### 2A. `E(mixed13, mixed13)` Improvement Across Methods

| Method | Single (`q=1,2,4`) | Triple (`q=7`) | **Total `E(mixed13)`** | Ratio vs Batch 21 |
|---|---:|---:|---:|---:|
| Batch 21 `HG(V^(29/20) + split)` | `0.010503030755` | `0.001839087849` | `0.012342118603` | `1.00x` |
| Batch 37 3-slice profile (16 base 2D norms) | `0.001748938373` | `0.000304020921` | `0.002052959294` | `6.01x` |
| **Batch 37 3-slice profile (229 certified 2D norms)** | **`0.000637305851`** | **`0.000173358950`** | **`0.000810664800`** | **`15.22x`** |

*Breakdown by odd-spin base `oc` (at 229 certified 2D norms):*
- `oc = 3`: `0.000000168685` (`S`), `0` (`T`)
- `oc = 5`: `0.000002203064` (`S`), `0` (`T`)
- `oc = 7`: `0.000022685236` (`S`), `0` (`T`)
- `oc = 9`: `0.000186641578` (`S`), `0.000039527044` (`T`), total `0.000226168622` (`27.9%`)
- `oc = 11`: `0.000425607290` (`S`), `0.000133831906` (`T`), total `0.000559439196` (`69.0%`)

### 2B. Full `E(D13, D13)` Assembly (`10^-12` Directed Ceilings)

| Component | Single (`q=1,2,4`) | Triple (`q=7`) | **Total** | Notes |
|---|---:|---:|---:|---|
| `E(pure13, pure13)` (Batch 17) | `0.000083750556` | `0.000012279079` | `0.000096029634` | Direct profile-orbit (`V`/`C`) |
| `E(mixed13, mixed13)` (Batch 37) | `0.000637305851` | `0.000173358950` | `0.000810664800` | 3-slice profile + 229 exact 2D norms (`V`/`C`) |
| `C(pure13, mixed13)` (1-way PSD) | `0.000231029694` | `0.000046137710` | `0.000277167404` | Exact `ceil_isqrt` (`2*C = 0.000554334808`) |
| **FULL `E(D13, D13)` (Batch 37)** | **`0.001183115794`** | **`0.000277913448`** | **`0.001461029241`** | **`10.00x` smaller than Batch 21 (`0.014614`)** |
| *Compare: Batch 15 `HG(D13)`* | *`0.526094992250`* | *`0.133759840647`* | *`0.659854832896`* | ***`451.6x` cumulative reduction*** |

---

## 3. Sharpened `C(mixed13, D3..D11)` & `C(D13, (D>=17)_odd)` (`V`/`C`)

### 3A. `C(mixed13, D3..D11)` (One-Way Directed Ceilings)

| Cross (one-way) | Batch 21 | Batch 37 PSD | **Batch 37 Best** | Method / Reduction vs Batch 21 |
|---|---:|---:|---:|---|
| `C(mixed13, D3)` | `0.007391394181` | `0.001820719308` | **`0.000118201609`** | Direct pairwise local + 3-axis profile (**`62.53x`**) |
| `C(mixed13, D5)` | `0.001626560490` | `0.000400670025` | **`0.000050515106`** | Direct pairwise local + 3-axis profile (**`32.20x`**) |
| `C(mixed13, D7)` | `0.002022967014` | `0.000498316693` | **`0.000438026526`** | Direct 3-slice profile (**`4.62x`**) |
| `C(mixed13, D9)` | `0.002180658130` | `0.000557961699` | **`0.000557961699`** | Sector PSD (`S=0.000453`, `T=0.000105`, **`3.91x`**) |
| `C(mixed13, D11)` | `0.002361180699` | `0.000592848271` | **`0.000592848271`** | Sector PSD (`S=0.000536`, `T=0.000057`, **`3.98x`**) |
| **Sum `C(m13, D3..D11)` (1-way)** | **`0.015582760513`** | — | **`0.001757553209`** | **`2*C = 0.003515106418` (`8.87x` cut vs `0.031166`)** |

- **Full `D13` lower-degree increment (hybrid `D9`):** **`0.006195885608`** (down `-0.040803858620` from Batch 21 `0.046999744227`).
- **Full `D13` lower-degree increment (conservative `D9`):** **`0.006271837514`** (down `-0.040803858620` from Batch 21 `0.047075696133`).

### 3B. `C(D13, (D>=17)_odd)` (One-Way Directed Ceilings)

| Sector | Whole `D13` PSD | `pure13` Best | `mixed13` Best (`W^(p)` HC at `p=31/20`) | **Batch 37 Best (1-way)** | Batch 34 (1-way) |
|---|---:|---:|---:|---:|---:|
| Single (`q=1,2,4`) | `0.006306260124` | `0.001677714376` (`K=25`) | `0.000391632770` (`HC >= 17`) | **`0.002069347145`** | `0.023314675029` |
| Triple (`q=7`) | `0.001731054710` | `0.000363863850` (`PSD`) | `0.000066164545` (`HC >= 17`) | **`0.000430028394`** | `0.001969465051` |
| **TOTAL `C(D13, >=17_odd)`** | `0.008037314834` | `0.002041578226` | `0.000457797315` | **`0.002499375539`** | **`0.025284140080`** |

- **`2*C(D13, (D>=17)_odd)`:** **`0.004998751077`** (down **`-0.045569529084`** / **`10.12x` cut** from Batch 34 `0.050568280160`).

---

## 4. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

| Piece | Batch 34 (`10^-12` ceil) | **Batch 37 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12` + `pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| **`D13` (`pure13` B17 + `mixed13` B37, hyb `D9`)** | `0.046999744227` | **`0.006195885608`** | **`-0.040803858620`** | **`V`/`C`** |
| `D14` (B22 `pure14` + B26 `mixed14`) | `0.027902693991` | `0.027902693991` | `0` | `V`/`C` |
| `D15` (B30 `pure15` + B27 `mixed15`, hyb `D9`) | `0.040119112565` | `0.040119112565` | `0` | `V`/`C` |
| `D16` (B34 direct `BigInt` unified `D16`) | `0.039505906378` | `0.039505906378` | `0` | `V`/`C` |
| **Subtotal `E(D <= 16)` (hyb `D9`)** | **`0.175489203615`** | **`0.134685344996`** | **`-0.040803858620`** | — |
| `E(D >= 17)` (Dot `HG` tail, exact replay) | `0.064324460759` | `0.064324460759` | `0` | `V` replay / `C` upstream |
| **`2 * C(D <= 16, D >= 17)` (5-block HC + PSD)** | `0.141664162015` | **`0.096094632937`** | **`-0.045569529078`** | **`V`/`C`** |
| **FULL ZERO-MISSING-PIECES TOTAL (hyb `D9`)** | **`0.381477826389`** | **`0.295104438692`** | **`-0.086373387698` (`-22.64%`)** | **`20.16x` cap (`-82.98%` vs B15)** |
| **FULL ZERO-MISSING-PIECES TOTAL (cons `D9`)** | **`0.381649948017`** | **`0.295276560320`** | **`-0.086373387698` (`-22.63%`)** | **`20.18x` cap** |

Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.
