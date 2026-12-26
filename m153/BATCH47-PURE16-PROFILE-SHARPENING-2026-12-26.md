# Batch 47 — 12-Thread 100% Pure-`BigInt` Exact Profile-Orbit Sharpening of `pure16` & Sub-`0.17` (`0.1698` / `0.1668` Additive with `aaed640`) Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-26)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` / Exact `Fraction` Directed-Rounding Arithmetic):**
  - Clean-room 12-thread `pure16` profile-orbit engine: [pure16_profile_sharpen_batch47.js](file:///D:/yang-mills-wilson-audit/m153/pure16_profile_sharpen_batch47.js) (`4565.7s` = `76m 06s` on `D:\node.exe --max-old-space-size=16384` with `12` Node.js `worker_threads`, exit `0`, scale `Q = 10^30`, upward ceilings `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil` / `root3`, exact 23-bit limb accumulation flushed every 32 iterations `< 2^52 < 2^53` into `BigInt`, final ceilings in `10^-12`; **zero floating-point arithmetic in any bound**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [pure16_ledger_update_batch47.py](file:///D:/yang-mills-wilson-audit/m153/pure16_ledger_update_batch47.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [pure16_batch47_q30.json](file:///D:/yang-mills-wilson-audit/m153/pure16_batch47_q30.json).
  - **Built-in clean-room sanity, rank-guard, and census checks (`V`):**
    - **Bit-for-bit clean-room sanity check vs Batch 22:** `q = 3 E(pure14_simple, pure14_simple) = 0.000000335945` (**exact match** with Batch 22 under original spectra; tightens to `0.000000226621` under Batch 38 `min(sectorData, fallback)`).
    - **Batch 38 `min(sectorData, fallback)` 2D Schatten-3 tightening:** elementwise `min` across all `45` overlapping canonical 2D keys tightened **`33` keys (`68` sector entries)** with zero float arithmetic (`maxg = 19994`, `missing_spectra = 0`, `c < 2^23` dynamically asserted on every inner iteration).
    - **Exact frame-weight denominator `WD = 6561 = 3^8` (`MAX_KL = 8`):** guarantees `wt = 3^(8-k-l) * 2^k` is an exact integer for every 16-edge Eulerian subgraph on $C_3^3$ ($4k + 6l \le 32 \implies k + l \le 8$), dynamically asserted on every orbit; observed maxima are **`q = 0: max(k, l, k+l) = (6, 2, 6)`** and **`q = 3: max(k, l, k+l) = (5, 2, 5)`** (exact `totalModes === WD * totalRank` verified).
    - **Bit-for-bit Batch 34 `pure16` census match** across all `21` partitions of `16` (`1` simple + `20` nonsimple, streaming `[4, 12]`/`[3, 13]` via `dfs12`/`dfs13`): **`792,245`** orbits (`148,208` simple + `644,037` nonsimple), **`1,011,643,992`** supports (`255,905,082` Neutral + `755,738,910` Double), **`2,106,695,304`** modes (`525,568,014` Neutral + `1,581,127,290` Double).
    - **Bit-for-bit `10^30` replay** of Dot's `E(D >= 16)` (`143982203939565372038128425182`), `E(D >= 17)` (`0.064324460759`), and Batch 45's full ledger baseline (`0.184894990189 === 0.184894990189`).
  - **Headline `pure16` & `D16` Sharpening:**
    - **`E(pure16, pure16)` drops `187.6x`:** from Batch 34 `HG(V^(3/2))` `0.005120072437` straight down to **`0.000027297509`** (`N = 0.000012745535` [`111.1x` cut], `D = 0.000014551974` [`254.6x` cut]).
    - **Full `E(D16, D16)` drops `2.75x`:** `0.007257654161 ->` **`0.002641961111`** (`N = 0.000867198921` [`2.40x`], `D = 0.001774762190` [`2.91x`]).
    - **Full `D16_INC` drops `1.79x`:** `0.032721104697 ->` **`0.018297551191`** (saving **`-0.014423553507`**).
    - **Bonus `2*C(D16, (D>=17)_even)` cut:** `0.003656447754 ->` **`0.002960518270`** (saving **`-0.000695929485`** via sharpened `E(pure16_N)`/`E(pure16_D)` in `K = 24` / `K = 22` splits), pushing `2*C(D<=16, D>=17)` below `0.03` to **`0.029989080626`**.
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger SMASHES BELOW `0.17` (Past `-90%` vs Batch 15, `D <= 11` Strictly Untouched):**
    - **With old `D <= 11 = 0.014396635984` (apples-to-apples vs Batch 45 `0.184894990189`):**
      - **Hybrid `D9`:** **`0.169775507197`** (`11.60x` orig cap `0.014634589613`, `11.54x` upd cap `0.014712799328`; saving **`-0.015119482993` / `-8.18%`** vs Batch 45; **`-90.21%`** vs Batch 15 `1.733382672259`).
      - **Conservative `D9`:** **`0.169991103342`** (`11.62x` orig cap, `11.55x` upd cap — also below `0.17`).
    - **Conditional additive reassembly with Dot's `aaed640` `D <= 11 = 0.011391367138` (vs Batch 45 `0.181889721343`):**
      - **Hybrid `D9`:** **`0.166770238351`** (`11.40x` orig cap `0.014634589613`, `11.34x` upd cap `0.014712799328`; saving **`-0.015119482993` / `-8.31%`** vs Batch 45).
      - **Conservative `D9`:** **`0.166985834496`** (`11.41x` orig cap, `11.35x` upd cap).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's certified 2D transfer-matrix Schatten-3 norms (`sectorData` / `fallback`, elementwise `min` across overlapping keys), Batch 34 `mixed16` (`p = 3/2` directly pressure-certified), Batch 43 `mixed16` $W^{(p)}$ & `D4` split, Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` (and conditional `aaed640`) `D <= 11` ledger (kept strictly untouched), Batch 19 `pure12`, Batch 37 `D13`, Batch 39 `D14`, Batch 41 `D15`, and Batch 45 `D3..D12 × D>=17`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `mixed16` (`0.002138`) now accounts for `80.9%` of `E(D16, D16) = 0.002642` (since `mixed16` still uses Batch 34's `HG(V^(3/2))` rather than 3-slice external-profile sharpening).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact `pure16` Census & Profile-Orbit Sharpening (`V`/`C`)

