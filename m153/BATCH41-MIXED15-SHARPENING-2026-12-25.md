# Batch 41 — Exact 3-Slice External-Profile & Direct-Cross Sharpening of `mixed15`, $W_S^{(p)}/W_T^{(p)}$ Direct HC Cross, and `0.2025` Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & Rigorous Directed-Rounding Arithmetic):**
  - Clean-room 12-thread `mixed15` profile & direct-cross engine: [mixed15_sharpen_batch41.js](file:///D:/yang-mills-wilson-audit/m153/mixed15_sharpen_batch41.js) (`345.9s` = `5m 46s` on `D:\node.exe --max-old-space-size=16384` with `12` Node.js `worker_threads` + `SharedArrayBuffer` plans, exit `0`, exact `BigInt` scale `Q = 10^30`, outward-rounded positive `Float64` summation `FUP = 1 + 2^-48`, `FROUND = 1 + 2^-20` with normal-range `>= 1e-180` and `<= 10^7`-term guards, spot-checked against uncanonicalized pure-`BigInt` Q30 on `20/20` self rows and `5/5` rows per lower cross with **100% `float_up >= exact_bigint` PASS**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [mixed15_ledger_update_batch41.py](file:///D:/yang-mills-wilson-audit/m153/mixed15_ledger_update_batch41.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [mixed15_batch41_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed15_batch41_q30.json) and Batch 37's [mixed13_batch37_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed13_batch37_q30.json).
  - Incorporates Division 5's Batch 38 free tightening on the `229` certified 2D transfer-matrix Schatten-3 norm table: per-key `min(fallback, sectorData)` tightened `21` keys across the `229` canonical 2D sector norms.
  - **Built-in clean-room sanity & regression checks (`V`):**
    - Exact replay of `odd[3..13]` base Eulerian pools (`3:1, 5:1, 7:13, 9:141, 11:1,591, 13:20,092`, total `21,839` base orbits; `odd[11] = 1,748,223`, `odd[13] = 24,481,521` supports) — **exact match** with Batch 17 & 27.
    - Exact replay of Batch 27 `mixed15` census: **`222,994`** raw symmetry orbits (`288,758` `splitModes` rows, `197,572` split-eligible theta/bridge orbits, `0` bridge-closed fallbacks, `maxLabel = 5`), **`278,878,275`** supports (`219,209,760` Single `q in {1, 2, 4}` + `59,668,515` Triple `q = 7`), **`385,390,656`** SU(2) intertwiner modes (`301,558,302` Single + `83,832,354` Triple) — **exact bit-for-bit match**.
    - Exact lower odd-degree censuses (`pure + mixed`): `D3 = 27`, `D5 = 324`, `D7 = 7,047` (all Single, `0` Triple).
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)`: `143982203939565372038128425182 === 143982203939565372038128425182` (**exact match**), exact replay of Batch 37's `E(D13, D13) = 0.001461029241`, and Batch 39 baseline replay (`0.249932972033` vs `0.249932972032`, `+1e-12` conservative ceiling promotion).
  - **Headline `E(mixed15, mixed15)` Bound (Sector-Best of Batch 41 Profile vs Batch 27 `HG(V^(3/2))`):**
    - 3-slice external profile: `Single = 0.002953056374` (`<` B27 `0.003232402871`), `Triple = 0.000901632794` (`>` B27 `0.000740486831`), `Total = 0.003854689167`.
    - Sector-by-sector minimum (both 100% rigorous independent upper bounds on orthogonal center sectors): **`E(mixed15, mixed15) <= 0.003693543205`** (`Single`: `0.002953056374` [B41 profile], `Triple`: `0.000740486831` [B27 `HG`]) — `1.08x` tighter than Batch 27 (`0.003972889701`).
    - Full `E(D15, D15) <= 0.004675354498` (`Single`: `0.003750933311`, `Triple`: `0.000924421188`), down `1.07x` from Batch 30 (`0.004989383483`).
  - **Headline Full `D15` Lower-Degree Increment (`2.31x` Cut vs Batch 30):**
    - **Hybrid `D9`:** **`0.017339943811`** (down **`-0.022779168755`** from Batch 30's `0.040119112565`).
    - **Conservative `D9`:** **`0.017479588050`** (down **`-0.022735694238`** from Batch 30's `0.040215282287`).
    - Driven by massive direct lower-cross reductions (`C(D15, D3)` cut **`22.82x`** to `0.000181516120`, `C(D15, D5)` cut **`10.05x`** to `0.000092085786`, `C(D15, D7)` cut **`1.55x`** to `0.000775896755`) and propagating Batch 37's `10x`-tighter `D13` into `C(D15, D13)` (`0.008527988777 -> 0.002613467898`, **`3.26x`** cut).
  - **Headline `2*C(D15, (D>=17)_odd)` Cross (`5.87x` Cut vs Batch 34/39):**
    - **`2*C(D15, (D>=17)_odd) <= 0.005054902748`** (down **`-0.024637828275`** from Batch 34/39's `0.029692731022`), using exact `p`-tilted variance weights $W_S^{(p)} = \sum_{a \in \text{m15}_S} \lambda_a V_a^{(p)}$ and $W_T^{(p)} = \sum_{a \in \text{m15}_T} \lambda_a V_a^{(p)}$ for direct Gauge-Tree HC on `mixed15 × (D>=17)_odd` (`p = 31/20`, $d_q = 17$: `Single = 0.000762065957`, `Triple = 0.000168324154`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total (`-18.97%` vs Batch 39, `-88.32%` vs Batch 15):**
    - **Hybrid `D9`:** **`0.202515975005`** (`13.84x` Dot's cap `0.014634589613`, saving **`-0.047416997028` / `-18.97%`** vs Batch 39 `0.249932972032`).
    - **Conservative `D9`:** **`0.202731571150`** (`13.85x` cap, saving **`-0.047373522511` / `-18.94%`** vs Batch 39 `0.250105093660`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's certified 2D transfer-matrix Schatten-3 norm tables (`229` canonical 2D sector norms from `pure15_profile_sharpen_batch30.js`), Dot's directly pressure-certified `08:15` hypercontractive points (`HG-direct-grid.json`, exact integer check `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` odd-degree self caps (`E3..E11`), Batch 19 `pure12`, Batch 30 `pure15`, Batch 37 `D13`, and Batch 39 `D14`/`D16`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - **Why `E_prof(mixed15)` plateaued (`1.08x` cut vs `15.22x` on `mixed13` and `3.51x` on `mixed14`):** At total degree `15`, many `mixed15 × mixed15` 3-slice external-cut pairs exceed the `229` certified 2D transfer-matrix Schatten-3 norms and fall back to the coarser `staticCap`, causing `E_prof(mixed15_T)` (`0.000902`) to slightly exceed Batch 27's `HG(V^(3/2))` (`0.000740`). By contrast, on `mixed15 × D3/D5/D7` (low-weight partner cuts) and on `mixed15 × (D>=17)_odd` ($W_S^{(p)}/W_T^{(p)}$ direct HC), the gains are massive (`22.8x`, `10.1x`, `5.87x`), cutting `D15`'s total ledger footprint (`D15_INC + 2*C(D15, >=17_odd)`) **`3.12x`** from `0.069812` down to **`0.022395`** (`-0.047417`) and bringing the full ledger to **`0.202516`** — just **`0.002516`** above `0.20`.
  - Breaking cleanly below `0.20` (to `~0.19`) is now an immediate one-batch target via $W_N^{(p)}/W_D^{(p)}$ direct HC on `D16 × (D>=17)_even` (`2*C = 0.015519` -> `~0.003`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Proof & Parallel Architecture (`V`/`C`)

Because `mixed15` has odd degree `15`, every basis function $\varphi_a \in \text{mixed15}_q$ ($q \in \{1, 2, 4\}$ Single `3x`, $q = 7$ Triple `1x`) has exact zero mean $m_a = \mathbb{E}_\mu[\varphi_a] = 0$ by $\mathbb{Z}_2^3$ center symmetry, so $\operatorname{Cov}_\mu(\varphi_a, \varphi_b) = \mathbb{E}_\mu[\varphi_a \varphi_b]$ identically:

1. **12-Thread `mixed15` Exhaustive Orbit Generation, `splitModes`, $W^{(p)}$, and Plan Expansion:**
   Round-robin sharding of all `21,839` `odd[3..13]` base orbits across `12` worker threads (`kAdd = 1` fast loop for `oc = 13`, `kAdd = 2` fast loop for `oc = 11`, deficit-pruned DFS for `oc in {3, 5, 7, 9}`) generates all `222,994` `mixed15` orbits (`288,758` `splitModes` rows, `278,878,275` supports, `385,390,656` modes, `maxLabel = 5`), accumulates exact $W_S^{(p)}, W_T^{(p)}$ across all `9` direct pressure points, and expands all `278.9M` supports into `SharedArrayBuffer` 3-slice external-cut plans (`q=1: 1,570,152`, `q=2: 969,796`, `q=4: 969,796`, `q=7: 716,121` groups — all well below the `10^7`-term `flRound` guard, with exact `q=2` vs `q=4` symmetry check).
2. **Exact Torus-Symmetry 3-Slice Canonicalization (`866,274 -> 14,719` profiles):**
   Under axis-`0` slicing, `PlansM15[qRot]` is invariant under all `6` permutations of the `3` x-slices together with all `72` 2D transverse torus symmetries for `qRot in {1, 7}` (where $y \leftrightarrow z$ preserves $q_y = q_z$) and all `36` non-swapping 2D transverse symmetries for `qRot in {2, 4}`. Deduplicating `866,274` row-axis evaluations to `14,719` unique canonical profiles (`851,555` cache hits) evaluated across `12` threads sharing `PlansM15` in `SharedArrayBuffer` completes `E_prof(mixed15, mixed15)` in `90.4s`, verified against uncanonicalized pure-`BigInt` Q30 summation on `20/20` self rows (`100% PASS`).
3. **Exact Direct Lower Crosses `C(mixed15, D3/D5/D7)` & $W_S^{(p)}/W_T^{(p)}$ Direct HC Cross:**
   - On `D3` (`27` modes) and `D5` (`324` modes), we combine 3-slice external profile (`5/5` pure-`BigInt` spot checks each) with 12-thread exact pairwise uniform-$r_n(4)$ local smoothing (`n = 1..5`) + 3-axis profile, taking per-row `min` and exact `greedyRowPsdSplit`. On `D7` (`7,047` modes), we apply 3-slice external profile (`5/5` spot checks) + `greedyRowPsdSplit`.
   - For `mixed15 × (D>=17)_odd`, Parseval + Gauge-Tree Poisson Hypercontractivity ($s^{81} \le (p-1)^{55}$, $p \in (1, 2]$) gives $C(\text{m15}_q, (D \ge K)_q) \le W_q^{(p)} N_p (r_1(1)/s)^{d_q}$ with $d_q = 17$, where $W_S^{(p)}$ already sums over all `3` Single sectors and $W_T^{(p)}$ over Triple.

---

## 2. Exact `E(mixed15, mixed15)` & Full `E(D15, D15)` Breakdown (`V`/`C`)

### 2A. `E_prof(mixed15, mixed15)` Breakdown by Odd-Spin Base `oc`

| Odd Base `oc` | Single (`q=1,2,4`) | Triple (`q=7`) | **Total `E_prof(mixed15)`** | Share |
|---:|---:|---:|---:|---:|
| `3` | `0.000000178205` | `0` | `0.000000178205` | `0.0%` |
| `5` | `0.000001736852` | `0` | `0.000001736852` | `0.0%` |
| `7` | `0.000026562089` | `0` | `0.000026562089` | `0.7%` |
| `9` | `0.000198023544` | `0.000032691668` | `0.000230715212` | `6.0%` |
| `11` | `0.000961616366` | `0.000235234662` | `0.001196851027` | `31.1%` |
| `13` | `0.001764939320` | `0.000633706465` | `0.002398645785` | `62.2%` |
| **TOTAL `E_prof` (Batch 41)** | **`0.002953056374`** | `0.000901632794` | `0.003854689167` | `100.0%` |
| *Compare: Batch 27 `HG(V^(3/2))`* | *`0.003232402871`* | ***`0.000740486831`*** | *`0.003972889701`* | — |
| **SECTOR-BEST `E(mixed15)`** | **`0.002953056374`** *(B41 prof)* | **`0.000740486831`** *(B27 HG)* | **`0.003693543205`** | **`1.08x` cut** |

### 2B. Full `E(D15, D15)` Assembly (`10^-12` Directed Ceilings)

| Component | Single (`q=1,2,4`) | Triple (`q=7`) | **Total** | Notes |
|---|---:|---:|---:|---|
| `E(pure15, pure15)` (Batch 30) | `0.000047649092` | `0.000010191468` | `0.000057840559` | Direct profile-orbit (`V`/`C`) |
| `E(mixed15, mixed15)` (Batch 41 best) | `0.002953056374` | `0.000740486831` | `0.003693543205` | B41 prof (`S`) + B27 HG (`T`) (`V`/`C`) |
| `C(pure15, mixed15)` (1-way PSD) | `0.000375113923` | `0.000086871445` | `0.000461985368` | Exact `ceil_isqrt` |
| **FULL `E(D15, D15)` (Batch 41)** | **`0.003750933311`** | **`0.000924421188`** | **`0.004675354498`** | **`1.07x` tighter than B30 (`0.004989`), `36.28x` vs B15 `HG`** |

---

## 3. Sharpened `C(D15, D3..D13)` & `C(D15, (D>=17)_odd)` (`V`/`C`)

### 3A. `C(D15, D3..D13)` (One-Way Directed Ceilings)

| Cross (one-way) | Batch 30 | `pure15` (B30) | `mixed15` (B41) | **Batch 41 Full `C(D15, D_k)`** | Reduction vs B30 |
|---|---:|---:|---:|---:|---:|
| `C(D15, D3)` | `0.004141935412` | `0.000041482896` | `0.000140033224` *(pair)* | **`0.000181516120`** | **`22.82x`** |
| `C(D15, D5)` | `0.000925614670` | `0.000023263383` | `0.000068822403` *(pair)* | **`0.000092085786`** | **`10.05x`** |
| `C(D15, D7)` | `0.001201596045` | `0.000079334131` | `0.000696562624` *(prof)* | **`0.000775896755`** | **`1.55x`** |
| `C(D15, D9)` (hyb) | `0.001316568856` | `0.000079484950` | `0.001192030579` *(PSD)* | **`0.001271515529`** *(cons `0.001341337648`)* | `1.04x` |
| `C(D15, D11)` | `0.001451160784` | `0.000126524181` | `0.001271288391` *(PSD)* | **`0.001397812572`** | `1.04x` |
| `C(D15, D13)` | `0.008527988777` | — | — | **`0.002613467898`** *(sector PSD w/ B37 `D13`)* | **`3.26x`** |
| **Sum 1-way (hyb `D9`)** | **`0.017564864541`** | — | — | **`0.006332294657`** *(`2*C = 0.012664589313`)* | **`2.77x`** |

- **Full `D15` lower-degree increment (hybrid `D9`):** **`0.017339943811`** (down **`-0.022779168755`** / **`2.31x` cut** from Batch 30 `0.040119112565`).
- **Full `D15` lower-degree increment (conservative `D9`):** **`0.017479588050`** (down **`-0.022735694238`** / **`2.30x` cut** from Batch 30 `0.040215282287`).

### 3B. `C(D15, (D>=17)_odd)` (One-Way Directed Ceilings, $d_q = 17$)

| Sector | Whole `D15` PSD | `pure15` Best (`PSD >= 17`) | `mixed15` Best (`W^(p)` HC at `p=31/20`) | **Batch 41 Best (1-way)** | Batch 34/39 (1-way) |
|---|---:|---:|---:|---:|---:|
| Single (`q=1,2,4`) | `0.011228659858` | `0.001265568246` | `0.000762065957` | **`0.002027634203`** | `0.011689246462` |
| Triple (`q=7`) | `0.003157119049` | `0.000331493019` | `0.000168324154` | **`0.000499817172`** | `0.003157119049` |
| **TOTAL `C(D15, >=17_odd)`** | `0.014385778907` | `0.001597061265` | `0.000930390111` | **`0.002527451375`** | **`0.014846365511`** |

- **`2*C(D15, (D>=17)_odd)`:** **`0.005054902748`** (down **`-0.024637828275`** / **`5.87x` cut** from Batch 34/39 `0.029692731022`).

---

## 4. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

| Piece | Batch 39 (`10^-12` ceil) | **Batch 41 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12` + `pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| `D13` (`pure13` B17 + `mixed13` B37, hyb `D9`) | `0.006195885608` | `0.006195885608` | `0` | `V`/`C` |
| `D14` (`pure14` B22 + `mixed14` B39) | `0.012666838750` | `0.012666838750` | `0` | `V`/`C` |
| **`D15` (`pure15` B30 + `mixed15` B41, hyb `D9`)** | `0.040119112565` | **`0.017339943811`** | **`-0.022779168755`** | **`V`/`C`** |
| `D16` (B34 direct + B39 `D14` propagated) | `0.032721104951` | `0.032721104951` | `0` | `V`/`C` |
| **Subtotal `E(D <= 16)` (hyb `D9`)** | **`0.112664688327`** | **`0.089885519574`** | **`-0.022779168755`** | — |
| `E(D >= 17)` (Dot `HG` tail, exact replay) | `0.064324460759` | `0.064324460759` | `0` | `V` replay / `C` upstream |
| **`2 * C(D <= 16, D >= 17)` (5-block HC + PSD)** | `0.072943822946` | **`0.048305994672`** | **`-0.024637828275`** | **`V`/`C`** |
| **FULL ZERO-MISSING-PIECES TOTAL (hyb `D9`)** | **`0.249932972032`** | **`0.202515975005`** | **`-0.047416997028` (`-18.97%`)** | **`13.84x` cap (`-88.32%` vs B15)** |
| **FULL ZERO-MISSING-PIECES TOTAL (cons `D9`)** | **`0.250105093660`** | **`0.202731571150`** | **`-0.047373522511` (`-18.94%`)** | **`13.85x` cap** |

Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.
