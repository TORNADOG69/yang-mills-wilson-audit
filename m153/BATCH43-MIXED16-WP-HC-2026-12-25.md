# Batch 43 — `D16` Centered $W_N^{(p)}, W_D^{(p)}$ Direct Gauge-Tree HC Cross (`mixed16 × (D>=17)_even` + `pure16_N × (D>=17)_even`), Unified `D16_N × D4` Check, and Sub-`0.20` (`0.1907`) Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` / Exact `Fraction` Directed-Rounding Arithmetic):**
  - Clean-room 12-thread `D16` centered-$W^{(p)}$ & `D16_N × D4` engine: [mixed16_wp_hc_batch43.js](file:///D:/yang-mills-wilson-audit/m153/mixed16_wp_hc_batch43.js) (`672.1s` = `11m 12s` on `D:\node.exe --max-old-space-size=16384` with `12` Node.js `worker_threads`, exit `0`, exact `BigInt` scale `Q = 10^30`, upward ceilings `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final ceilings in `10^-12`; **zero floating-point arithmetic in any bound**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [mixed16_ledger_update_batch43.py](file:///D:/yang-mills-wilson-audit/m153/mixed16_ledger_update_batch43.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [mixed16_batch43_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed16_batch43_q30.json), Batch 34's `d16_batch34_q30.json`, and Batch 39's [mixed14_batch39_q30.json](file:///D:/yang-mills-wilson-audit/m153/mixed14_batch39_q30.json).
  - **Built-in clean-room sanity & bit-for-bit Batch 34 regression checks (`V`):**
    - Simple loops `L[3..11]`, `even[12]` (`5,769` base orbits), `even[14]` (`70,423` base orbits) — **exact match**.
    - Exact replay of Batch 34 `mixed16` census: **`985,406`** symmetry orbits (`843,224` split-eligible theta/bridge orbits, `maxLabel = 5`), **`1,248,183,675`** supports (`343,714,752` Neutral + `904,468,923` Double), **`1,868,640,030`** SU(2) intertwiner modes (`507,055,302` Neutral + `1,361,584,728` Double) — **exact bit-for-bit match**.
    - Exact replay of Batch 34 `pure16_N` (`q = 0`) census: **`34,810`** simple orbits (`44,672,634` supports) + **`167,260`** nonsimple orbits (`211,232,448` supports, `480,895,380` modes) — **exact bit-for-bit match**.
    - **Bit-for-bit `10^30` replay of Batch 34 `p = 3/2` self bounds:**
      - `eMixSpN`: `669678777081168773584076587 === 669678777081168773584076587` (**exact match**)
      - `eMixSpD`: `1467902946764669978072180902 === 1467902946764669978072180902` (**exact match**)
      - `ePureSimN`: `20051918642825707554691411 === 20051918642825707554691411` (**exact match**)
      - `ePureNsN`: `1395734032428790763343711218 === 1395734032428790763343711218` (**exact match**)
      - Unified `D16_N`: `2085464728152785244482479215 === 2085464728152785244482479215` (**exact match**)
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)` (`143982203939565372038128425182`), Batch 39's `D16_INC` (`0.032721104951`), and Batch 41's full ledger baseline (`0.202515975007` vs `0.202515975005`, `+2e-12` conservative ceiling promotion).
  - **Headline `2*C(D16, (D>=17)_even)` Cross (`4.24x` Cut vs Batch 34/41):**
    - **`C(D16, (D>=17)_even) <= 0.001828223877`** (1-way), **`2*C(D16, (D>=17)_even) <= 0.003656447754`** (down **`-0.011862880237`** from Batch 34/41's `0.015519327990`), driven by exact centered $W_N^{(p)} = \sum \lambda_a (2 V_a^{(p)} + 2 V_a^{(1)})$ (`mixed16_N`: **`4.14x` cut** `0.001822 -> 0.000441`; `pure16_N`: **`1.33x` cut** `0.000755 -> 0.000567`) and exact $W_D^{(p)} = \sum \lambda_a V_a^{(p)}$ (`mixed16_D`: **`14.39x` cut** `0.004688 -> 0.000326`), all optimizing at directly pressure-certified `p = 31/20` (`s = 6663/10000`, `N_p = 43248`, $d_q = 18$).
  - **Unified `D16_N × D4` Direct Pairwise Uniform-$r_n(4)$ Check:**
    - Rigorous centered pairwise uniform-$r_n(4)$ (`n = 1..5`, certified plaquette 1-point bound $\mu_b = 0.607634241938$) + exact unified `greedyRowPsdSplit` over all `477,026` Neutral orbits of `D16_N = pure16_N ⊔ mixed16_N` yields `C(D16_N, D4) <= 0.001252257806` (vs PSD `0.001252257933`, `43 / 477,026` direct rows; `D16_INC`: `0.032721104951 -> 0.032721104697`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger Total SMASHES BELOW `0.20` (`-5.86%` vs Batch 41, `-89.00%` vs Batch 15):**
    - **Hybrid `D9`:** **`0.190653094516`** (`13.03x` Dot's cap `0.014634589613`, saving **`-0.011862880490` / `-5.86%`** vs Batch 41 `0.202515975005`).
    - **Conservative `D9`:** **`0.190868690661`** (`13.04x` cap, saving **`-0.011862880490` / `-5.85%`** vs Batch 41 `0.202731571150`).
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified hypercontractive points (`0745-direct` and `0815-direct` `HG-direct-grid.json`, with exact integer assertion `s^81 <= (p - 1)^55` verified on all `9` points), Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` even/odd sector caps (`E4..E12`), Batch 19 `pure12`, Batch 34 `D16`, Batch 37 `D13`, Batch 39 `D14`, and Batch 41 `D15`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - **Why unified `D16_N × D4` uniform-$r_n(4)$ pairwise alone did not beat PSD (`rawDir = 0.043948` vs `PSD = 0.001252`):** At degree `16` in Neutral ($q = 0$), high-multiplicity `nonsimple16` and `mixed16` orbits carry large $L^\infty$ factors $M_{1,a}$ and nonzero centered-mean terms $\mu_a \mu_b$, so pure uniform-$r_n(4)$ local smoothing without the 2D transfer-matrix 3-slice external profile only beats PSD on `43 / 477,026` orbits. Tightening `D16_INC` (`0.032721`) below `0.19` requires either 3-slice external-profile bounds on `D16` or tightening the remaining major ledger components (`E(D>=17) = 0.064324`, `D16_INC = 0.032721`, `2*C(D<=12, D>=17) = 0.019164`, `D15_INC = 0.017340`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact Centered $W_N^{(p)}, W_D^{(p)}$ Gauge-Tree HC Cross on `D16 × (D>=17)_even` (`V`/`C`)

By Parseval + Gauge-Tree Poisson Hypercontractivity ($p \in (1, 2]$, $s^{81} \le (p-1)^{55}$, $N_p \ge \|\mu\|_p^2$, $r = r_1(1) < s$), for any even $K \ge 18$:
- **Neutral ($q = 0$, centered):** $\mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] \le 2 V_a^{(p)} + 2 V_a^{(1)}$ (exact centered formula audited 20/20 by Red Team in Batch 40), giving
  $$C(S_0, (D_{\ge K})_0) \le W_{S,N}^{(p)} \cdot N_p \cdot (r/s)^K, \qquad W_{S,N}^{(p)} = \sum_{a \in S_0} \lambda_a (2 V_a^{(p)} + 2 V_a^{(1)}).$$