### 1A. Census & Profile-Orbit Geometry (`WD = 6561 = 3^8`)

| Sector | Family | Orbits | Supports (`1x` N / `3x` D) | Modes (`1x` N / `3x` D) | Profile Orbits | Expanded Targets | `max(k, l, k+l)` |
|---|---|---:|---:|---:|---|---|---|
| Neutral (`q=0`, `1x`) | `pure16_simple` | `34,810` | `44,672,634` | `44,672,634` | `[5,027]` | `[1,959,003]` | `(0, 0, 0)` |
| Neutral (`q=0`, `1x`) | `pure16_nonsimple` | `167,260` | `211,232,448` | `480,895,380` | `[10,504]` | `[4,026,121]` | `(6, 2, 6)` |
| Double (`q=3`, `3x`) | `pure16_simple` | `113,398` | `146,584,404` | `146,584,404` | `[10,054, 5,583]` | `[2,088,288, 2,246,940]` | `(0, 0, 0)` |
| Double (`q=3`, `3x`) | `pure16_nonsimple` | `476,777` | `609,154,506` | `1,434,542,886` | `[18,800, 9,172]` | `[3,812,265, 3,667,677]` | `(5, 2, 5)` |
| **TOTAL `pure16`** | **21 partitions** | **`792,245`** | **`1,011,643,992`** | **`2,106,695,304`** | — | — | **`(6, 2, 6) <= 8`** |

### 1B. Neutral PSD Trace Dominance & Sharpened `E(pure16, pure16)` / `E(D16, D16)` (`10^-12` Ceilings)

In Neutral ($q = 0$), centered covariance satisfies $0 \preceq D^{1/2} \mathrm{Cov} D^{1/2} \preceq D^{1/2} M D^{1/2}$, yielding BOTH:
1. Unified PSD trace dominance on $S = \text{s16}_N \sqcup \text{ns16}_N$: $E_{\mathrm{cov}}(S, S) \le E_{\mathrm{raw}}(\text{s16}_N) + E_{\mathrm{raw}}(\text{ns16}_N) + 2 C_{\mathrm{raw}}(\text{s16}_N, \text{ns16}_N)$, and
2. Block PSD on $\mathrm{Cov}_S$ + diagonal PSD trace dominance: $E_{\mathrm{cov}}(S, S) \le E_{\mathrm{raw}}(\text{s16}_N) + E_{\mathrm{raw}}(\text{ns16}_N) + 2\sqrt{E_{\mathrm{raw}}(\text{s16}_N) E_{\mathrm{raw}}(\text{ns16}_N)}$.
In Double ($q \in \{3, 5, 6\}$), $\mathbb{E}_\mu[\varphi_a] = 0$ identically by $\mathbb{Z}_2^3$ center symmetry.

| Component | Neutral (`q=0`, `1x`) | Double (`q=3,5,6`, `3x`) | **Total** | Cut vs Batch 34 |
|---|---:|---:|---:|---:|
| `E(pure16_simple, pure16_simple)` | `0.000000015639` | `0.000000035654` | **`0.000000051292`** | **`1,673x`** |
| `E(pure16_nonsimple, pure16_nonsimple)` | `0.000011868272` | `0.000013260303` | **`0.000025128575`** | **`200.3x`** |
| `C(s16, ns16)` (1-way, `min(dir, PSD)`) | `0.000000430813` *(PSD)* | `0.000000628009` *(dir)* | `0.000001058822` | — |
| **`E(pure16, pure16)` (Batch 47)** | **`0.000012745535`** | **`0.000014551974`** | **`0.000027297509`** | **`187.6x`** |
| `E(mixed16, mixed16)` (Batch 34, `p = 3/2`) | `0.000669678778` | `0.001467902947` | `0.002137581724` | — |
| `C_PSD(pure16, mixed16)` (1-way) | `0.000092387305` | `0.000146153635` | `0.000238540940` | — |
| **FULL `E(D16, D16)` (Batch 47)** | **`0.000867198921`** | **`0.001774762190`** | **`0.002641961111`** | **`2.75x`** |

