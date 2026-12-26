# Batch 18 — Direct Hypercontractive Low × High Cross Bound for `D<=12 × D>=22` (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exact Directed-Rounding Arithmetic & Bit-for-Bit Replays):**
  - Clean-room script: [high_low_hc_cross_batch18.py](file:///D:/yang-mills-wilson-audit/m153/high_low_hc_cross_batch18.py) (exact `fractions.Fraction` + integer `ceil_isqrt`, zero floating-point rounding).
  - **Independent replay of Dot's `check_high_simple_hc_cross.py` (`D19..D27` from raw `mitm-mask-audit.out`):**
    - All 180 `H` rows parsed; all 9 degree charge counts (`D19..D27`) match exactly; all 9 `P2[d, q]` vectors (`10^-18`) and all 7 cutoffs (`K = 20..32` even) match `high-simple-hc-cross.json` **bit-for-bit**.
    - Raw `D13..D18` census (`r7-dec25-0645-root/specialists/2026-12-25-r7-odd3-rooted-high-simple-incidence-census.md`) is not bundled in `dot_r7_0815/`; `P2`-only check from `high-simple-hc-cross.json` accounts for `96.05%` of the `13-18` bound, with positive neutral `A`-term residual `3.95%`.
  - **Independent replay of Dot's `check_actual_low_far_hypercontractive.py`:**
    - All 100 `(ell, cutoff)` entries (`ell = 3..12`, `cutoff = 14..32` even) match `low-far-hypercontractive.json` **bit-for-bit**.
  - **Direct HC Cross `C_HC(D<=12, D>=22)` DECISIVELY BEATS Batch 15 PSD by `82.46x` (`68.44x` even against `C_PSD(cap, D>=22)`):**
    - Batch 15 `C_PSD(D<=12, D>=22) = 0.004126365836` (`2*C = 0.008252731672`)
    - Batch 15 `C_PSD(cap,   D>=22) = 0.003424826093` (`2*C = 0.006849652186`)
    - Batch 18 `C_HC_3p(D<=12, D>=22) = 0.000053025921` (`2*C = 0.000106051841`, Dot 07:45 3-point grid `{1.42, 1.6, 1.7}`)
    - Batch 18 `C_HC_full(D<=12, D>=22) = 0.000050043144` (`2*C = 0.000100086288`, full 08:15 certified grid, optimal `p = 33/20 = 1.65` direct pressure point!)
    - **Exact `2*C` savings on `D<=12 × D>=22`: `-0.008152645385`** (`55.7%` of Dot's entire sufficient cap `0.014634589613`).
  - **Exact crossover `K` where direct HC beats PSD:**
    - Against `C_PSD(D<=12, D>=K)`: **`K = 15`** (`0.071852` vs `0.082706`, `1.15x` tighter; at `K = 14`, PSD still wins `0.119915` vs `0.228032`).
    - Against `C_PSD(cap, D>=K)`: **`K = 16`** (`0.032512` vs `0.045903`, `1.41x` tighter; at `K = 15`, `cap` PSD is `0.068645` vs HC `0.071852`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's certified upstream `actual-low-pin.json.out` (`P2[d, q]` for `d = 3..12`, `A <= 0.117410`), `HG-direct-grid.json` / `HG-grid.json` (`N_p >= ||mu||_p^2` with `s^{81} <= (p-1)^{55}` verified by exact integer power assertion for all 109 grid points), `far-tail-independent-output.txt` (`G[M][q][d]`), and `D<=11` / `mixed12` / `pure12` caps from Batch 15.
  - Notably, **every winning `(p, s, N_p)` across `K = 13..28`** (`p in {29/20, 3/2, 31/20, 33/20, 17/10, 7/4}`) comes from a **direct** rank-trace pressure-certified point (`0745-direct` or `0815-direct`), not an interpolated grid point.
- **`N` (Not Proved / Open Frontier):**
  - Replacing `C_PSD(D<=12, D>=22)` eliminates the `D<=12 × D>=22` cross bottleneck (`E(D>=22) + 2*C_HC(D<=12, D>=22) = 0.000901573318`, only **`6.16%`** of Dot's cap, down from `52.3%` in Batch 15).
  - However, the complete zero-missing-pieces $\beta = 1$ total only moves from `1.733382672259` to **`1.732648659735`** (hybrid split at `K = 19`, saving `0.000734012525`) or `1.800465710591` to **`1.792313065207`** (Method A, saving `0.008152645385`), because `D13–D21` self (`1.368092844236`) and `D<=12 × D13..D18` still dominate.
  - The fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Hypercontractive Low × High Cross Inequality

By $\mathbb{Z}_2^3$ center symmetry on the $3^3$ torus ($81$ links), the $8$ center-charge sectors $q \in \{0, \dots, 7\}$ are mutually orthogonal under the $\beta = 1$ Wilson measure $\mu$, and total degree parity matches $\operatorname{popcount}(q) \bmod 2$. For a low family $L = \bigsqcup_q L_q$ and a disjoint high family $H = \bigsqcup_q H_q$ with minimum degree $d_q = K + \mathbf{1}_{K \not\equiv |q| \pmod 2}$ in sector $q$:

1. Write $h_a = \mu (f_a - m_a)$ (gauge-invariant for all $a \in L_q$, with $m_a = 0$ for $q \neq 0$).
2. For any $s \in (0, 1)$ and $p \in (1, 2]$ satisfying the gauge-tree Poisson/conformal hypercontractive condition $s^{81} \le (p - 1)^{55}$, the semigroup $P_{\sqrt{s}}$ is $L^p(\text{Haar}) \to L^2(\text{Haar})$ contractive on gauge-invariant functions, and $\lambda_b \le (r / s)^{d_q} s^{D_b} \le (r / s)^{d_q} s^{\Gamma_b}$ for all $b \in H_q$.
3. By Parseval, hypercontractivity, and vector Minkowski ($\ell^2(L^p) \le L^p(\ell^2)$ for $1 \le p \le 2$) plus $L^p(\mu_p) \le L^2(\mu_p)$:
   $$C(L_q, H_q) \le N_p \left(\frac{r}{s}\right)^{d_q} W_q, \qquad W_q = \begin{cases} \bigl(\sqrt{P_{2,0}} + \sqrt{A}\bigr)^2, & q = 0, \\ P_{2,q}, & q \neq 0, \end{cases}$$
   where $N_p \ge \|\mu\|_{L^p(\text{Haar})}^2$, $P_{2,q}$ uniformly bounds $\mathbb{E}_{\mu_p}[\sum_{a \in L_q} \lambda_a f_a^2]$ for all $p \le 2$, and $A \le 0.117410$ bounds $\sum_{a \in L_0} \lambda_a m_a^2$.
4. Because sectors $q$ are summed independently, $(p_q, s_q, N_{p_q})$ can be optimized **per charge sector** $q$ over all 109 certified grid points in `HG-grid.json` + `HG-direct-grid.json` + `{1.42, 1.6, 1.7, 2.0}`.

---

## 2. Independent Replay of Dot's `check_high_simple_hc_cross.py` (`D19..D27`)

Replayed directly from raw `mitm-mask-audit.out` (180 `H` rows, `D19..D27`). Every charge count, `P2[d, q]` vector, and 3-param bound matches `high-simple-hc-cross.json` **bit-for-bit** at `10^-18` (`A(D19..D27) = 0.000008334521500598`):

| Cutoff `K` | Dot 3-param (`exact match`) | Full 08:15 grid (`per-q`, exact $r_1(1)$) | Ratio |
|---:|---:|---:|---:|
| `20` | `0.000000252160736624` | `0.000000217698248501` | `1.158x` |
| `22` | `0.000000023614193387` | `0.000000022550250072` | `1.047x` |
| `24` | `0.000000002211407442` | `0.000000002211345419` | `1.000x` |
| `26` | `0.000000000207092523` | `0.000000000205658847` | `1.007x` |
| `28` | `0.000000000019393674` | `0.000000000017855161` | `1.086x` |
| `30` | `0.000000000001816167` | `0.000000000001479152` | `1.228x` |
| `32` | `0.000000000000170080` | `0.000000000000115544` | `1.472x` |

---

## 3. Direct HC Cross `C_HC(D<=12, D>=K)` vs. Batch 15 PSD (`K = 13..28`)

All values are **one-way** cross upper bounds (`10^-12` directed ceilings). Multiply by `2` for the two-way cross contribution `2*C` in the covariance ledger.

| `K` | `C_PSD(D<=12, >=K)` | `C_PSD(cap, >=K)` | `C_HC_3p(D<=12)` | `C_HC_full(D<=12)` | `PSD/HC` | `cap/HC` | Opt `p` (even / odd) |
|---:|---:|---:|---:|---:|---:|---:|:---:|
| `13` | `0.170652215504` | `0.141638958763` | `0.536038820166` | `0.473160401516` | `0.36x` | `0.30x` | `3/2` / `29/20` |
| `14` | `0.119914551162` | `0.099527405003` | `0.275037915150` | `0.228032054401` | `0.53x` | `0.44x` | `3/2` / `3/2` |
| **`15`** | `0.082706250382` | `0.068645034304` | `0.100581347792` | **`0.071852296612`** | **`1.15x`** | `0.96x` | `31/20` / `3/2` |
| **`16`** | `0.055306208702` | `0.045903381861` | `0.045553610809` | **`0.032511549868`** | **`1.70x`** | **`1.41x`** | `31/20` / `31/20` |
| `17` | `0.036966433891` | `0.030681624555` | `0.012530962137` | `0.009581767980` | `3.86x` | `3.20x` | `31/20` / `31/20` |
| `18` | `0.024611937029` | `0.020427564469` | `0.005259338855` | `0.004224947898` | `5.83x` | `4.83x` | `31/20` / `31/20` |
| `19` | `0.016014726951` | `0.013292000011` | `0.001446747577` | `0.001199843191` | `13.35x` | `11.08x` | `33/20` / `31/20` |
| **`20`** | `0.010203542601` | `0.008468798049` | `0.000566229596` | **`0.000483112370`** | **`21.12x`** | **`17.53x`** | `33/20` / `33/20` |
| `21` | `0.006493662795` | `0.005389649552` | `0.000137959736` | `0.000124782097` | `52.04x` | `43.19x` | `33/20` / `33/20` |
| **`22`** | `0.004126365836` | `0.003424826093` | `0.000053025921` | **`0.000050043144`** | **`82.46x`** | **`68.44x`** | `33/20` / `33/20` |
| **`24`** | `0.001609043717` | `0.001335483844` | `0.000004965739` | **`0.000004965601`** | **`324.04x`** | **`268.95x`** | `17/10` / `17/10` |
| **`26`** | `0.000611663688` | `0.000507672330` | `0.000000465029` | **`0.000000463678`** | **`1319.16x`** | **`1094.88x`** | `17/10` / `7/4` |
| `28` | `0.000223300105` | `0.000185335973` | `0.000000043549` | `0.000000040526` | `5510.05x` | `4573.26x` | `7/4` / `7/4` |

### Sector Breakdown of `C_HC_full(D<=12, D>=22)`

| Center Sector | One-Way Bound (`10^-18` ceil) | Optimal `(p, source)` |
|---|---:|:---:|
| Neutral (`q=0`, mult `1`) | `0.000024182183054165` | `33/20` (`0815-direct`) |
| Single (`q=1,2,4`, mult `3`) | `0.000008089322082279` | `33/20` (`0815-direct`) |
| Double (`q=3,5,6`, mult `3`) | `0.000017224530430966` | `33/20` (`0815-direct`) |
| Triple (`q=7`, mult `1`) | `0.000000547108157349` | `33/20` (`0815-direct`) |
| **Total One-Way `C`** | **`0.000050043143724759`** | `ceil12 = 0.000050043144` |
| **Total Two-Way `2*C`** | **`0.000100086287449517`** | `ceil12 = 0.000100086288` |

---

## 4. Per-Degree Low Breakdown (`D3..D12` Separately vs. `D>=20, 22, 24, 26`)

Odd degrees (`D3, D5, D7, D9, D11`) have empty neutral sector (`A = 0` exact). For even degrees (`D4, D6, D8, D10, D12`), `D_d*` shows the `P2`-only contribution (`A = 0`) and `D_d+A` conservatively assigns the full neutral mean-square `A_tot = 0.117410` to that single degree. In the combined `D<=12` row, `A_tot` is applied **once** to the summed neutral `P2`.

| Low Block | `D>=20` (full HC) | `D>=22` (full HC) | `D>=24` (full HC) | `D>=26` (full HC) |
|---|---:|---:|---:|---:|
| `D3` | `0.000010390685` | `0.000001076318` | `0.000000102417` | `0.000000009425` |
| `D4*` / `D4+A` | `0.000039860333` / `0.000077727511` | `0.000004128929` / `0.000008051396` | `0.000000413206` / `0.000000805750` | `0.000000038696` / `0.000000075457` |
| `D5` | `0.000007193641` | `0.000000745153` | `0.000000070905` | `0.000000006525` |
| `D6*` / `D6+A` | `0.000029213426` / `0.000055280989` | `0.000003026070` / `0.000005726276` | `0.000000302837` / `0.000000573062` | `0.000000028360` / `0.000000053666` |
| `D7` | `0.000014908943` | `0.000001544342` | `0.000000146951` | `0.000000013523` |
| `D8*` / `D8+A` | `0.000053170911` / `0.000086265838` | `0.000005507704` / `0.000008935838` | `0.000000551188` / `0.000000894261` | `0.000000051618` / `0.000000083745` |
| `D9` | `0.000018296774` | `0.000001895270` | `0.000000180343` | `0.000000016596` |
| `D10*` / `D10+A` | `0.000078499712` / `0.000113239092` | `0.000008131385` / `0.000011729860` | `0.000000813755` / `0.000001173875` | `0.000000076206` / `0.000000109931` |
| `D11` | `0.000032585341` | `0.000003375350` | `0.000000321179` | `0.000000029556` |
| `D12*` / `D12+A` | `0.000128774813` / `0.000169220883` | `0.000013339126` / `0.000017528728` | `0.000001334924` / `0.000001754201` | `0.000000125012` / `0.000000164276` |
| **`D<=12` (combined)** | **`0.000483112370`** | **`0.000050043144`** | **`0.000004965601`** | **`0.000000463678`** |

---

## 5. Exact Savings & Updated $\beta = 1$ Full Ledger

### High-Tail Budget: `E(D>=K) + 2*C(D<=12, D>=K)` vs. Batch 15 PSD

| Cutoff `K` | `E(D>=K)` | Batch 15: `E + 2*C_PSD(cap)` | Batch 18: `E + 2*C_HC(D<=12)` | Batch 18 Share of Cap |
|---:|---:|---:|---:|---:|
| `18` | `0.028513637974` | `0.069368766911` (`474.0%`) | `0.036963533768` | `252.58%` |
| `20` | `0.004900755148` | `0.021838351245` (`149.2%`) | `0.005866979887` | `40.09%` |
| **`22`** | **`0.000801487031`** | `0.007651139216` (`52.3%`) | **`0.000901573318`** | **`6.16%`** |
| `24` | `0.000121869977` | `0.002792837663` (`19.1%`) | `0.000131801179` | `0.90%` |
| `26` | `0.000017611099` | `0.001032955758` (`7.1%`) | `0.000018538454` | `0.13%` |

### Updated Complete $\beta = 1$ Full Ledger (Zero Missing Pieces)

| Assembly | Batch 15 Total | Batch 18 Total | Exact Savings | Ratio to Cap `0.014634589613` |
|---|---:|---:|---:|---:|
| Method A (split `13..21` / `>=22`, HC on `<=12 × >=22`) | `1.800465710591` | **`1.792313065207`** | `-0.008152645385` | `122.47x` |
| Method B (unified `D>=13` HG + hybrid cross split `K=19`) | `1.733382672259` | **`1.732648659735`** | `-0.000734012525` | `118.39x` |

**Takeaway:** Direct gauge-tree hypercontractivity **completely removes** the `D<=12 × D>=22` cross bottleneck (`2*C` drops from `0.008252731672` to `0.000100086288`, an `82.46x` reduction saving `55.7%` of Dot's cap). Combined with `E(D>=22) = 0.000801487031`, the entire `D>=22` tail plus its cross against `D<=12` now uses only **`6.16%`** of Dot's cap. The remaining `~118x` gap in the complete $\beta = 1$ ledger sits squarely in `D13..D21` self (`1.368092844236`), `D<=12 × D13..D18`, and `D13..D21 × D>=22`.
