# Batch 54 — Direct 12-Thread Pure-`BigInt` Full `D17` Upper Bound + 6-Block `D<=17 × D>=18` Gauge-Tree HC Cross & Sub-`0.15` (`10.00x` Cap) Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-26)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure-`BigInt` / Pure-`Fraction` Directed-Rounding Arithmetic, Zero Floats in Any Bound):**
  - Clean-room 12-thread `D17` script: [d17_directed_bound_batch54.js](file:///D:/yang-mills-wilson-audit/m153/d17_directed_bound_batch54.js) (`2,268.1s` = `37m 48s` on `D:\node.exe --max-old-space-size=16384` with `12` worker threads, exit `0`, scale `Q = 10^30`, upward ceilings `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final ceilings in `10^-12`; **zero floating-point arithmetic in any bound**).
  - Exact Q30 JSON artifact: [d17_batch54_q30.json](file:///D:/yang-mills-wilson-audit/m153/d17_batch54_q30.json).
  - Clean-room pure-`Fraction` 6-block HC cross & ledger script: [d17_ledger_update_batch54.py](file:///D:/yang-mills-wilson-audit/m153/d17_ledger_update_batch54.py) (`25s`, exit `0`, `fractions.Fraction` + integer `ceil_isqrt`, scale `S = 10^30`, zero floats).
  - **Built-in clean-room sanity & upstream regression assertions (`V`):**
    - Simple loop pool `L[3..11]`: `3:27, 4:81, 5:324, 6:972, 7:4,536, 8:18,387, 9:65,088, 10:228,744, 11:780,192` — **exact match**.
    - `odd[11]`: `1,591` base orbits / `1,748,223` supports — **exact match**.
    - `odd[13]` via `e0`-incidence: `20,092` base orbits (`s13 = 4,658 S + 1,858 T`, `ns13 = 10,707 S + 2,869 T`), `24,481,521` supports — **exact match** with Batch 17 & Batch 27.
    - `odd[15]` via `e0`-incidence: `239,209` base orbits (`s15 = 40,508 S + 14,979 T`, `ns15 = 140,416 S + 43,306 T`), `302,986,008` supports — **exact match** with Batch 27.
    - Same-support `ksList` dominance pruning verified bit-for-bit against unpruned `evalVgen` on the first 200 orbits (`PASS`).
    - Exact integer HC guard $s^{81} \le (p - 1)^{55}$ verified for all 9 certified direct-pressure grid points (`3/2, 31/20, 39/25, 157/100, 159/100, 8/5, 33/20, 17/10, 7/4`).
    - Bit-for-bit `S = 10^30` replay of Dot's `E(D>=16) = 143982203939565372038128425182`, Dot's `E(D>=17) = 64324460758672838349349286317`, Batch 50's `E(D>=17) = 0.063026420681`, `E(D>=18) = 0.027278928685`, and Batch 50's full ledger (`0.168332438062` old `D<=11` / `0.165250574257` additive `f6c57a3`) (`PASS`).
  - **Exact Exhaustive `D17` Census on the $3^3$ Torus (`q in {1, 2, 4}` Single `3x`, `q = 7` Triple `1x`; exact $m_a = 0$ by $\mathbb{Z}_2^3$ center symmetry):**
    - **`mixed17`** (`oc in {3, 5, 7, 9, 11, 13, 15}`): **`4,210,077`** symmetry orbits (`3,440,670` split-eligible theta/bridge orbits = `81.7%`; `maxLabel = 5`), **`5,386,910,589`** supports (`4,137,355,260` Single + `1,249,555,329` Triple), **`8,810,447,841`** SU(2) intertwiner modes (`6,730,252,416` Single + `2,080,195,425` Triple).
    - **`pure17`** (`oc = 17`, `simple17` + `nonsimple17` across all `24` Eulerian partitions of `17` into $\ge 2$ parts $\ge 3$, with `[5, 12]`, `[4, 13]`, `[3, 14]` streamed via `dfs12`/`dfs13`/`dfs14` across exact group-invariant `(nx, ny, nz)` strata): **`2,531,420`** symmetry orbits (`368,995` simple + `2,162,425` nonsimple), **`3,252,451,077`** supports (`2,444,978,034` Single + `807,473,043` Triple), **`7,796,874,348`** SU(2) intertwiner modes (`5,840,600,256` Single + `1,956,274,092` Triple).
    - **FULL `D17 = pure17 ⊔ mixed17`:** **`6,741,497`** symmetry orbits, **`8,639,361,666`** (`8.64B`) supports, **`16,607,322,189`** (`16.61B`) SU(2) intertwiner modes.
  - **Headline Unified `E(D17, D17)` Self Bound (`p = 31/20 = 1.55`, `N_p = 43,247` wins BOTH Single and Triple across all 9 certified points):**
    - **`E(D17, D17) <= 0.003224973959`** (`Single`: `0.002501697984`, `Triple`: `0.000723275976`), bounding `pure17` (`0.002130623565`) and `mixed17` (`0.001094350395`) inside **one linear `HG(V^(31/20))` sum with zero `2*sqrt(pure17 * mixed17)` cross penalty**.
    - **`11.08x` smaller** than `D17` inside Batch 50's tail (`0.035747491997`).
  - **Headline Full `D17` Lower-Degree Increment (`self + 2*C_PSD(D17, D3..D15)`):**
    - **`D17_INC = 0.030681334675`** (`self = 0.003224973959`, `2*C_PSD(D17, D3..D15) = 0.027456360716`).
  - **Headline 6-Block Direct Gauge-Tree HC Cross `2*C(D<=17, D>=18)`:**
    - **`2*C(D<=17, D>=18) <= 0.016827124436`** (down **`-0.013016927132` / `-43.62%`** vs Batch 50's `2*C(D<=16, D>=17) = 0.029844051567`!), while `E(D>=17) -> E(D>=18)` drops **`-0.035747491997`** (`0.063026420681 -> 0.027278928685`).
    - New Block 6 `C(D17, (D>=19)_odd)` is only **`0.000504520974`** (`2*C = 0.001009041948`) using exact `W_S^(p), W_T^(p)` direct Gauge-Tree HC cross + `N_p`-free `pure17` HC.
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger — BREAKS BELOW `0.15` (`10.00x` Updated Cap!):**
    - **Old `D<=11 = 0.014396635984` (apples-to-apples vs Batch 50 `0.168332438062`):**
      - **Hybrid `D9`:** **`0.150249353609`** (`10.27x` orig cap `0.014634589613` | `10.21x` upd cap `0.014712799328`; saving **`-0.018083084454` / `-10.74%`**).
      - **Conservative `D9`:** **`0.150464949754`** (`10.28x` orig cap | `10.23x` upd cap).
    - **Strictly additive with Dot `f6c57a3` `D<=11 = 0.011314772179` (vs Batch 50 `0.165250574257`):**
      - **Hybrid `D9`:** **`0.147167489804`** (**`10.06x` orig cap | `10.00x` upd cap**; saving **`-0.018083084454` / `-10.94%`**).
      - **Conservative `D9`:** **`0.147383085949`** (`10.07x` orig cap | `10.02x` upd cap).
    - **Strictly additive with Dot `aaed640` `D<=11 = 0.011391367138`:**
      - **Hybrid `D9`:** **`0.147244084763`** (`10.06x` orig cap) / **Conservative `D9`:** **`0.147459680908`** (`10.08x` orig cap).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Batch 50's 15-node direct + `1/p`-hull certified pressure grid, Dot's `far-tail-independent-output.txt`, Dot's `D <= 11` ledgers (strictly untouched), and Batch 19/34/37/39/41/43/45/47/50 Q30 JSONs.
- **`N` (Honest Structural Limitation / Next Highest-Leverage Target):**
  - `pure17` (`0.002131`) accounts for `66.1%` of `E(D17, D17)` and drives `D17_INC = 0.030681` via lower-degree PSD crosses (`2*C_PSD(D17, D3..D15) = 0.027456`). Applying Batch 47-style direct profile-orbit sharpening to `pure17` (which cut `pure16` by `26.5x` and `D16_INC` from `0.0395` to `0.0183`) is immediately poised to cut `D17_INC` by `~0.015`, driving the full ledger into the **`~0.130–0.132`** (`< 9x` cap) regime.
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Exhaustive `D17` Census on the $3^3$ Torus (`V`)

### 1A. `mixed17` Census (`oc in {3, 5, 7, 9, 11, 13, 15}`)

| Odd Base `oc` | `+2` Additions `k` | Base Eulerian Orbits | `mixed17` Orbits | Supports Single (`3x`) | Supports Triple (`1x`) | Modes Single (`3x`) | Modes Triple (`1x`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `3` | `7` | `1` | `766` | `663,147` | `0` | `862,083` | `0` |
| `5` | `6` | `1` | `2,886` | `2,980,800` | `0` | `4,143,312` | `0` |
| `7` | `5` | `13` | `17,107` | `20,202,858` | `0` | `28,672,704` | `0` |
| `9` | `4` | `141` | `89,853` | `91,856,106` | `17,848,755` | `134,132,436` | `26,215,083` |
| `11` | `3` | `1,591` | `384,324` | `387,989,595` | `96,764,868` | `584,348,013` | `145,987,596` |
| `13` | `2` | `20,092` | `1,193,832` | `1,175,002,200` | `351,985,986` | `1,790,713,980` | `550,728,882` |
| `15` | `1` | `239,209` | `2,521,309` | `2,458,660,554` | `782,955,720` | `4,187,379,888` | `1,357,263,864` |
| **TOTAL `mixed17`** | — | **`261,048`** | **`4,210,077`** | **`4,137,355,260`** | **`1,249,555,329`** | **`6,730,252,416`** | **`2,080,195,425`** |

*Split-eligible theta/bridge orbits:* `3,440,670 / 4,210,077` (`81.7%`); `maxLabel = 5`.
*`M`-strata (`mixed17`):* Single `M = 0..3`: `[488,522,097, 2,392,765,920, 1,220,634,603, 35,432,640]`; Triple: `[1,249,555,329, 0, 0, 0]`.

### 1B. `pure17` & Combined `D17` Census

| Family | Orbits (`S`) | Orbits (`T`) | Total Orbits | Supports Single (`3x`) | Supports Triple (`1x`) | Modes Single (`3x`) | Modes Triple (`1x`) | Total Modes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `pure17_simple` (`[17]`) | `272,202` | `96,793` | `368,995` | `351,977,400` | `125,075,016` | `351,977,400` | `125,075,016` | `477,052,416` |
| `pure17_nonsimple` (24 parts) | `1,631,388` | `531,037` | `2,162,425` | `2,093,000,634` | `682,398,027` | `5,488,622,856` | `1,831,199,076` | `7,319,821,932` |
| **TOTAL `pure17`** | **`1,903,590`** | **`627,830`** | **`2,531,420`** | **`2,444,978,034`** | **`807,473,043`** | **`5,840,600,256`** | **`1,956,274,092`** | **`7,796,874,348`** |
| **TOTAL `mixed17`** | — | — | **`4,210,077`** | **`4,137,355,260`** | **`1,249,555,329`** | **`6,730,252,416`** | **`2,080,195,425`** | **`8,810,447,841`** |
| **FULL `D17`** | — | — | **`6,741,497`** | **`6,582,333,294`** | **`2,057,028,372`** | **`12,570,852,672`** | **`4,036,469,517`** | **`16,607,322,189`** |

---

## 2. Exact Directed `HG(V^(p))` Bounds & $W_S^{(p)}, W_T^{(p)}$ Across Batch 50's Certified Grid (`V`)

| Point `(p, N_p)` | `pure17` (`S + T`) | `mixed17 + split` (`S + T`) | **Unified `E(D17, D17)` (`S` / `T` / `TOT`)** | $W_{D17, S}^{(p)}$ | $W_{D17, T}^{(p)}$ |
|---|---:|---:|---|---:|---:|
| `(3/2, 15,714)` | `0.002198393832` | `0.001122887143` | `0.002576302023` / `0.000744978952` / `0.003321280974` | `2.310401421857` | `0.650136817720` |
| **`(31/20, 43,247)`** | **`0.002130623565`** | **`0.001094350395`** | **`0.002501697984` / `0.000723275976` / `0.003224973959`** | **`2.451253535171`** | **`0.689606395008`** |
| `(39/25, 53,181)` | `0.002151146129` | `0.001106315544` | `0.002526917433` / `0.000730544240` / `0.003257461672` | `2.479399055940` | `0.697496523798` |
| `(157/100, 65,510)` | `0.002182881301` | `0.001124373881` | `0.002565531929` / `0.000741723253` / `0.003307255182` | `2.507263990396` | `0.705336525873` |
| `(159/100, 99,970)` | `0.002282896358` | `0.001180027286` | `0.002686215545` / `0.000776708099` / `0.003462923643` | `2.562622389942` | `0.720958069705` |
| `(8/5, 123,878)` | `0.002353454977` | `0.001218581009` | `0.002770812588` / `0.000801223397` / `0.003572035985` | `2.590476113740` | `0.728824992691` |
| `(33/20, 375,135)` | `0.002971801386` | `0.001551120375` | `0.003508079103` / `0.001014842657` / `0.004522921760` | `2.731278134221` | `0.768671746937` |
| `(17/10, 1,215,745)` | `0.004292945854` | `0.002257693453` | `0.005080282301` / `0.001470357007` / `0.006550639307` | `2.873887768919` | `0.809100577500` |
| `(7/4, 4,225,862)` | `0.007036690952` | `0.003731075623` | `0.008350025672` / `0.002417740904` / `0.010767766575` | `3.016637821978` | `0.849581979405` |

---

## 3. Exact `D17` Lower Increment & 6-Block Direct Gauge-Tree HC Cross `2*C(D<=17, D>=18)` (`V`)

### 3A. `C_PSD(D17, D3..D15)` (One-Way) & Full `D17_INC`

| Cross (one-way) | Single (`q=1,2,4`) | Triple (`q=7`) | Total |
|---|---:|---:|---:|
| `C(D17, D3)` | `0.003607335074` | `0` | `0.003607335074` |
| `C(D17, D5)` | `0.000793835177` | `0` | `0.000793835177` |
| `C(D17, D7)` | `0.000987299512` | `0` | `0.000987299512` |
| `C(D17, D9)` | `0.000896997521` | `0.000214926010` | `0.001111923531` |
| `C(D17, D11)` | `0.001062146090` | `0.000115925538` | `0.001178071628` |
| `C(D17, D13)` | `0.001720406462` | `0.000448339291` | `0.002168745753` |
| `C(D17, D15)` | `0.003063282929` | `0.000817686760` | `0.003880969688` |
| **Sum `C(D17, D3..D15)` (1-way)** | — | — | **`0.013728180358`** (`2*C = 0.027456360716`) |
| **Unified `E(D17, D17)`** | `0.002501697984` | `0.000723275976` | **`0.003224973959`** |
| **FULL `D17_INC`** | — | — | **`0.030681334675`** |

### 3B. 6-Block `C(D<=17, D>=18)` vs Batch 50 `C(D<=16, D>=17)`

| Cross Block (1-way) | Batch 50 (`>=17`) | **Batch 54 (`>=18`)** | 1-Way Delta |
|---|---:|---:|---:|
| `C(D<=12, >=18)` | `0.006693658312` | **`0.002951661032`** | `-0.003741997280` |
| `C(D13, >=19_odd)` | `0.002488049928` | **`0.000931694187`** | `-0.001556355741` |
| `C(D14, >=18_even)` | `0.001756026444` | **`0.001756026444`** | `0.000000000000` |
| `C(D15, >=19_odd)` | `0.002517723788` | **`0.000803092268`** | `-0.001714631520` |
| `C(D16, >=18_even)` | `0.001466567315` | **`0.001466567315`** | `0.000000000000` |
| `C(D17, >=19_odd)` | — | **`0.000504520974`** | `+0.000504520974` |
| **TOTAL `2*C(D<=17, D>=18)`** | **`0.029844051567`** | **`0.016827124436`** | **`-0.013016927132` (`-43.62%`)** |

*Block 6 detail:* Single `0.000393744411` (`pure17 = 0.000207023489` + `mixed17 = 0.000186720923`, vs unified `HC(K=19, p=159/100) = 0.000394019494`); Triple `0.000110776563` (`pure17 = 0.000062625088` + `mixed17 = 0.000048151475`, vs unified `0.000110851890`).

---

## 4. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger (`V`, `10^-12` Ceilings, `D <= 11` Strictly Untouched)

Net ledger balance vs Batch 50:
- Tail drop `E(D>=17) -> E(D>=18)`: **`-0.035747491997`** (`0.063026420681 -> 0.027278928685`)
- Added `D17_INC`: **`+0.030681334675`**
- Cross drop `2*C(D<=16, >=17) -> 2*C(D<=17, >=18)`: **`-0.013016927132`**
- **Net Batch 54 Saving:** **`-0.018083084454`**

| Ledger Variant | Batch 50 | **Batch 54** | Exact Saving | Ratio to Orig Cap (`0.014635`) | Ratio to Upd Cap (`0.014713`) |
|---|---:|---:|---:|---:|---:|
| **Old `D<=11 = 0.014396635984` (hyb `D9`)** | `0.168332438062` | **`0.150249353609`** | **`-0.018083084454`** (`-10.74%`) | `10.27x` | `10.21x` |
| **Old `D<=11 = 0.014396635984` (cons `D9`)** | `0.168548034207` | **`0.150464949754`** | `-0.018083084454` | `10.28x` | `10.23x` |
| **Additive `f6c57a3` `D<=11 = 0.011314772179` (hyb `D9`)** | `0.165250574257` | **`0.147167489804`** | **`-0.018083084454`** (`-10.94%`) | **`10.06x`** | **`10.00x`** |
| **Additive `f6c57a3` `D<=11 = 0.011314772179` (cons `D9`)** | `0.165466170402` | **`0.147383085949`** | `-0.018083084454` | `10.07x` | `10.02x` |
| **Additive `aaed640` `D<=11 = 0.011391367138` (hyb `D9`)** | `0.165327169216` | **`0.147244084763`** | `-0.018083084454` | `10.06x` | `10.01x` |
| **Additive `aaed640` `D<=11 = 0.011391367138` (cons `D9`)** | `0.165542765361` | **`0.147459680908`** | `-0.018083084454` | `10.08x` | `10.02x` |
