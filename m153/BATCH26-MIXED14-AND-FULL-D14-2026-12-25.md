# Batch 26 — Exact Directed-Rounding `mixed14` Upper Bound, Full `D14` Assembly, and Updated Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` Directed-Rounding Arithmetic):**
  - Standalone script: [mixed14_directed_bound_batch26.js](file:///D:/yang-mills-wilson-audit/m153/mixed14_directed_bound_batch26.js) (`91.1s` on `D:\node.exe --max-old-space-size=8192`, exit `0`, scale `Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final outputs rounded upward to `10^-12`; **zero floating-point arithmetic in any bound**).
  - **Clean-room sanity checks (`V`):**
    - `even[12]` base Eulerian pool: **`5,769`** symmetry orbits (`2,102` `simple12` + `3,667` `nonsimple12`), **`6,631,956`** total supports — **exact match** with Batch 12 `pure12` (`1,804,734` Neutral + `3 × 1,609,074` Double).
    - `mixed12` census (`oc in {0, 4, 6, 8, 10}`): **`2,322`** support symmetry orbits, **`2,456,001`** supports (`881,604` Neutral + `1,574,397` Double), **`2,812,806`** SU(2) intertwiner modes (`993,060` Neutral + `1,819,746` Double) — **exact bit-for-bit match** with Dot's `mixed12` mode census (`2,812,806` modes; Dot's `2,659` rows = `2,322` support orbits + `337` split-mode sub-rows).
  - **Exact exhaustive `mixed14` census on the $3^3$ torus (`oc in {0, 4, 6, 8, 10, 12}`):**
    - **`49,418`** symmetry orbits (`44,773` split-eligible theta/bridge orbits = `90.6%`; `maxLabel = 4`).
    - **`59,864,751`** supports (`18,183,528` Neutral `q = 0` + `41,681,223` Double `q in {3, 5, 6}`).
    - **`77,169,672`** SU(2) intertwiner modes (`23,138,784` Neutral + `54,030,888` Double).
  - **Bit-for-bit `10^30` replay of Dot's `E(D >= 15)` from `far-tail-independent-output.txt`:**
    - `321986530482854296144002575620 === 321986530482854296144002575620` (**EXACT MATCH**; `ceil12 = 0.321986530483`), decomposed by center sector into Neutral (`0.026154713082`), Double (`0.073431460878`), Single (`0.173190680227`), and Triple (`0.049209676298`).
  - **Headline `mixed14` Self Bound (`p = 29/20 = 1.45` wins both Neutral and Double over `1.42`, `3/2`, and `31/20`; directly pressure-certified point `s = 2907/5000`, `N_p = 5861`):**
    - **`E(mixed14, mixed14) <= 0.007296524035`** (`Neutral`: `0.002533756318`, `Double`: `0.004762767717`) using exact projected-Haar spanning-forest + exact SU(2) theta/bridge variance `V_a^(29/20)` (or `0.009601331239` forest-only without theta/bridge split; `0.119819798849` using coarse $L^\infty$ `M^2`).
    - **`47.36x` smaller** than Batch 15's coarse `HG` `D14 = 0.345579023923`.
  - **Headline Full `D14` Self Bound (`pure14 + mixed14 + 2*C(pure14, mixed14)`):**
    - **`E(D14, D14) <= 0.009130862664`** (`Neutral`: `0.003437130149`, `Double`: `0.005693732515`) — **`37.85x` smaller** than Batch 15's `HG` `D14 = 0.345579023923` (`29.37x` in Neutral, `42.97x` in Double).
  - **Headline Full `D14` Lower-Degree Increment (`pure14_inc + mixed14 + 2*C(p14, m14) + 2*C(m14, D4..D12)`):**
    - **`0.027902693991`**.
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total (breaks below `1.0` for the first time):**
    - **`0.755516152493`** (`51.63x` Dot's cap `0.014634589613`, hybrid `D9`; `0.755592104399` conservative `D9`), saving **`-0.341042666913` (`-31.10%`)** relative to Batch 21 (`1.096558819405`) and **`-0.977866519767` (`-56.41%`)** relative to Batch 15 (`1.733382672259`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified `08:15` hypercontractive points (`29/20`, `3/2`, `31/20`) from `HG-direct-grid.json` (with exact integer assertion `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 15`, Dot's `08:15` + Batch 5–8 + Batch 12 even-degree self caps (`E4_N, E6_N/D, E8_N/D, E10_N/D, E12_N/D`), Batch 19's sharpened `pure12`, Batch 21's full `D13`, and Batch 22's `pure14`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `E(D >= 15) = 0.321987` + `2*C(D<=14, D>=15) = 0.337665` still account for `87.3%` of the complete zero-missing-pieces total (`0.755516`).
  - `D13` (`0.047000`) and `D14` (`0.027903`) lower increments are still dominated by global hypercontractive `N_p * s^{-D}` and 1-way PSD crosses to `D<=12`.
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Proof Structure for `E(mixed14, mixed14)` Including Centered `q = 0` (`V`/`C`)

For even-popcount center sectors $q \in \{0, 3, 5, 6\}$, every spin-network basis function $\varphi_a \in \text{mixed14}_q$ has total doubled-spin degree $D_a = \sum_{e=0}^{80} n_e(a) = 14$.

1. **Exact PSD Trace Dominance for Centered Covariance in $q = 0$:** For $q \in \{3, 5, 6\}$, $\mathbb{E}_\mu[\varphi_a] = 0$ identically by $\mathbb{Z}_2^3$ center symmetry. For $q = 0$ (Neutral), $\mathbb{E}_\mu[\varphi_a]$ is generally nonzero, so the Hilbert–Schmidt kernel is the centered covariance matrix $C_{ab} = \operatorname{Cov}_\mu(\varphi_a, \varphi_b) = M_{ab} - u_a u_b$, where $M_{ab} = \mathbb{E}_\mu[\varphi_a \varphi_b] = \langle \mu \varphi_a, \varphi_b \rangle_{\text{Haar}}$ and $u_a = \mathbb{E}_\mu[\varphi_a]$. Since $C \succeq 0$ and $M - C = u u^T \succeq 0$, with $D = \operatorname{diag}(\lambda_a) \succ 0$ we have $0 \preceq D^{1/2} C D^{1/2} \preceq D^{1/2} M D^{1/2}$. Setting $A = D^{1/2} C D^{1/2}$ and $B = D^{1/2} M D^{1/2}$,
   $$\operatorname{Tr}(B^2 - A^2) = \operatorname{Tr}\big((B - A)^{1/2}(B + A)(B - A)^{1/2}\big) \ge 0,$$
   hence
   $$E_{\text{cov}}(\text{mixed14}_q, \text{mixed14}_q) = \operatorname{Tr}(A^2) \le \operatorname{Tr}(B^2) = \sum_{a, b \in \text{mixed14}_q} \lambda_a \lambda_b \langle \mu \varphi_a, \varphi_b \rangle_{\text{Haar}}^2.$$
2. **Global AM-GM + Gauge-Tree Poisson Hypercontractivity:** By AM-GM ($\lambda_a \lambda_b \le \frac{1}{2}(\lambda_a^2 + \lambda_b^2)$), Parseval, and $L^p \to L^2$ contractivity of $P_{\sqrt{s}}$ on the $55$ chord links whenever $s^{81} \le (p - 1)^{55}$ ($p \in (1, 2]$):
   $$E_{\text{cov}}(\text{mixed14}_q, \text{mixed14}_q) \le N_p s^{-14} \sum_{a \in \text{mixed14}_q} \lambda_a^2 \mathbb{E}_{\mu_p}[|\varphi_a|^2] \le N_p s^{-14} \sum_{a \in \text{mixed14}_q} \lambda_a^2 V_a^{(p)}.$$
3. **Exact Variance Bound $V_a^{(p)} \ge \mathbb{E}_{\mu_p}[|\varphi_a|^2]$:** Under $\mu_p \propto \mu^p$ ($\beta' = p$, max staple coupling $4p$), Dot's projected-Haar spanning-forest bound (`highV`, with `capMoment(n, k)` evaluated at exact directed Bessel ratios $r_m(4p)$) and exact SU(2) theta/bridge variance identities (`splitModes`, with $r_2(4p)$) hold verbatim.

---

## 2. Exact `mixed12` Sanity Check & Exact `mixed14` Census on the $3^3$ Torus (`V`)

### 2A. `mixed12` Sanity Check vs. Dot's Census (`2,812,806` Modes)

| Odd Base `oc` | `+2` Additions `k` | `mixed12` Orbits | Supports Neutral (`q=0`) | Supports Double (`3x`) | Modes Neutral (`q=0`) | Modes Double (`3x`) |
|---:|---:|---:|---:|---:|---:|---:|
| `0` | `6` | `11` | `1,674` | `0` | `1,836` | `0` |
| `4` | `4` | `28` | `15,795` | `0` | `17,739` | `0` |
| `6` | `3` | `153` | `49,194` | `42,039` | `56,970` | `55,404` |
| `8` | `2` | `484` | `177,957` | `302,292` | `198,531` | `344,088` |
| `10` | `1` | `1,646` | `636,984` | `1,230,066` | `717,984` | `1,420,254` |
| **TOTAL** | — | **`2,322`** | **`881,604`** | **`1,574,397`** | **`993,060`** | **`1,819,746`** |

Total `mixed12` modes = `993,060 + 1,819,746 =` **`2,812,806`** — **exact match** to Dot's `2,812,806` modes (Dot's `2,659` rows = `2,322` support orbits + `337` split-mode sub-rows).

### 2B. Exact `mixed14` Census (`oc in {0, 4, 6, 8, 10, 12}`)

| Odd Base `oc` | `+2` Additions `k` | Base Eulerian Orbits | `mixed14` Orbits | Supports Neutral (`q=0`) | Supports Double (`3x`) | Modes Neutral (`q=0`) | Modes Double (`3x`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` | `7` | `1` | `21` | `8,829` | `0` | `9,477` | `0` |
| `4` | `5` | `1` | `108` | `86,346` | `0` | `104,814` | `0` |
| `6` | `4` | `9` | `649` | `275,238` | `230,121` | `338,256` | `309,906` |
| `8` | `3` | `47` | `3,150` | `1,283,445` | `2,116,368` | `1,628,505` | `2,745,252` |
| `10` | `2` | `468` | `10,934` | `4,232,412` | `8,805,510` | `5,195,016` | `10,968,534` |
| `12` | `1` | `5,769` | `34,556` | `12,297,258` | `30,529,224` | `15,862,716` | `40,007,196` |
| **TOTAL** | — | **`6,295`** | **`49,418`** | **`18,183,528`** | **`41,681,223`** | **`23,138,784`** | **`54,030,888`** |

*`M`-strata breakdown (maximum missing temporal slabs along an uncharged axis):*
- Neutral (`q = 0`): `M = 0: 0`, `M = 1: 3,408,561` (`18.7%`), `M = 2: 13,887,369` (`76.4%`), `M = 3: 887,598` (`4.9%`).
- Double (`q = 3, 5, 6`): `M = 0: 8,840,502` (`21.2%`), `M = 1: 16,705,278` (`40.1%`), `M = 2: 15,253,434` (`36.6%`), `M = 3: 882,009` (`2.1%`).
- Split-eligible theta/bridge orbits: `44,773 / 49,418` (`90.6%`); `maxLabel = 4`.

---

## 3. Exact Directed `E(mixed14, mixed14)` Bounds Across Direct Pressure Points (`V`/`C`)

| Point `(p, s, N_p)` | Source | Bound Variant | Neutral (`q=0`) | Double (`q=3,5,6`) | **Total `E(mixed14)`** |
|---|---|---|---:|---:|---:|
| `(1.42, 0.5545, 3500)` | `0745-direct` | $L^\infty$ `M^2` | `0.043209293390` | `0.095675144820` | `0.138884438210` |
| `(1.42, 0.5545, 3500)` | `0745-direct` | Forest-only `V^(p)` | `0.003760269310` | `0.007008303517` | `0.010768572826` |
| `(1.42, 0.5545, 3500)` | `0745-direct` | Forest + `splitModes` | `0.002846771764` | `0.005350302132` | `0.008197073895` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | $L^\infty$ `M^2` | `0.037277962234` | `0.082541836616` | `0.119819798849` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | Forest-only `V^(p)` | `0.003350592305` | `0.006250738934` | `0.009601331239` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | **Forest + `splitModes`** | **`0.002533756318`** | **`0.004762767717`** | **`0.007296524035`** |
| `(3/2, 1249/2000, 15715)` | `0815-direct` | $L^\infty$ `M^2` | `0.036727470123` | `0.081322922622` | `0.118050392744` |
| `(3/2, 1249/2000, 15715)` | `0815-direct` | Forest + `splitModes` | `0.002625226301` | `0.004937616185` | `0.007562842485` |
| `(31/20, 6663/10000, 43248)` | `0815-direct` | Forest + `splitModes` | `0.003061198267` | `0.005762315003` | `0.008823513269` |

*(Note: While `p = 3/2` slightly edges out `29/20` under coarse $L^\infty$ `M^2`, the projected-Haar variance `V^(p)` grows with `4p`, so `p = 29/20` wins decisively in both Neutral and Double under `Forest + splitModes`.)*

---

## 4. Full `D14` Self Term & Lower-Degree Crosses (`10^-12` Directed Ceilings, `V`/`C`)

### 4A. Full `D14` Self Term vs. Batch 15 `HG` `D14`

| Component | Neutral (`q=0`, mult 1) | Double (`q=3,5,6`, mult 3) | Total | Notes |
|---|---:|---:|---:|---|
| `E(pure14, pure14)` (Batch 22) | `0.000068734239` | `0.000041525357` | `0.000110259595` | Direct profile-orbit (`V`/`C`) |
| `E(mixed14, mixed14)` (Batch 26) | `0.002533756318` | `0.004762767717` | `0.007296524035` | Exact `HG(V^(29/20) + splitModes)` (`V`/`C`) |
| `C(pure14, mixed14)` (1-way PSD) | `0.000417319797` | `0.000444719721` | `0.000862039517` | Exact `isqrtCeil` PSD (`2*C = 0.001724079034`) |
| **FULL `E(D14, D14)`** | **`0.003437130149`** | **`0.005693732515`** | **`0.009130862664`** | **`pure14 + mixed14 + 2*C(p14, m14)`** |
| *Compare: Batch 15 `HG` `D14`* | *`0.100936414169`* | *`0.244642609754`* | *`0.345579023923`* | ***`37.85x` reduction** (`29.37x` N, `42.97x` D)* |

### 4B. `C(mixed14, D4..D12)` (One-Way Exact Sector PSD) & Full `D14` Lower Increment

| Cross (one-way) | Neutral (`q=0`) | Double (`q=3,5,6`) | Total | Upstream Even Self Cap |
|---|---:|---:|---:|---|
| `C(mixed14, D4)` | `0.001380304136` | `0` | `0.001380304136` | `E4_N = 0.000751942676` |
| `C(mixed14, D6)` | `0.000549369736` | `0.000466849043` | `0.001016218778` | `E6_N = 0.000119114496`, `E6_D = 0.000045760793` |
| `C(mixed14, D8)` | `0.000599741436` | `0.000307454438` | `0.000907195874` | `E8_N = 0.000141959109`, `E8_D = 0.000019847332` |
| `C(mixed14, D10)` | `0.000895630060` | `0.001120105720` | `0.002015735779` | `E10_pure + E10_mixed` (`N/D` split) |
| `C(mixed14, D12)` | `0.001665749139` | `0.001369757987` | `0.003035507125` | `E12_pure + E12_mixed` (`N/D` split) |
| **Sum `C(mixed14, D4..D12)` (1-way)** | — | — | **`0.008354961690`** | **`2*C = 0.016709923380`** |

Combining with Batch 22's `pure14` lower increment (`0.002172167543`):
- **Full `D14` lower-degree increment:** **`0.027902693991`** (`= 0.002172167543 + 0.007296524035 + 0.001724079034 + 0.016709923380`).

---

## 5. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

Using center-charge parity orthogonality:
- `D13` is purely odd-popcount (`S, T`), so `D13 × (D >= 15)_even = 0` identically;
- `D14` is purely even-popcount (`N, D`), so `D14 × (D >= 15)_odd = 0` identically.

Thus `C(D<=14, D>=15) <= C_PSD(D<=12, D>=15) + C_PSD(D13_S, (D>=15)_S) + C_PSD(D13_T, (D>=15)_T) + C_PSD(D14_N, (D>=15)_N) + C_PSD(D14_D, (D>=15)_D)` (`2*C = 0.337665437339`, saving `0.013714563344` over whole PSD `0.351380000683`).

| Piece | Value (`10^-12` ceiling) | Status |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `C` |
| `D12 mixed12` (Batch 5–8 08:15 assembly) | `0.003401670976` | `C` |
| `D12 pure12` (Batch 19 sharpened) | `0.003163439494` | `V`/`C` |
| **Subtotal `E(D <= 12)`** | **`0.020961746454`** | — |
| `D13` full lower increment (Batch 21, hybrid `D9`) | `0.046999744227` | `V`/`C` (`0.047075696133` cons `D9`) |
| **`D14` full lower increment (Batch 26)** | **`0.027902693991`** | **`V`/`C`** |
| **Subtotal `E(D <= 14)`** | **`0.095864184672`** | — |
| `D >= 15` (Dot `HG` tail, bit-for-bit replay) | `0.321986530483` | `V` replay / `C` upstream (`N=0.026155`, `D=0.073431`, `S=0.173191`, `T=0.049210`) |
| `2 * C(D <= 12, D >= 15)` (exact PSD) | `0.164309464287` | `V` arithmetic (`1-way = 0.082154732144`) |
| `2 * C(D13, (D >= 15)_odd)` (exact `S/T` PSD) | `0.113498207953` | `V` arithmetic (`1-way = 0.056749103977`: `S=0.046459`, `T=0.010291`) |
| `2 * C(D14, (D >= 15)_even)` (exact `N/D` PSD) | `0.059857765100` | `V` arithmetic (`1-way = 0.029928882550`: `N=0.009481`, `D=0.020447`) |
| **BATCH 26 ZERO-MISSING-PIECES TOTAL (hybrid `D9`)** | **`0.755516152493`** | **`51.63x` cap (`-0.341042666913` / `-31.10%` vs Batch 21; `-0.977866519767` / `-56.41%` vs Batch 15)** |
| **BATCH 26 ZERO-MISSING-PIECES TOTAL (conservative `D9`)** | **`0.755592104399`** | **`51.63x` cap** |

Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