---

## 2. Sharpened `D16` Lower-Degree Crosses & `C(D16, (D>=17)_even)` (`10^-12` Ceilings, `V`/`C`)

| Cross (1-way) | Neutral (`q=0`) | Double (`q=3,5,6`) | **Total** | Method |
|---|---:|---:|---:|---|
| `C(D16, D4)` | `0.000807513350` | `0` | `0.000807513350` | `min(PSD, B43 mix16_D4_split + PSD(pure16_N, D4))` |
| `C(D16, D6)` | `0.000321396892` | `0.000284981624` | `0.000606378515` | Exact sector PSD |
| `C(D16, D8)` | `0.000350865767` | `0.000187681364` | `0.000538547130` | Exact sector PSD |
| `C(D16, D10)` | `0.000523969013` | `0.000683753242` | `0.001207722254` | Exact sector PSD |
| `C(D16, D12)` | `0.000974510538` | `0.000836150059` | `0.001810660596` | Exact sector PSD |
| `C(D16, D14)` | `0.001059063891` | `0.001797909307` | `0.002856973197` | Exact sector PSD (with B39 `D14`) |
| **Sum `C(D16, D4..D14)` (1-way)** | — | — | **`0.007827795040`** | `2*C = 0.015655590080` |
| **SHARPENED `D16_INC`** | — | — | **`0.018297551191`** | **Down `-0.014423553507` (`1.79x` cut vs B43/45 `0.032721104697`)** |
| **`C(D16, (D>=17)_even)` (1-way)** | `0.000691383395` | `0.000788875741` | **`0.001480259135`** | `pure16_N` `K=24` (`p=1.7`) + `pure16_D` `K=22` (`p=33/20`) + B43 `mixed16` (`2*C = 0.002960518270`, saving `-0.000695929485`) |

---

## 3. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger (`V`/`C`/`N`)

`D <= 11` is kept **strictly untouched**. Both the apples-to-apples old `D <= 11 = 0.014396635984` total and the conditional additive reassembly with Dot's `aaed640` `D <= 11 = 0.011391367138` are reported below:

| Piece | Batch 45 (`10^-12` ceil) | **Batch 47 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional, **UNTOUCHED**) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12 + pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| `D13` (`pure13` B17 + `mixed13` B37) | `0.006195885608` | `0.006195885608` | `0` | `V`/`C` |
| `D14` (`pure14` B22 + `mixed14` B39) | `0.012666838750` | `0.012666838750` | `0` | `V`/`C` |
| `D15` (`pure15` B30 + `mixed15` B41) | `0.017339943811` | `0.017339943811` | `0` | `V`/`C` |
| **`D16` (`pure16` B47 + `mixed16` B34)** | `0.032721104697` | **`0.018297551191`** | **`-0.014423553507`** | **`V`/`C`** |
| *Subtotal `E(D <= 16)` (old `D<=11`, hyb `D9`)* | *`0.089885519320`* | ***`0.075461965814`*** | *`-0.014423553507`* | `V`/`C` |
| `E(D >= 17)` (Dot `HG` tail, bit-for-bit) | `0.064324460759` | `0.064324460759` | `0` | `V`/`C` |
| **`2 * C(D <= 16, D >= 17)` (5-block HC)** | `0.030685010110` | **`0.029989080626`** | **`-0.000695929485`** | **`V`/`C`** |
| **FULL TOTAL (old `D<=11`, hyb `D9`, 0 missing)** | **`0.184894990189`** | **`0.169775507197`** | **`-0.015119482993` (`-8.18%`)** | **`11.60x` orig cap / `11.54x` upd cap** |
| **FULL TOTAL (old `D<=11`, cons `D9`, 0 missing)** | `0.185110586334` | **`0.169991103342`** | **`-0.015119482993` (`-8.17%`)** | **`11.62x` orig cap / `11.55x` upd cap** |
| **ADDITIVE WITH `aaed640` `D<=11` (hyb `D9`)** | **`0.181889721343`** | **`0.166770238351`** | **`-0.015119482993` (`-8.31%`)** | **`11.40x` orig cap / `11.34x` upd cap** |
| **ADDITIVE WITH `aaed640` `D<=11` (cons `D9`)** | `0.182105317488` | **`0.166985834496`** | **`-0.015119482993` (`-8.30%`)** | **`11.41x` orig cap / `11.35x` upd cap** |

*(Original Dot cap: `0.014634589613`; updated conditional Dot cap: `0.014712799328`. Cumulative cut vs Batch 15 `1.733382672259`: **`-90.21%`** with old `D<=11`, **`-90.38%`** additive with `aaed640`.)*
