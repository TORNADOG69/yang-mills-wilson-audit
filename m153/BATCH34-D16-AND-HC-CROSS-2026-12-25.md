# Batch 34 — Direct `BigInt` `D16` Upper Bound + `D<=16 × D>=17` HC Cross & Sub-`0.40` Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` / Exact `Fraction` Directed-Rounding Arithmetic):**
  - Clean-room parallelized `D16` script: [d16_directed_bound_batch34.js](file:///D:/yang-mills-wilson-audit/m153/d16_directed_bound_batch34.js) (`422.7s` = `7m 03s` on `D:\node.exe --max-old-space-size=16384` with `12` worker threads, exit `0`, scale `Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final ceilings in `10^-12`; **zero floating-point arithmetic in any bound**).
  - Clean-room `D<=16 × D>=17` HC cross & ledger script: [high_low_hc_cross_d16_batch34.py](file:///D:/yang-mills-wilson-audit/m153/high_low_hc_cross_d16_batch34.py) (exit `0`, exact `fractions.Fraction` + integer `ceil_isqrt` at `S = 10^30`).
  - **Built-in clean-room sanity & regression checks (`V`):**
    - Simple loops `L[3..11]`: `3:27, 4:81, 5:324, 6:972, 7:4,536, 8:18,387, 9:65,088, 10:228,744, 11:780,192` — **exact match**.
    - `even[12]` via `e0`-incidence: `5,769` base orbits, `6,631,956` supports — **exact match** with Batch 12 & 26.
    - `even[14]` via `e0`-incidence (`q=0` under `ts` with `E0=81`, `q=3` under `ts3` with `E0=54` x/y-edges): `70,423` base orbits (`s14 = 4,447 N + 15,145 D`, `ns14 = 14,260 N + 36,571 D`), `87,634,143` total supports — **exact match** with Batch 22 `pure14`.
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)`: `143982203939565372038128425182 === 143982203939565372038128425182` (**exact match**), plus exact odd-tail invariance `E(D >= 17)_odd === E(D >= 16)_odd`.
  - **Exact exhaustive `D16` census on the $3^3$ torus (`q = 0` Neutral `1x`, `q in {3, 5, 6}` Double `3x`):**
    - **`mixed16`** (`oc in {0, 4, 6, 8, 10, 12, 14}`): **`985,406`** symmetry orbits (`843,224` split-eligible theta/bridge orbits = `85.6%`; `maxLabel = 5`), **`1,248,183,675`** supports (`343,714,752` Neutral + `904,468,923` Double), **`1,868,640,030`** SU(2) intertwiner modes (`507,055,302` Neutral + `1,361,584,728` Double).
    - **`pure16`** (`oc = 16`, `simple16` + `nonsimple16` across all `20` Eulerian partitions of `16` into $\ge 2$ parts $\ge 3$, with `[4, 12]` and `[3, 13]` streamed via `dfs12`/`dfs13`): **`792,245`** symmetry orbits (`148,208` simple + `644,037` nonsimple), **`1,011,643,992`** supports (`255,905,082` Neutral + `755,738,910` Double), **`2,106,695,304`** SU(2) intertwiner modes (`525,568,014` Neutral + `1,581,127,290` Double).
    - **FULL `D16 = pure16 ⊔ mixed16`:** **`1,777,651`** symmetry orbits, **`2,259,827,667`** (`2.26B`) supports, **`3,975,335,334`** (`3.98B`) SU(2) intertwiner modes.
  - **Headline Unified `E(D16, D16)` Self Bound (`p = 3/2` wins both Neutral and Double over `29/20`, `31/20`, `33/20`; directly pressure-certified `s = 1249/2000`, `N_p = 15715`):**
    - **`E(D16, D16) <= 0.007257654161`** (`Neutral`: `0.002085464729`, `Double`: `0.005172189433`), bounding `pure16` (`0.005120072437`: `simple16 = 0.000085820226`, `nonsimple16 = 0.005034252212`) and `mixed16` (`0.002137581724` with `splitModes`, vs `0.002683667551` forest-only) inside **one linear `HG(V^(3/2))` sum with zero `2*sqrt(pure16 * mixed16)` cross penalty**.
    - **`10.83x` smaller** than coarse `HG(D16) = 0.078580133658` (`9.89x` in Neutral, `11.20x` in Double).
  - **Headline Full `D16` Lower-Degree Increment (`self + 2*C(D16, D4..D14)`):** **`0.039505906378`** (`self = 0.007257654161`, `2*C(D16, D4..D14) = 0.032248252218`).
  - **Headline `D<=16 × D>=17` Direct HC Cross:** **`2*C(D<=16, D>=17) <= 0.141664162015`** (down **`-0.062508257431`** vs Batch 30's `2*C(D<=15, D>=16) = 0.204172419446`), while the remaining tail drops **`-0.079657743181`** (`E(D>=16) = 0.143982203940 -> E(D>=17) = 0.064324460759`; even tail drops `5.00x`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total BREAKS BELOW `0.40`:**
    - **Hybrid `D9`:** **`0.381477826389`** (`26.07x` Dot's cap `0.014634589613`, **`-0.102660094235` / `-21.20%`** vs Batch 30 `0.484137920623`, **`-77.99%`** vs Batch 15 `1.733382672259`).
    - **Conservative `D9`:** **`0.381649948017`** (`26.08x` cap, **`-0.102660094235` / `-21.20%`** vs Batch 30 `0.484310042251`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified `08:15` hypercontractive points (`29/20`, `3/2`, `31/20`, `33/20`) from `HG-direct-grid.json` (with exact integer assertion `s^81 <= (p - 1)^55` verified), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` even/odd sector caps, Batch 19 `pure12`, Batch 21 `D13`, Batch 26 `D14`, and Batch 30 sharpened `pure15` / `D15`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - `pure16_nonsimple` (`0.005034`) accounts for `69.4%` of `E(D16, D16) = 0.007258` because `pure16` is bounded here via `HG(V^(3/2))` rather than direct transfer-matrix profile-orbit framing.
  - The remaining `0.381478` ledger is now distributed across `E(D<=16) = 0.175489` (`46.0%`), `2*C(D<=16, D>=17) = 0.141664` (`37.1%`), and `E(D>=17) = 0.064324` (`16.9%`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Exhaustive `D16` Census on the $3^3$ Torus (`V`)

### 1A. `mixed16` Census (`oc in {0, 4, 6, 8, 10, 12, 14}`)

| Even Base `oc` | `+2` Additions `k` | Base Eulerian Orbits | `mixed16` Orbits | Supports Neutral (`1x`) | Supports Double (`3x`) | Modes Neutral (`1x`) | Modes Double (`3x`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` | `8` | `1` | `83` | `46,332` | `0` | `52,488` | `0` |
| `4` | `6` | `1` | `577` | `514,188` | `0` | `660,150` | `0` |
| `6` | `5` | `9` | `2,974` | `1,575,612` | `1,321,920` | `2,090,448` | `1,911,600` |
| `8` | `4` | `47` | `17,820` | `7,779,969` | `12,934,404` | `10,665,756` | `18,016,668` |
| `10` | `3` | `468` | `75,258` | `29,910,870` | `62,583,759` | `41,771,700` | `88,259,382` |
| `12` | `2` | `5,769` | `258,770` | `91,592,613` | `234,983,916` | `128,439,108` | `335,940,372` |
| `14` | `1` | `70,423` | `629,924` | `212,295,168` | `592,644,924` | `323,375,652` | `917,456,706` |
| **TOTAL `mixed16`** | — | **`76,718`** | **`985,406`** | **`343,714,752`** | **`904,468,923`** | **`507,055,302`** | **`1,361,584,728`** |

*Split-eligible theta/bridge orbits:* `843,224 / 985,406` (`85.6%`); `maxLabel = 5`.
*`M`-strata (`mixed16`):* Neutral `M = 0..3`: `[0, 156,858,768, 180,099,126, 6,756,858]`; Double: `[313,815,303, 394,163,010, 189,832,734, 6,657,876]`.

### 1B. `pure16` & Combined `D16` Census

| Family | Orbits (`N`) | Orbits (`D`) | Total Orbits | Supports Neutral (`1x`) | Supports Double (`3x`) | Modes Neutral (`1x`) | Modes Double (`3x`) | Total Modes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `pure16_simple` (`[16]`) | `34,810` | `113,398` | `148,208` | `44,672,634` | `146,584,404` | `44,672,634` | `146,584,404` | `191,257,038` |
| `pure16_nonsimple` (20 parts) | `167,260` | `476,777` | `644,037` | `211,232,448` | `609,154,506` | `480,895,380` | `1,434,542,886` | `1,915,438,266` |
| **TOTAL `pure16`** | **`202,070`** | **`590,175`** | **`792,245`** | **`255,905,082`** | **`755,738,910`** | **`525,568,014`** | **`1,581,127,290`** | **`2,106,695,304`** |
| **TOTAL `mixed16`** | — | — | **`985,406`** | **`343,714,752`** | **`904,468,923`** | **`507,055,302`** | **`1,361,584,728`** | **`1,868,640,030`** |
| **FULL `D16`** | — | — | **`1,777,651`** | **`599,619,834`** | **`1,660,207,833`** | **`1,032,623,316`** | **`2,942,712,018`** | **`3,975,335,334`** |

---

## 2. Exact Directed `HG(V^(p))` Bounds for `pure16`, `mixed16`, and Unified `D16` (`V`/`C`)

In $q = 0$ (Neutral), centered covariance satisfies PSD trace dominance $0 \preceq D^{1/2} C D^{1/2} \preceq D^{1/2} M D^{1/2} \implies E_{\text{cov}}(D_{16,0}, D_{16,0}) \le E_{\text{raw}}(D_{16,0}, D_{16,0})$; in $q \in \{3, 5, 6\}$ (Double), $\mathbb{E}_\mu[\varphi_a] = 0$ identically by $\mathbb{Z}_2^3$ center symmetry.

| Point `(p, s, N_p)` (`0815-direct`) | Component | Neutral (`q=0`, `1x`) | Double (`q=3,5,6`, `3x`) | **Total** |
|---|---|---:|---:|---:|
| `(29/20, 2907/5000, 5861)` | $L^\infty$ `M^2` `D16` | `0.029548328036` | `0.080797985550` | `0.110346313586` |
| `(29/20, 2907/5000, 5861)` | **Unified `D16`** (`pure16 + mixed16`) | `0.002312171056` | `0.005732654059` | `0.008044825114` |
| **`(3/2, 1249/2000, 15715)`** | $L^\infty$ `M^2` `D16` | `0.025232305332` | `0.068996101542` | `0.094228406873` |
| **`(3/2, 1249/2000, 15715)`** | `pure16_simple` | `0.000020051919` | `0.000065768308` | `0.000085820226` |
| **`(3/2, 1249/2000, 15715)`** | `pure16_nonsimple` | `0.001395734033` | `0.003638518179` | `0.005034252212` |
| **`(3/2, 1249/2000, 15715)`** | `pure16` total | `0.001415785952` | `0.003704286486` | `0.005120072437` |
| **`(3/2, 1249/2000, 15715)`** | `mixed16` (Forest-only) | `0.000837032862` | `0.001846634689` | `0.002683667551` |
| **`(3/2, 1249/2000, 15715)`** | `mixed16` (`Forest + split`) | `0.000669678778` | `0.001467902947` | `0.002137581724` |
| **`(3/2, 1249/2000, 15715)`** | **UNIFIED `E(D16, D16)`** | **`0.002085464729`** | **`0.005172189433`** | **`0.007257654161`** |
| `(31/20, 6663/10000, 43248)` | **Unified `D16`** (`pure16 + mixed16`) | `0.002145428332` | `0.005323851620` | `0.007469279951` |
| `(33/20, 7463/10000, 375136)` | **Unified `D16`** (`pure16 + mixed16`) | `0.003337845068` | `0.008294785517` | `0.011632630584` |
| *Compare: Coarse `HG(D16)`* | *Dot `HG` at `d = 16`* | *`0.020634967901`* | *`0.057945165758`* | *`0.078580133658`* |

*(Reduction vs. coarse `HG(D16)`: **`10.83x`** overall — `9.89x` in Neutral, `11.20x` in Double.)*

---

## 3. `C(D16, D4..D14)` (One-Way Exact Sector PSD) & Full `D16` Lower Increment (`V`/`C`)

| Cross (one-way) | Neutral (`q=0`) | Double (`q=3,5,6`) | Total |
|---|---:|---:|---:|
| `C(D16, D4)` | `0.001252257933` | `0` | `0.001252257933` |
| `C(D16, D6)` | `0.000498406541` | `0.000486501276` | `0.000984907816` |
| `C(D16, D8)` | `0.000544105427` | `0.000320396879` | `0.000864502306` |
| `C(D16, D10)` | `0.000812545452` | `0.001167257103` | `0.001979802555` |
| `C(D16, D12)` | `0.001511223157` | `0.001427418602` | `0.002938641758` |
| `C(D16, D14)` | `0.002677314642` | `0.005426699103` | `0.008104013745` |
| **Sum `C(D16, D4..D14)` (1-way)** | — | — | **`0.016124126109`** (`2*C = 0.032248252218`) |
| **FULL `D16` LOWER INCREMENT** | — | — | **`0.039505906378`** |

---

## 4. Direct `D<=16 × D>=17` HC Cross (`10^-12` Directed Ceilings, `V`/`C`)

For `pure16`, the exact $N_p$-free hypercontractive cancellation identity at $p = 31/20$ ($s = 6663/10000$, $(r/s)^2 \approx 0.129952$) cuts `C(D16, (D>=17)_even)` from whole-sector PSD (`0.012014917314`) down to **`0.007759663995`**:
- Double ($q \in \{3, 5, 6\}$, $m_a = 0$): $C_{\text{HC}}^{(p)}(\text{pure16}_D, (D_{\ge 18})_D) \le (r/s)^2 E_{\text{HG}}^{(p)}(\text{pure16}_D) = 0.000494671395$ (`<` PSD `0.007549354038`).
- Neutral ($q = 0$, $\mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] \le 4 V_a^{(p)}$ since $V_a^{(1)} \le V_a^{(p)}$): $C_{\text{HC}}^{(p)}(\text{pure16}_N, (D_{\ge 18})_N) \le 4 (r/s)^2 E_{\text{HG}}^{(p)}(\text{pure16}_N) = 0.000755116594$ (`<` PSD `0.002683240752`).

| Cross Block | Batch 34 1-way | **Batch 34 `2*C`** | Method |
|---|---:|---:|---|
| `D<=12 × D>=17` | `0.009581767980` | **`0.019163535960`** | Direct `C_HC_full` (`p=31/20`, `d_q=18` even, `d_q=17` odd; down `-0.044890` vs B29 `0.064054`) |
| `D13 × (D>=17)_odd` | `0.025284140080` | **`0.050568280160`** | `pure13` `K=25` split + `mixed13` sector PSD |
| `D14 × (D>=17)_even` | `0.013360143444` | **`0.026720286887`** | `pure14` `K=26` split + `mixed14` sector PSD (down `-0.033137` vs B29 `0.059858`) |
| `D15 × (D>=17)_odd` | `0.014846365511` | **`0.029692731022`** | Batch 30 sharpened `D15` sector PSD |
| `D16 × (D>=17)_even` | `0.007759663995` | **`0.015519327989`** | Exact `pure16` $N_p$-free HC at `p=31/20` (`0.001250`) + `mixed16` PSD (`0.006510`) |
| **TOTAL `C(D<=16, D>=17)`** | **`0.070832081008`** | **`0.141664162015`** | **Down `-0.062508` vs Batch 30 `2*C(D<=15, D>=16) = 0.204172`** |

---

## 5. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

| Piece | Value (`10^-12` ceiling) | Notes |
|---|---:|---|
| `D <= 11` (Dot provisional) | `0.014396635984` | Dot owns `D <= 11` |
| `D12` (`mixed12 + pure12` B19) | `0.006565110470` | Complete `D12` |
| `D13` (`pure13` B17 + `mixed13` B21) | `0.046999744227` | Complete `D13` (cons `D9`: `0.047075696133`) |
| `D14` (`pure14` B22 + `mixed14` B26) | `0.027902693991` | Complete `D14` |
| `D15` (`pure15` B30 + `mixed15` B27) | `0.040119112565` | Complete `D15` (cons `D9`: `0.040215282287`) |
| **`D16` (Batch 34 direct `BigInt`)** | **`0.039505906378`** | Complete `D16` (`self = 0.007257654161`, `2*C_lower = 0.032248252218`) |
| **Subtotal `E(D <= 16)`** | **`0.175489203615`** | Cons `D9`: `0.175661325243` |
| **`E(D >= 17)` (`HG` tail)** | **`0.064324460759`** | `N=0.004956`, `S=0.033614`, `D=0.014972`, `T=0.010782` (`-0.079658` vs `D>=16`) |
| **`2 * C(D <= 16, D >= 17)` (Batch 34)** | **`0.141664162015`** | Direct HC + `pure16` $N_p$-free cancellation (`-0.062508` vs Batch 30) |
| **BATCH 34 FULL TOTAL (hybrid `D9`, 0 missing)** | **`0.381477826389`** | **`26.07x` cap (`-21.20%` vs B30 `0.484138`, `-77.99%` vs B15 `1.733383`)** |
| **BATCH 34 FULL TOTAL (conservative `D9`, 0 missing)** | **`0.381649948017`** | **`26.08x` cap (`-21.20%` vs B30 `0.484310`)** |
