# Batch 45 — 100% Pure `BigInt`/`Fraction` Centered $W^{(p)}$ Direct Gauge-Tree HC Cross on `D3..D12 × D>=17` and `0.1849` (`0.1819` Additive with `aaed640`) Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-26)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — Clean-Room Exhaustive Enumeration & 100% Pure `BigInt` / Exact `Fraction` Directed-Rounding Arithmetic):**
  - Clean-room 12-thread `D3..D12` $W^{(p)}$ engine: [d3_d12_wp_hc_batch45.js](file:///D:/yang-mills-wilson-audit/m153/d3_d12_wp_hc_batch45.js) (`2.6s` on `D:\node.exe --max-old-space-size=16384` with `12` Node.js `worker_threads`, exit `0`, exact `BigInt` scale `Q = 10^30`, upward ceilings `ce(a, b) = (a + b - 1n) / b`, integer `isqrtCeil`, final ceilings in `10^-12`; **zero floating-point arithmetic in any bound**).
  - Clean-room Q30 `Fraction` ledger reassembly script: [d3_d12_ledger_update_batch45.py](file:///D:/yang-mills-wilson-audit/m153/d3_d12_ledger_update_batch45.py) (exit `0`, pure Python stdlib `fractions.Fraction` + `math.isqrt` at `S = 10^30`, **zero floating-point arithmetic in any bound**), reading exact Q30 JSON [d3_d12_batch45_q30.json](file:///D:/yang-mills-wilson-audit/m153/d3_d12_batch45_q30.json).
  - **Built-in clean-room census & regression checks (`V`):**
    - Simple loops `L[3..11]` (`27, 81, 324, 972, 4536, 18387, 65088, 228744, 780192`) and `even[12]` (`5,769` base orbits) — **exact match** with Batch 43.
    - Exact exhaustive `D3..D12` census across all pure + mixed spin networks (all odd-cores `oc in {0, 3..12}`): **`10,988`** symmetry orbits, **`11,978,658`** supports, **`15,491,574`** SU(2) intertwiner modes (`maxLabel = 4` at `D12`, `D3..D8` modes `(27), (81), (324), (729, 702), (7047), (12636, 20898)` **exact match** with Batch 40 Vector 3 clean-room Python reference; `D3, D4, D5, D6, D9_T` $P_0$ **exact match** to `1e-12` with Dot's `actual-low-pin.json.out`).
    - Exact integer HC guard $s^{81} \le (p - 1)^{55}$ asserted in both JS and Python on all `9` direct pressure-certified points (`1.42, 29/20, 3/2, 31/20, 1.6, 33/20, 1.7, 7/4, 9/5`).
    - Bit-for-bit `10^30` replay of Dot's `E(D >= 16)` (`143982203939565372038128425182`), `E(D >= 17)` (`0.064324460759`), and Batch 43's full ledger baseline (`0.190653094517` vs `0.190653094516`, `+1e-12` conservative ceiling promotion).
  - **Headline `2*C(D3..D12, D>=17)` Cross (`1.43x` Cut vs Batch 34/43):**
    - **`C(D<=12, D>=17) <= 0.006702715816`** (1-way), **`2*C(D<=12, D>=17) <= 0.013405431632`** (down **`-0.005758104329`** from Batch 34/43's `0.019163535960`), with **every sector winning at directly pressure-certified `p = 31/20`** (`s = 6663/10000`, `N_p = 43248`):
      - Neutral (`q=0`, $d_q=18$): `0.002000162336 -> 0.001503494866` (**`1.33x` cut**, via exact $W_{N,\text{raw}}^{(p)} + A_{\text{lo}}$ Cauchy-Schwarz; self-contained Minkowski without $A_{\text{lo}}$ gives `0.002070966556`, standard $2V^{(p)}+2V^{(1)}$ gives `0.003382715511`).
      - Single (`q=1,2,4`, $d_q=17$): `0.005766891921 -> 0.003963058652` (**`1.46x` cut**).
      - Double (`q=3,5,6`, $d_q=18$): `0.001424679358 -> 0.000919304901` (**`1.55x` cut**).
      - Triple (`q=7`, $d_q=17$): `0.000390034367 -> 0.000316857398` (**`1.23x` cut**).
    - Total 5-block high-low cross `2*C(D<=16, D>=17)`: **`0.030685010110`** (down **`6.65x`** from Batch 30's `0.204172419446`).
  - **Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger (`D <= 11` Strictly Untouched):**
    - **With old `D <= 11 = 0.014396635984` (apples-to-apples vs Batch 43 `0.190653094516`):**
      - **Hybrid `D9`:** **`0.184894990189`** (`12.63x` orig cap `0.014634589613`, `12.57x` upd cap `0.014712799328`; saving **`-0.005758104328` / `-3.02%`** vs Batch 43; **`-89.33%`** vs Batch 15 `1.733382672259`).
      - **Conservative `D9`:** **`0.185110586334`** (`12.65x` orig cap, `12.58x` upd cap).
      - *(Self-contained Minkowski Neutral, zero $A_{\text{lo}}$ dependence: `0.186029933568` hyb `D9`.)*
    - **Conditional additive reassembly with Dot's `aaed640` `D <= 11 = 0.011391367138`:**
      - **Hybrid `D9`:** **`0.181889721343`** (`12.43x` orig cap `0.014634589613`, `12.36x` upd cap `0.014712799328`).
      - **Conservative `D9`:** **`0.182105317488`** (`12.44x` orig cap, `12.38x` upd cap).
      - *(Self-contained Minkowski Neutral, zero $A_{\text{lo}}$ dependence: `0.183024664722` hyb `D9`.)*
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's directly pressure-certified hypercontractive points (`0745-direct` and `0815-direct` `HG-direct-grid.json`), Dot's `A_lo = 0.117410` (same certified constant used in Batch 34) for the Neutral Cauchy-Schwarz bound, Dot's `far-tail-independent-output.txt` + `HG-grid.json` for `D >= 17`, Dot's `08:15` (and conditional `aaed640`) `D <= 11` ledger (kept strictly untouched), Batch 19 `pure12`, Batch 34 `D16`, Batch 37 `D13`, Batch 39 `D14`, Batch 41 `D15`, and Batch 43 `D16`.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - All 5 blocks of `2*C(D<=16, D>=17)` now use exact $W^{(p)}$ Gauge-Tree HC (`0.030685` total, `16.6%` of the ledger). The remaining `83.4%` of the ledger is dominated by `E(D>=17) = 0.064324`, `D16_INC = 0.032721`, `D15_INC = 0.017340`, `D14_INC = 0.012667`, and `D<=11 = 0.014397` (`0.011391` `aaed640`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## 1. Exact $W^{(p)}$ Direct Gauge-Tree HC Cross on `D3..D12 × D>=17` (`V`/`C`)

By Parseval + Gauge-Tree Poisson Hypercontractivity ($p \in (1, 2]$, $s^{81} \le (p-1)^{55}$, $N_p \ge \|\mu\|_p^2$, $r = r_1(1) < s$), for $d_q = K + \mathbf{1}[K \not\equiv \operatorname{pc}(q) \pmod 2]$ ($d_q = 18$ even, $d_q = 17$ odd at $K = 17$):
- **Non-neutral ($\operatorname{pc} \in \{1, 2, 3\}$, exact zero mean $m_a = 0$ by $\mathbb{Z}_2^3$ center symmetry):**
  $$C(D_{d,\operatorname{pc}}, (D \ge K)_{\operatorname{pc}}) \le W_{d,\operatorname{pc}}^{(p)} \cdot N_p \cdot (r/s)^{d_q}, \qquad W_{d,\operatorname{pc}}^{(p)} = \sum_{a \in D_{d,\operatorname{pc}}} \lambda_a V_a^{(p)}.$$
- **Neutral ($\operatorname{pc} = 0$, $q = 0$, $d \in \{4, 6, 8, 10, 12\}$):** By Lyapunov ($p \le 2$) and Cauchy-Schwarz under $\mu_p$,
  $$\big(\mathbb{E}_{\mu_p}[|\varphi_a - m_a|^p]\big)^{2/p} \le \mathbb{E}_{\mu_p}[(\varphi_a - m_a)^2] = \mathbb{E}_{\mu_p}[\varphi_a^2] - 2 m_a \mathbb{E}_{\mu_p}[\varphi_a] + m_a^2 \le V_a^{(p)} + 2 |m_a| \sqrt{V_a^{(p)}} + m_a^2.$$
  Summing over $a \in D_{\le 12, 0}$ with positive weights $\lambda_a$ and applying Cauchy-Schwarz with Dot's certified $A_{\text{lo}} = 0.117410 \ge \sum_{a \in D_{\le 12, 0}} \lambda_a m_a^2$ yields the exact centered weight:
  $$W_N^{(p,\text{CS})} = W_{N,\text{raw}}^{(p)} + A_{\text{lo}} + 2 \sqrt{W_{N,\text{raw}}^{(p)} \cdot A_{\text{lo}}}, \qquad W_{N,\text{raw}}^{(p)} = \sum_{a \in D_{\le 12, 0}} \lambda_a V_a^{(p)},$$
  which replaces Batch 34's $p = 2$ weight `P2_12[0]` with exact $p = 31/20$ local-smoothing $V_a^{(p)}$ (with exact theta/bridge split modes). We also compute the self-contained per-degree Minkowski bound $W_{d,0}^{(p,\text{mink})} = \sum \lambda_a (\sqrt{V_a^{(p)}} + \mu_a)^2$ (zero $A_{\text{lo}}$ dependence) and standard $W_{d,0}^{(p,\text{std})} = \sum \lambda_a (2 V_a^{(p)} + 2 V_a^{(1)})$.

### 1A. Per-Degree & Per-Sector Breakdown (One-Way Directed Ceilings at `S = 10^30`, `ceil12`)

| Sector | Degree | Orbits | Supports | Modes | Batch 45 `W^(p)` HC (`p=31/20`) | Sector PSD | **Batch 45 Best** | Batch 34/43 | Cut |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Neutral (`q=0`, $d_q=18$)** | `D4..D12` | `2,889` | `2,876,769` | `3,665,250` | **`0.001503494866`** *(`W_raw+A_lo CS`)* | — | **`0.001503494866`** | `0.002000162336` | **`1.33x`** |
| **Single (`q=1,2,4`, $d_q=17$)** | `D3` | `1` | `27` | `27` | `0.000655892071` | `0.013222917856` | `0.000655892071` | — | — |
| | `D5` | `1` | `324` | `324` | `0.000454084772` | `0.002909853706` | `0.000454084772` | — | — |
| | `D7` | `14` | `6,723` | `7,047` | `0.000832876707` | `0.003619009621` | `0.000832876707` | — | — |
| | `D9` | `134` | `103,959` | `116,433` | `0.000870214811` | `0.003288001887` | `0.000870214811` | — | — |
| | `D11` | `1,707` | `1,800,954` | `2,235,924` | `0.001149990293` | `0.003893364550` | `0.001149990293` | — | — |
| *Single Subtotal* | `D3..D11` | `1,857` | `1,911,987` | `2,359,755` | **`0.003963058652`** | `0.026933147620` | **`0.003963058652`** | `0.005766891921` | **`1.46x`** |
| **Double (`q=3,5,6`, $d_q=18$)** | `D6` | `4` | `621` | `702` | `0.000122390804` | `0.000827732501` | `0.000122390804` | — | — |
| | `D8` | `26` | `18,954` | `20,898` | `0.000171632404` | `0.000545122744` | `0.000171632404` | — | — |
| | `D10` | `349` | `343,683` | `406,458` | `0.000251517655` | `0.001985969391` | `0.000251517655` | — | — |
| | `D12` | `5,472` | `6,401,619` | `8,501,436` | `0.000373764040` | `0.002428607752` | `0.000373764040` | — | — |
| *Double Subtotal* | `D6..D12` | `5,851` | `6,764,877` | `8,929,494` | **`0.000919304901`** | `0.005787432388` | **`0.000919304901`** | `0.001424679358` | **`1.55x`** |
| **Triple (`q=7`, $d_q=17$)** | `D9` | `30` | `18,891` | `22,077` | `0.000129333403` | `0.000829837334` | `0.000129333403` | — | — |
| | `D11` | `361` | `406,134` | `514,998` | `0.000187523996` | `0.000447592822` | `0.000187523996` | — | — |
| *Triple Subtotal* | `D9..D11` | `391` | `425,025` | `537,075` | **`0.000316857398`** | `0.001277430156` | **`0.000316857398`** | `0.000390034367` | **`1.23x`** |
| **TOTAL `C(D<=12, >=17)`** | **`D3..D12`** | **`10,988`** | **`11,978,658`** | **`15,491,574`** | **`0.006702715816`** | — | **`0.006702715816`** | **`0.009581767980`** | **`1.43x`** |

- **`2*C(D<=12, D>=17)`:** **`0.013405431632`** (down **`-0.005758104329`** from Batch 34/43's `0.019163535960`).
- **Self-contained Minkowski Neutral alternative (zero $A_{\text{lo}}$ dependence):** `C_N = 0.002070966556`, giving `C(D<=12, >=17) = 0.007270187506`, `2*C = 0.014540375011` (still `-0.004623160949` below Batch 34/43!).

---

## 2. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger (`V`/`C`/`N`)

`D <= 11` is kept **strictly untouched**. Both the apples-to-apples old `D <= 11 = 0.014396635984` total and the conditional additive reassembly with Dot's `aaed640` `D <= 11 = 0.011391367138` are reported below:

| Piece | Batch 43 (`10^-12` ceil) | **Batch 45 (`10^-12` ceil)** | Change | Status |
|---|---:|---:|---:|---|
| `D <= 11` (Dot 08:15 provisional, **UNTOUCHED**) | `0.014396635984` | `0.014396635984` | `0` | `C` |
| `D12` (`mixed12` + `pure12` B19) | `0.006565110470` | `0.006565110470` | `0` | `V`/`C` |
| `D13` (`pure13` B17 + `mixed13` B37, hyb `D9`) | `0.006195885608` | `0.006195885608` | `0` | `V`/`C` |
| `D14` (`pure14` B22 + `mixed14` B39) | `0.012666838750` | `0.012666838750` | `0` | `V`/`C` |
| `D15` (`pure15` B30 + `mixed15` B41, hyb `D9`) | `0.017339943811` | `0.017339943811` | `0` | `V`/`C` |
| `D16` (B34 + B39 `D14` prop + B43 `D4` direct) | `0.032721104697` | `0.032721104697` | `0` | `V`/`C` |
| **Subtotal `E(D <= 16)` (old `D<=11`, hyb `D9`)** | `0.089885519320` | `0.089885519320` | `0` | — |
| `E(D >= 17)` (Dot `HG` tail, exact replay) | `0.064324460759` | `0.064324460759` | `0` | `V` replay / `C` upstream |
| **`2 * C(D <= 16, D >= 17)` (5-block $W^{(p)}$ HC)** | `0.036443114438` | **`0.030685010110`** | **`-0.005758104329`** | **`V`/`C`** |
| **FULL TOTAL — OLD `D<=11` (hyb `D9`)** | **`0.190653094516`** | **`0.184894990189`** | **`-0.005758104328` (`-3.02%`)** | **`12.63x` orig cap / `12.57x` upd cap** |
| **FULL TOTAL — OLD `D<=11` (cons `D9`)** | **`0.190868690661`** | **`0.185110586334`** | **`-0.005758104328` (`-3.02%`)** | **`12.65x` orig cap / `12.58x` upd cap** |
| **CONDITIONAL ADDITIVE + `aaed640` `D<=11` (hyb `D9`)** | `0.187647825670` | **`0.181889721343`** | **`-0.005758104328`** | **`12.43x` orig cap / `12.36x` upd cap** |
| **CONDITIONAL ADDITIVE + `aaed640` `D<=11` (cons `D9`)** | `0.187863421815` | **`0.182105317488`** | **`-0.005758104328`** | **`12.44x` orig cap / `12.38x` upd cap** |

- Original Dot cap: `0.014634589613` | Updated conditional Dot cap: `0.014712799328` | Cumulative cut vs Batch 15 (`1.733382672259`): **`-89.33%`** (old `D<=11`) / **`-89.51%`** (additive `aaed640`).

### Five-Block `2*C(D <= 16, D >= 17)` Breakdown (All 5 Blocks Now $W^{(p)}$ HC)

- **`2*C(D <= 12, D >= 17)`:** **`0.013405431632`** (**Batch 45**, down `1.43x` from `0.019163535960`)
- `2*C(D13, (D>=17)_odd)`: `0.004998751078` (Batch 37)
- `2*C(D14, (D>=17)_even)`: `0.003569476896` (Batch 39)
- `2*C(D15, (D>=17)_odd)`: `0.005054902750` (Batch 41)
- `2*C(D16, (D>=17)_even)`: `0.003656447754` (Batch 43)
- **Total `2*C(D <= 16, D >= 17)`:** **`0.030685010110`** (down **`6.65x`** from Batch 30's `0.204172419446`!).

---

## 3. Verification & Reproducibility Commands (`V`)

```powershell
D:\node.exe --max-old-space-size=16384 D:\yang-mills-wilson-audit\m153\d3_d12_wp_hc_batch45.js
# Exit code: 0 | Runtime: 2.6s (12 workers) | Output: m153/d3_d12_batch45_q30.json

py D:\yang-mills-wilson-audit\m153\d3_d12_ledger_update_batch45.py
# Exit code: 0 | Pure Python stdlib Fraction + isqrt at S = 10^30
```
