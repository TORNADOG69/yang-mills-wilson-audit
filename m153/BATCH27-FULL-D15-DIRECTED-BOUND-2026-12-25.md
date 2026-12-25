# Batch 27 — Exact Directed-Rounding Full `D15` (`pure15` + `mixed15`) Upper Bound and Updated Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` Directed-Rounding Arithmetic):**
  - Standalone script: [d15_directed_bound_batch27.js](file:///D:/yang-mills-wilson-audit/m153/d15_directed_bound_batch27.js) (`318.3s` on `D:\node.exe --max-old-space-size=8192`, exit `0`, scale `Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final outputs rounded upward to `10^-12`; **zero floating-point arithmetic in any bound**).
  - **Clean-room sanity checks (`V`):**
    - Simple loop pool `L[3..11]`: `3:27, 4:81, 5:324, 6:972, 7:4,536, 8:18,387, 9:65,088, 10:228,744, 11:780,192`.
    - `odd[11]` Eulerian base pool: **`1,748,223`** supports (`1,591` symmetry orbits) — **exact match**.
    - `odd[13]` Eulerian base pool via exact `e0`-incidence orbit extraction: **`20,092`** base orbits (`simple13 = 4,658 S + 1,858 T`, `nonsimple13 = 10,707 S + 2,869 T`), **`24,481,521`** total supports (`3 × (1,972,512 + 4,252,554) = 18,675,198` Single + `2,349,000 + 3,457,323 = 5,806,323` Triple) — **exact match** with Batch 17 `pure13`.
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)` from `far-tail-independent-output.txt`:
      `143982203939565372038128425182 === 143982203939565372038128425182` (**EXACT MATCH**; `ceil12 = 0.143982203940`), decomposed by center sector into Neutral (`0.026154713082`), Double (`0.073431460878`), Single (`0.033613714713`), and Triple (`0.010782315268`).
  - **Exact exhaustive `D15` census on the $3^3$ torus (`q in {1, 2, 4}` Single `3x`, `q = 7` Triple `1x`):**
    - **`mixed15`** (`oc in {3, 5, 7, 9, 11, 13}`): **`222,994`** symmetry orbits (`197,572` split-eligible theta/bridge orbits = `88.6%`; `maxLabel = 5`), **`278,878,275`** supports (`219,209,760` Single + `59,668,515` Triple), **`385,390,656`** SU(2) intertwiner modes (`301,558,302` Single + `83,832,354` Triple).
    - **`pure15`** (`oc = 15`, `simple15` + `nonsimple15` across all `16` Eulerian partitions of `15` into parts $\ge 3$): **`239,209`** symmetry orbits (`55,487` simple + `183,722` nonsimple), **`302,986,008`** supports (`228,807,126` Single + `74,178,882` Triple), **`557,138,493`** SU(2) intertwiner modes (`418,790,709` Single + `138,347,784` Triple).
    - **FULL `D15 = pure15 ⊔ mixed15`:** **`462,203`** symmetry orbits, **`581,864,283`** supports, **`942,529,149`** SU(2) intertwiner modes.
  - **Headline Unified `E(D15, D15)` Self Bound (`p = 3/2` wins both Single and Triple over `29/20` and `31/20`; directly pressure-certified point `s = 1249/2000`, `N_p = 15715`):**
    - **`E(D15, D15) <= 0.015768152452`** (`Single`: `0.012440168546`, `Triple`: `0.003327983907`), bounding `pure15` (`0.011795262751`: `simple15 = 0.000348626381`, `nonsimple15 = 0.011446636371`) and `mixed15` (`0.003972889701` with `splitModes`, vs `0.005128117292` forest-only) inside **one linear `HG(V^(3/2))` sum with zero `2*sqrt(pure15 * mixed15)` cross penalty**.
    - **`10.76x` smaller** than Batch 15's coarse `HG` `D15 = 0.169621096159` (`10.66x` in Single, `11.11x` in Triple; `mixed15` alone is `42.69x` smaller than coarse `HG` `D15`).
  - **Headline Full `D15` Lower-Degree Increment (`self + 2*C(D15, D3..D13)`):**
    - **`0.080212133150`** (`self = 0.015768152452`, `2*C(D15, D3..D13) = 0.064443980698`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total (breaks below `0.60`):**
    - **`0.593238121455`** (`40.54x` Dot's cap `0.014634589613`, hybrid `D9`; `0.593314073361` conservative `D9`), saving **`-0.162278031039` (`-21.48%`)** relative to Batch 26 (`0.755516152493`) and **`-1.140144550805` (`-65.78%`)** relative to Batch 15 (`1.733382672259`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified `08:15` hypercontractive points (`29/20`, `3/2`, `31/20`) from `HG-direct-grid.json` (with exact integer assertion `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 16`, Dot's `08:15` odd-degree self caps (`E3_S, E5_S, E7_S, E9_S/T, E11_S/T`), Batch 19's sharpened `pure12`, Batch 21's full `D13`, and Batch 26's full `D14`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `pure15_nonsimple` (`0.011447`) accounts for `72.6%` of `E(D15, D15) = 0.015768` because `pure15` is bounded here via `HG(V^(3/2))` rather than direct transfer-matrix profile-orbit framing. Upgrading `pure15` to direct profile-orbit framing would reduce `E(D15, D15)` and `D15_INC` further, though `E(D >= 16) = 0.143982` + `2*C(D <= 15, D >= 16) = 0.273180` = `0.417162` (`70.3%` of the total) remains the dominant remainder.
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Unified `D15` Proof Structure & Exact `e0`-Incidence Orbit Extraction (`V`/`C`)

1. **Unified Linear `HG(V^(p))` Bound Across `pure15 ⊔ mixed15`:** Every basis function $\varphi_a \in D_{15, q}$ ($q \in \{1, 2, 4, 7\}$, odd popcount) has $\mathbb{E}_\mu[\varphi_a] = 0$ identically by $\mathbb{Z}_2^3$ center symmetry and total doubled-spin degree $D_a = 15$. Applying AM-GM, Parseval, and Gauge-Tree Poisson Hypercontractivity ($s^{81} \le (p-1)^{55}$, $N_p \ge \|\mu\|_p^2$) simultaneously to the entire sector set $S = D_{15, q} = \text{pure15}_q \sqcup \text{mixed15}_q$ yields a single linear sum:
   $$E(D_{15, q}, D_{15, q}) \le N_p s^{-15} \left(\sum_{a \in \text{pure15}_q} \lambda_a^2 V_a^{(p)} + \sum_{a \in \text{mixed15}_q} \lambda_a^2 V_a^{(p)}\right),$$
   with **no** $2\sqrt{E(\text{pure15}) E(\text{mixed15})}$ cross penalty.
2. **Exact `e0`-Incidence Orbit Extraction for `pure15` (and `odd[13]`):** For any symmetry group $G$ acting transitively on an edge orbit $E_0 \subset E$ ($G = \text{ts}$ of order `1,296`, $|E_0| = 81$ for $q = 7$; $G = \text{ts}_1$ of order `432`, $|E_0| = 27$ x-edges for $q = 1$), every support $m$ contains at least one edge in $E_0$ ($|m \cap E_0| = 15$ for $q = 7$; $|m \cap E_0| = n_x(m) \ge 3$ for $q = 1$ since $q_x = 1$ requires at least one x-edge in each of the 3 x-slabs). Thus every $G$-orbit $O$ intersects $\mathcal{X}_0 = \{m : e_0 \in m\}$ and satisfies the exact double-counting identity
   $$|O| = \frac{|E_0|}{|m \cap E_0|} \cdot |O \cap \mathcal{X}_0|,$$
   where $O \cap \mathcal{X}_0$ is generated strictly by the $16 \cdot |m \cap E_0|$ group elements with $g^{-1}(e_0) \in m \cap E_0$. Divisibility is asserted on every orbit, and the identical routine reproduces Batch 17's `odd[13]` census (`20,092` orbits, `24,481,521` supports) bit-for-bit.

---

## 2. Exact Exhaustive `D15` Census on the $3^3$ Torus (`V`)

### 2A. `mixed15` Census (`oc in {3, 5, 7, 9, 11, 13}`)

| Odd Base `oc` | `+2` Additions `k` | Base Eulerian Orbits | `mixed15` Orbits | Supports Single (`3x`) | Supports Triple (`1x`) | Modes Single (`3x`) | Modes Triple (`1x`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `3` | `6` | `1` | `185` | `118,206` | `0` | `148,014` | `0` |
| `5` | `5` | `1` | `547` | `506,736` | `0` | `652,212` | `0` |
| `7` | `4` | `13` | `3,048` | `3,358,989` | `0` | `4,372,947` | `0` |
| `9` | `3` | `141` | `14,870` | `14,528,970` | `2,828,061` | `19,421,910` | `3,833,352` |
| `11` | `2` | `1,591` | `54,061` | `53,848,395` | `13,398,696` | `71,517,087` | `17,933,724` |
| `13` | `1` | `20,092` | `150,283` | `146,848,464` | `43,441,758` | `205,446,132` | `62,065,278` |
| **TOTAL `mixed15`** | — | **`21,839`** | **`222,994`** | **`219,209,760`** | **`59,668,515`** | **`301,558,302`** | **`83,832,354`** |

*Split-eligible theta/bridge orbits:* `197,572 / 222,994` (`88.6%`); `maxLabel = 5`.
*`M`-strata (`mixed15`):* Single `M = 0..3`: `[7,650,288, 99,679,896, 106,961,553, 4,918,023]`; Triple: `[59,668,515, 0, 0, 0]`.

### 2B. `pure15` & Combined `D15` Census

| Family | Orbits (`S`) | Orbits (`T`) | Total Orbits | Supports Single (`3x`) | Supports Triple (`1x`) | Modes Single (`3x`) | Modes Triple (`1x`) | Total Modes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `pure15_simple` (`[15]`) | `40,508` | `14,979` | `55,487` | `52,114,104` | `19,299,168` | `52,114,104` | `19,299,168` | `71,413,272` |
| `pure15_nonsimple` (16 parts) | `140,416` | `43,306` | `183,722` | `176,693,022` | `54,879,714` | `366,676,605` | `119,048,616` | `485,725,221` |
| **TOTAL `pure15`** | **`180,924`** | **`58,285`** | **`239,209`** | **`228,807,126`** | **`74,178,882`** | **`418,790,709`** | **`138,347,784`** | **`557,138,493`** |
| **TOTAL `mixed15`** | — | — | **`222,994`** | **`219,209,760`** | **`59,668,515`** | **`301,558,302`** | **`83,832,354`** | **`385,390,656`** |
| **FULL `D15`** | — | — | **`462,203`** | **`448,016,886`** | **`133,847,397`** | **`720,349,011`** | **`222,180,138`** | **`942,529,149`** |

---

## 3. Exact Directed `HG(V^(p))` Bounds for `pure15`, `mixed15`, and Unified `D15` (`V`/`C`)

| Point `(p, s, N_p)` (`0815-direct`) | Component | Single (`q=1,2,4`) | Triple (`q=7`) | **Total** |
|---|---|---:|---:|---:|
| `(29/20, 2907/5000, 5861)` | $L^\infty$ `M^2` `D15` | `0.155285450015` | `0.045162475124` | `0.200447925138` |
| `(29/20, 2907/5000, 5861)` | `pure15` (`simple + ns`) | `0.009571406789` | `0.002689052397` | `0.012260459185` |
| `(29/20, 2907/5000, 5861)` | `mixed15` (`Forest + split`) | `0.003333440037` | `0.000764701636` | `0.004098141672` |
| `(29/20, 2907/5000, 5861)` | **Unified `D15`** | `0.012904846826` | `0.003453754032` | `0.016358600857` |
| **`(3/2, 1249/2000, 15715)`** | $L^\infty$ `M^2` `D15` | `0.142433517555` | `0.041424680759` | `0.183858198313` |
| **`(3/2, 1249/2000, 15715)`** | `pure15_simple` | `0.000254467572` | `0.000094158809` | `0.000348626381` |
| **`(3/2, 1249/2000, 15715)`** | `pure15_nonsimple` | `0.008953298104` | `0.002493338267` | `0.011446636371` |
| **`(3/2, 1249/2000, 15715)`** | `pure15` total | `0.009207765676` | `0.002587497076` | `0.011795262751` |
| **`(3/2, 1249/2000, 15715)`** | `mixed15` (Forest-only) | `0.004172559947` | `0.000955557345` | `0.005128117292` |
| **`(3/2, 1249/2000, 15715)`** | `mixed15` (`Forest + split`) | `0.003232402871` | `0.000740486831` | `0.003972889701` |
| **`(3/2, 1249/2000, 15715)`** | **UNIFIED `E(D15, D15)`** | **`0.012440168546`** | **`0.003327983907`** | **`0.015768152452`** |
| `(31/20, 6663/10000, 43248)` | **Unified `D15`** | `0.013592808303` | `0.003635573537` | `0.017228381840` |
| *Compare: Batch 15 `HG` `D15`* | *Coarse `HG` `D15`* | *`0.132649166586`* | *`0.036971929574`* | *`0.169621096159`* |

*(Reduction vs. Batch 15 coarse `HG` `D15`: **`10.76x`** overall — **`10.66x`** in Single, **`11.11x`** in Triple. Note that at degree 15, the steeper $s^{-15}$ factor shifts the optimal direct pressure point from `p = 29/20` (which won at `D13` and `D14`) to `p = 3/2`.)*

---

## 4. `C(D15, D3..D13)` (One-Way Exact Sector PSD) & Full `D15` Lower Increment (`V`/`C`)

| Cross (one-way) | Single (`q=1,2,4`) | Triple (`q=7`) | Total | Upstream Odd Self Cap |
|---|---:|---:|---:|---|
| `C(D15, D3)` | `0.008044187359` | `0` | `0.008044187359` | `E3_S = 0.005201613630` |
| `C(D15, D5)` | `0.001770215065` | `0` | `0.001770215065` | `E5_S = 0.000251898627` |
| `C(D15, D7)` | `0.002201631423` | `0` | `0.002201631423` | `E7_S = 0.000389639490` |
| `C(D15, D9)` | `0.002000262235` | `0.000461028279` | `0.002461290513` | `E9_S = 0.000321623376`, `E9_T = 0.000063866617` |
| `C(D15, D11)` | `0.002368535768` | `0.000248666745` | `0.002617202512` | `E11_pure + E11_mixed` (`S/T` split) |
| `C(D15, D13)` | `0.012451358304` | `0.002676105176` | `0.015127463479` | `D13_S = 0.012462558126`, `D13_T = 0.002151915127` |
| **Sum `C(D15, D3..D13)` (1-way)** | — | — | **`0.032221990349`** | **`2*C = 0.064443980698`** |

- **Full `D15` lower-degree increment (`D15_self + 2*C(D15, D3..D13)`):** **`0.080212133150`**.

---

## 5. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

Using center-charge parity orthogonality (`D13` and `D15` only cross `(D >= 16)_odd = S + T`; `D14` only crosses `(D >= 16)_even = N + D`), the parity-split cross `2*C(D <= 15, D >= 16) = 0.273179599694` saves `0.045265725607` over whole PSD (`0.318445325301`).

| Piece | Value (`10^-12` ceiling) | Status |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `C` |
| `D12 mixed12` (Batch 5–8 08:15 assembly) | `0.003401670976` | `C` |
| `D12 pure12` (Batch 19 sharpened) | `0.003163439494` | `V`/`C` |
| **Subtotal `E(D <= 12)`** | **`0.020961746454`** | — |
| `D13` full lower increment (Batch 21, hybrid `D9`) | `0.046999744227` | `V`/`C` (`0.047075696133` cons `D9`) |
| `D14` full lower increment (Batch 26) | `0.027902693991` | `V`/`C` |
| **`D15` full lower increment (Batch 27)** | **`0.080212133150`** | **`V`/`C`** |
| **Subtotal `E(D <= 15)`** | **`0.176076317822`** | — |
| `D >= 16` (Dot `HG` tail, bit-for-bit replay) | `0.143982203940` | `V` replay / `C` upstream (`N=0.026155`, `D=0.073431`, `S=0.033614`, `T=0.010782`) |
| `2 * C(D <= 12, D >= 16)` (exact PSD) | `0.109874809724` | `V` arithmetic (`1-way = 0.054937404862`) |
| `2 * C(D13, (D >= 16)_odd)` (exact `S/T` PSD) | `0.050568543466` | `V` arithmetic (`1-way = 0.025284271733`: `S=0.020467`, `T=0.004817`) |
| `2 * C(D14, (D >= 16)_even)` (exact `N/D` PSD) | `0.059857765102` | `V` arithmetic (`1-way = 0.029928882551`: `N=0.009481`, `D=0.020447`) |
| `2 * C(D15, (D >= 16)_odd)` (exact `S/T` PSD) | `0.052878481406` | `V` arithmetic (`1-way = 0.026439240703`: `S=0.020449`, `T=0.005990`) |
| **BATCH 27 ZERO-MISSING-PIECES TOTAL (hybrid `D9`)** | **`0.593238121455`** | **`40.54x` cap (`-0.162278031039` / `-21.48%` vs Batch 26; `-1.140144550805` / `-65.78%` vs Batch 15)** |
| **BATCH 27 ZERO-MISSING-PIECES TOTAL (conservative `D9`)** | **`0.593314073361`** | **`40.54x` cap** |

Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
