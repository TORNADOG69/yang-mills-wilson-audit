# Batch 21 — Exact Directed-Rounding `mixed13` Upper Bound, Full `D13` Assembly, and Updated Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` Directed-Rounding Arithmetic):**
  - Standalone script: [mixed13_directed_bound_batch21.js](file:///D:/yang-mills-wilson-audit/m153/mixed13_directed_bound_batch21.js) (`21.7s` on `D:\node.exe`, exit `0`, scale `Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final outputs rounded upward to `10^-12`; **zero floating-point arithmetic in any bound**).
  - **Exact exhaustive `mixed13` census on the $3^3$ torus:**
    - `10,607` symmetry orbits (`9,765` split-eligible theta/bridge orbits; `maxLabel = 4`; `odd[11]` base pool = `1,748,223` supports matching Dot's `orb11` identically).
    - `12,404,421` supports (`10,255,167` Single across `q in {1, 2, 4}` + `2,149,254` Triple `q = 7`).
    - `15,051,177` SU(2) intertwiner modes (`12,416,895` Single + `2,634,282` Triple).
  - **Bit-for-bit `10^30` replay of Dot's `E(D >= 14)` from `far-tail-independent-output.txt`:**
    - `676869294486087075614794613748 === 676869294486087075614794613748` (**EXACT MATCH**; `ceil12 = 0.676869294487`), decomposed by center parity into Even (`0.454468937963`), Single (`0.173190680227`), and Triple (`0.049209676298`).
  - **Headline `mixed13` Self Bound (`p = 29/20 = 1.45`, directly pressure-certified point `s = 2907/5000`, `N_p = 5861`):**
    - **`E(mixed13, mixed13) <= 0.012342118603`** (`Single`: `0.010503030755`, `Triple`: `0.001839087849`) using exact projected-Haar spanning-forest + exact SU(2) theta/bridge variance `V_a^(29/20)` (or `0.016605579814` forest-only without theta/bridge split; `0.181687462045` using coarse $L^\infty$ `M^2`).
    - **`53.46x` smaller** than Batch 15's coarse `HG` `D13 = 0.659854832896`.
  - **Headline Full `D13` Self Bound (`pure13 + mixed13 + 2*C(pure13, mixed13)`):**
    - **`E(D13, D13) <= 0.014614473253`** (`Single`: `0.012462558126`, `Triple`: `0.002151915127`) — **`45.15x` smaller** than Batch 15's `HG` `D13 = 0.659854832896` (`42.21x` in Single, `62.16x` in Triple).
  - **Headline Full `D13` Lower-Degree Increment (`pure13_inc + mixed13 + 2*C(p13, m13) + 2*C(m13, D3..D11)`):**
    - **`0.046999744227`** (hybrid `D9`), or **`0.047075696133`** (conservative whole `D9_S` PSD).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total:**
    - **`1.096558819405`** (`74.93x` Dot's cap `0.014634589613`, hybrid `D9`; `1.096634771311` conservative `D9`), saving **`-0.636823852855` (`-36.74%`)** relative to Batch 15 (`1.733382672259`) and **`-0.636089840331`** relative to Batch 18 (`1.732648659735`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified `08:15` hypercontractive point `(p = 29/20, s = 2907/5000, N_p = 5861)` from `HG-direct-grid.json` (with exact integer assertion `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 14`, Dot's `08:15` odd-degree self caps (`E3, E5, E7, E9, E11`) and `D<=11` / `mixed12` caps, Batch 17's `pure13` bounds, and Batch 19's sharpened `pure12` increment.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - While `mixed13` is now replaced by a clean, 100% sound bound `53.46x` tighter than Batch 15 `HG` `D13`, `E(mixed13) = 0.012342` and `2*C_PSD(mixed13, D3..D11) = 0.031166` are still ~`3.0x` Dot's cap (`0.014635`) on their own because the global hypercontractive factor `N_p * s^{-13} ≈ 6.62 × 10^6` is ~`10x–20x` looser than direct 3-slice profile + two-sided local smoothing (which reduced `mixed12` to `0.000577`).
  - Furthermore, `D >= 14` (`0.676869`) + `2*C(D<=13, D>=14)` (`0.351728`) still account for `93.8%` of the complete zero-missing-pieces total (`1.096559`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Proof Structure for `E(mixed13, mixed13)` (`V`/`C`)

For any odd-popcount center sector $q \in \{1, 2, 4, 7\}$, every spin-network basis function $\varphi_a \in \text{mixed13}_q$ has zero Wilson expectation ($\mathbb{E}_\mu[\varphi_a] = 0$ by $\mathbb{Z}_2^3$ center symmetry) and total doubled-spin degree $D_a = \sum_{e=0}^{80} n_e(a) = 13$.

1. **Global AM-GM + Symmetry:** For all $a, b \in \text{mixed13}_q$, $\lambda_a \lambda_b \le \frac{1}{2}(\lambda_a^2 + \lambda_b^2)$, where $\lambda_a = \prod_e r_{n_e}(1)$ is the exact kinetic eigenvalue. Summing over $a, b$:
   $$E(\text{mixed13}_q, \text{mixed13}_q) = \sum_{a, b \in \text{mixed13}_q} \lambda_a \lambda_b \langle \mu \varphi_a, \varphi_b \rangle_{\text{Haar}}^2 \le \sum_{a \in \text{mixed13}_q} \lambda_a^2 \sum_{b \in \text{mixed13}_q} \langle \mu \varphi_a, \varphi_b \rangle_{\text{Haar}}^2.$$
2. **Gauge-Tree Poisson Hypercontractivity:** Fix any spanning tree of $26$ links on the $27$-vertex $3^3$ torus ($55$ remaining chord links). For every $b \in \text{mixed13}_q$, its chord harmonic degree satisfies $\Gamma_b = \sum_{e \in \text{chords}} n_e(b) \le D_b = 13$, so $1 = s^{-13} s^{13} \le s^{-13} s^{\Gamma_b}$ for any $s \in (0, 1)$. By Parseval on the Haar-orthonormal spin-network basis and $L^p \to L^2$ contractivity of $P_{\sqrt{s}}$ whenever $s^{81} \le (p - 1)^{55}$ ($p \in (1, 2]$):
   $$\sum_{b \in \text{mixed13}_q} \langle \mu \varphi_a, \varphi_b \rangle_{\text{Haar}}^2 \le s^{-13} \| P_{\sqrt{s}}(\mu \varphi_a) \|_{L^2(\text{Haar})}^2 \le s^{-13} \| \mu \varphi_a \|_{L^p(\text{Haar})}^2 \le N_p s^{-13} \mathbb{E}_{\mu_p}[|\varphi_a|^2],$$
   using $\|\mu\|_{L^p}^2 \le N_p$ and $(\mathbb{E}_{\mu_p}[|\varphi_a|^p])^{2/p} \le \mathbb{E}_{\mu_p}[|\varphi_a|^2]$ for $p \le 2$.
3. **Exact Variance Bound $V_a^{(p)} \ge \mathbb{E}_{\mu_p}[|\varphi_a|^2]$:** Under the $p$-tilted Wilson law $\mu_p \propto \mu^p$ (coupling $\beta' = p$), every link belongs to $4$ plaquettes, so its conditional staple norm given any coplaquette-free exterior is at most $4p$. Thus Dot's audited projected-Haar spanning-forest bound (`highV`, with `capMoment(n, k)` evaluated at exact directed Bessel ratios $r_m(4p)$) and exact SU(2) theta/bridge variance identities (`splitModes`, with $r_2(4p)$) hold verbatim under $\mu_p$.

---

## 2. Exact `mixed13` Census on the $3^3$ Torus (`V`)

Every SU(2)-admissible spin network of total degree $13$ with $\max_e n_e \ge 2$ has an odd-labeled edge set $A = \{e : n_e \text{ odd}\}$ forming an Eulerian subgraph of odd size $\text{oc} \in \{3, 5, 7, 9, 11\}$ plus $k = (13 - \text{oc})/2$ multiset additions of $+2$ satisfying the SU(2) triangle inequality $2 n_e \le \sum_{e' \ni v} n_{e'}$ at every vertex $v$. All `10,607` orbits satisfy $\max_e n_e \le 4$.

| Odd Base `oc` | `+2` Additions `k` | Base Eulerian Orbits | `mixed13` Orbits | Supports Single (`3x`) | Supports Triple (`q=7`) | Modes Single (`3x`) | Modes Triple (`q=7`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `3` | `5` | `1` | `33` | `19,116` | `0` | `21,708` | `0` |
| `5` | `4` | `1` | `118` | `89,424` | `0` | `107,892` | `0` |
| `7` | `3` | `13` | `601` | `580,689` | `0` | `708,831` | `0` |
| `9` | `2` | `141` | `2,195` | `2,057,724` | `410,346` | `2,409,912` | `494,910` |
| `11` | `1` | `1,591` | `7,660` | `7,508,214` | `1,738,908` | `9,168,552` | `2,139,372` |
| **TOTAL** | — | **`1,747`** | **`10,607`** | **`10,255,167`** | **`2,149,254`** | **`12,416,895`** | **`2,634,282`** |

*`M`-strata breakdown (maximum missing temporal slabs along an uncharged axis):*
- Single (`q = 1, 2, 4`): `M = 0: 0`, `M = 1: 2,227,014` (`21.7%`), `M = 2: 7,429,077` (`72.4%`), `M = 3: 599,076` (`5.8%`).
- Triple (`q = 7`): `M = 0: 2,149,254` (`100%`).
- Split-eligible theta/bridge orbits: `9,765 / 10,607` (`92.1%`).

---

## 3. Exact Directed `E(mixed13, mixed13)` Bounds Across Direct Pressure Points (`V`/`C`)

| Point `(p, s, N_p)` | Source | Bound Variant | Single (`q=1,2,4`) | Triple (`q=7`) | **Total `E(mixed13)`** |
|---|---|---|---:|---:|---:|
| `(1.42, 0.5545, 3500)` | `0745-direct` | $L^\infty$ `M^2` | `0.168091419737` | `0.032760728759` | `0.200852148495` |
| `(1.42, 0.5545, 3500)` | `0745-direct` | Forest-only `V^(p)` | `0.015257819371` | `0.002551116806` | `0.017808936176` |
| `(1.42, 0.5545, 3500)` | `0745-direct` | Forest + `splitModes` | `0.011284725550` | `0.001975893426` | `0.013260618975` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | $L^\infty$ `M^2` | `0.152052659991` | `0.029634802055` | `0.181687462045` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | Forest-only `V^(p)` | `0.014224280045` | `0.002381299769` | `0.016605579814` |
| **`(29/20, 2907/5000, 5861)`** | **`0815-direct`** | **Forest + `splitModes`** | **`0.010503030755`** | **`0.001839087849`** | **`0.012342118603`** |
| `(3/2, 1249/2000, 15715)` | `0815-direct` | Forest + `splitModes` | `0.011640440119` | `0.002039056563` | `0.013679496682` |

*(For reference, a clean-room 3-way Hölder 1-slice marginal profile bound `margCross` without `splitModes` gave `0.107285090059`, so `HG(V^(29/20) + splitModes)` beats `margCross` by `8.69x` and runs in `21.7s` with zero floats.)*

---

## 4. Full `D13` Self Term & Lower-Degree Crosses (`10^-12` Directed Ceilings, `V`/`C`)

### 4A. Full `D13` Self Term vs. Batch 15 `HG` `D13`

| Component | Single (`q=1,2,4`) | Triple (`q=7`) | Total | Notes |
|---|---:|---:|---:|---|
| `E(pure13, pure13)` (Batch 17) | `0.000083750556` | `0.000012279079` | `0.000096029634` | Direct profile-orbit (`V`/`C`) |
| `E(mixed13, mixed13)` (Batch 21) | `0.010503030755` | `0.001839087849` | `0.012342118603` | Exact `HG(V^(29/20) + splitModes)` (`V`/`C`) |
| `C(pure13, mixed13)` (1-way PSD) | `0.000937888408` | `0.000150274100` | `0.001088162508` | Exact `isqrtCeil` PSD (`2*C = 0.002176325015`) |
| **FULL `E(D13, D13)`** | **`0.012462558126`** | **`0.002151915127`** | **`0.014614473253`** | **`pure13 + mixed13 + 2*C(p13, m13)`** |
| *Compare: Batch 15 `HG` `D13`* | *`0.526094992250`* | *`0.133759840647`* | *`0.659854832896`* | ***`45.15x` reduction** (`42.21x` S, `62.16x` T)* |

### 4B. `C(mixed13, D3..D11)` (One-Way Exact Sector PSD) & Full `D13` Lower Increment

| Cross (one-way) | Single (`q=1,2,4`) | Triple (`q=7`) | Total | Upstream Odd Self Cap |
|---|---:|---:|---:|---|
| `C(mixed13, D3)` | `0.007391394181` | `0` | `0.007391394181` | `E3_S = 0.005201613630` |
| `C(mixed13, D5)` | `0.001626560490` | `0` | `0.001626560490` | `E5_S = 0.000251898627` |
| `C(mixed13, D7)` | `0.002022967014` | `0` | `0.002022967014` | `E7_S = 0.000389639490` |
| `C(mixed13, D9)` | `0.001837939121` | `0.000342719010` | `0.002180658130` | `E9_S = 0.000321623376`, `E9_T = 0.000063866617` |
| `C(mixed13, D11)` | `0.002176326919` | `0.000184853781` | `0.002361180699` | `E11_pure + E11_mixed` (`S/T` split) |
| **Sum `C(mixed13, D3..D11)` (1-way)** | — | — | **`0.015582760513`** | **`2*C = 0.031165521025`** |

Combining with Batch 17's `pure13` lower increment (`0.001315779585` hybrid `D9` / `0.001391731491` conservative `D9`):
- **Full `D13` lower-degree increment (hybrid `D9`):** **`0.046999744227`**
- **Full `D13` lower-degree increment (conservative `D9`):** **`0.047075696133`**

---

## 5. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

Using center-charge parity orthogonality (`D13` is purely odd-popcount, so `D13 × (D>=14)_even = 0` identically!), we bound `C(D<=13, D>=14) <= C_PSD(D<=12, D>=14) + C_PSD(D13_S, (D>=14)_S) + C_PSD(D13_T, (D>=14)_T)` (`2*C = 0.351728034238`, saving `0.077229055686` over whole PSD `0.428957089924`).

| Piece | Value (`10^-12` ceiling) | Status |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `C` |
| `D12 mixed12` (Batch 5–8 08:15 assembly) | `0.003401670976` | `C` |
| `D12 pure12` (Batch 19 sharpened) | `0.003163439494` | `V`/`C` |
| **Subtotal `E(D <= 12)`** | **`0.020961746454`** | Down `-0.000282383982` from Batch 15 |
| **`D13` full lower increment (`pure13 + mixed13` + crosses)** | **`0.046999744227`** | **`V`/`C`** (`0.047075696133` cons `D9`) |
| **Subtotal `E(D <= 13)`** | **`0.067961490681`** | — |
| `D >= 14` (Dot `HG` tail, bit-for-bit replay) | `0.676869294487` | `V` replay / `C` upstream (`E_even=0.454469`, `E_S=0.173191`, `E_T=0.049210`) |
| `2 * C(D <= 12, D >= 14)` (exact PSD) | `0.238229826289` | `V` arithmetic (`1-way = 0.119114913145`) |
| `2 * C(D13, (D >= 14)_odd)` (exact `S/T` PSD) | `0.113498207949` | `V` arithmetic (`1-way = 0.056749103975`: `S=0.046459`, `T=0.010291`) |
| **BATCH 21 ZERO-MISSING-PIECES TOTAL (hybrid `D9`)** | **`1.096558819405`** | **`74.93x` cap (`-0.636823852855` / `-36.74%` vs Batch 15 `1.733382672259`)** |
| **BATCH 21 ZERO-MISSING-PIECES TOTAL (conservative `D9`)** | **`1.096634771311`** | **`74.93x` cap** |

Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