- **Double ($q \in \{3, 5, 6\}$, `3x`, exact zero mean $m_a = 0$ by $\mathbb{Z}_2^3$ center symmetry):**
  $$C(\text{mixed16}_D, (D_{\ge K})_D) \le W_{\text{mix},D}^{(p)} \cdot N_p \cdot (r/s)^K, \qquad W_{\text{mix},D}^{(p)} = \sum_{a \in \text{mixed16}_D} \lambda_a V_a^{(p)}.$$

### 1A. `C(D16, (D>=17)_even)` Breakdown (One-Way Directed Ceilings, $d_q = 18$)

| Sector | Whole `D16` PSD | `pure16` Best | `mixed16` Best (`W^(p)` HC at `p=31/20`) | **Batch 43 Best (1-way)** | Batch 34/41 (1-way) | Reduction |
|---|---:|---:|---:|---:|---:|---:|
| Neutral (`q=0`) | `0.003214962388` | `0.000567166492` *(`W_pure_N`, `p=31/20`)* | `0.000440536137` *(was PSD `0.001822`)* | **`0.001007702628`** | `0.002576946135` | **`2.56x`** |
| Double (`q=3,5,6`) | `0.008799954926` | `0.000494671395` *(B34 $N_p$-free `p=31/20`)* | `0.000325849856` *(was PSD `0.004688`)* | **`0.000820521250`** | `0.005182717860` | **`6.32x`** |
| **TOTAL `C(D16, >=17_even)`** | `0.012014917314` | `0.001061837887` | `0.000766385993` | **`0.001828223877`** | **`0.007759663995`** | **`4.24x`** |

- **`2*C(D16, (D>=17)_even)`:** **`0.003656447754`** (down **`-0.011862880237`** / **`4.24x` cut** from Batch 34/41 `0.015519327990`).
- `mixed16_N` dropped **`4.14x`** (`0.001821829541 -> 0.000440536137`), `mixed16_D` dropped **`14.39x`** (`0.004688046466 -> 0.000325849856`), and `pure16_N` dropped **`1.33x`** (`0.000755116594 -> 0.000567166492`) by replacing Batch 34's `4 V_a^(p)` factor with exact centered `2 V_a^(p) + 2 V_a^(1)`.

---

## 2. Unified `D16_N × D4` Direct Pairwise Check (`V`/`C`/`N`)

Using certified plaquette 1-point bound $\mu_b = 0.607634241938$ ($V_{1,b} = 2.025858197922$) and exact `greedyRowPsdSplit` over the linear `HG(V^(3/2))` Neutral orbit weights (exact unified replay `D16_N = 2085464728152785244482479215` at `Q = 10^30`):

| Family (`q = 0`) | Orbits | Sector PSD | Raw Pairwise Uniform-$r_n(4)$ | `greedyRowPsdSplit` Best | Direct Rows |
|---|---:|---:|---:|---:|---:|
| `mixed16_N × D4` | `274,956` | `0.000709619653` | `0.019913994709` | `0.000709615896` | `207 / 274,956` |
| `pure16_N × D4` | `202,070` | `0.001031789648` | `0.024034184615` | `0.001031789648` | `0 / 202,070` |
| **UNIFIED `D16_N × D4`** | **`477,026`** | **`0.001252257933`** | `0.043948179324` | **`0.001252257806`** | **`43 / 477,026`** |

- **`D16_INC`:** `0.032721104951 -> 0.032721104697` (saving `-0.000000000254`).

---

## 3. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger vs. Cap `0.014634589613` (`V`/`C`/`N`)

| Piece | Batch 41 (`10^-12` ceil) | **Batch 43 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12` + `pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| `D13` (`pure13` B17 + `mixed13` B37, hyb `D9`) | `0.006195885608` | `0.006195885608` | `0` | `V`/`C` |
| `D14` (`pure14` B22 + `mixed14` B39) | `0.012666838750` | `0.012666838750` | `0` | `V`/`C` |
| `D15` (`pure15` B30 + `mixed15` B41, hyb `D9`) | `0.017339943811` | `0.017339943811` | `0` | `V`/`C` |
| `D16` (B34 + B39 `D14` prop + B43 `D4` direct) | `0.032721104951` | **`0.032721104697`** | `-0.000000000254` | `V`/`C` |
| **Subtotal `E(D <= 16)` (hyb `D9`)** | `0.089885519574` | **`0.089885519320`** | `-0.000000000254` | — |
| `E(D >= 17)` (Dot `HG` tail, exact replay) | `0.064324460759` | `0.064324460759` | `0` | `V` replay / `C` upstream |
| **`2 * C(D <= 16, D >= 17)` (5-block HC + PSD)** | `0.048305994672` | **`0.036443114438`** | **`-0.011862880237`** | **`V`/`C`** |
| **FULL ZERO-MISSING-PIECES TOTAL (hyb `D9`)** | **`0.202515975005`** | **`0.190653094516`** | **`-0.011862880490` (`-5.86%`)** | **`13.03x` cap (`-89.00%` vs B15)** |
| **FULL ZERO-MISSING-PIECES TOTAL (cons `D9`)** | **`0.202731571150`** | **`0.190868690661`** | **`-0.011862880490` (`-5.85%`)** | **`13.04x` cap** |

### Five-Block `2*C(D <= 16, D >= 17)` Breakdown (Batch 43)

- `2*C(D <= 12, D >= 17)`: `0.019163535960` (Batch 34)
- `2*C(D13, (D>=17)_odd)`: `0.004998751078` (Batch 37)
- `2*C(D14, (D>=17)_even)`: `0.003569476896` (Batch 39)
- `2*C(D15, (D>=17)_odd)`: `0.005054902748` (Batch 41)
- **`2*C(D16, (D>=17)_even)`:** **`0.003656447754`** (**Batch 43**, down `4.24x` from `0.015519327990`)
- **Total `2*C(D <= 16, D >= 17)`:** **`0.036443114438`** (down **`5.60x`** from Batch 30's `0.204172419446`!).

---

## 4. Verification & Reproducibility Commands (`V`)

```powershell
D:\node.exe --max-old-space-size=16384 D:\yang-mills-wilson-audit\m153\mixed16_wp_hc_batch43.js
# Exit code: 0 | Runtime: 672.1s (12 workers) | Output: m153/mixed16_batch43_q30.json

py D:\yang-mills-wilson-audit\m153\mixed16_ledger_update_batch43.py
# Exit code: 0 | Pure Python stdlib Fraction + isqrt at S = 10^30
```
