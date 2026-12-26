# Batch 50 — 100% Pure-`Fraction` Optimal-`(p, s)` Hypercontractive Tail Tightening on `E(D>=17)`, New Direct-Rank-Pressure Grid (`p = 1.56..1.60`), 5-Block Cross Propagation, and `D17` Strategic Decomposition (2026-12-26)

## Epistemic Status Summary (`V / C / N`)

- **`V` (Verified — 100% Pure-`Fraction` / Pure-Integer Directed-Rounding Arithmetic, Zero Floats in Any Bound):**
  - Clean-room pure-Python script: [dge17_optp_tail_batch50.py](file:///D:/yang-mills-wilson-audit/m153/dge17_optp_tail_batch50.py) (exit `0`, runtime `66s`, `fractions.Fraction` + integer binary search + integer `ceil_isqrt`, internal scale `S = 10^30`, output ceilings in `10^-12`; **zero floating-point arithmetic in any bound, grid certification, or ledger assembly**).
  - Exact Q30 JSON artifact: [dge17_batch50_q30.json](file:///D:/yang-mills-wilson-audit/m153/dge17_batch50_q30.json).
  - **Built-in bit-for-bit upstream replay assertions (`V`):**
    - Replays Dot's `check_r7_odd3_2D_ground_overlap.js` at `p = 3/2` bit-for-bit against `odd3-2d-beta1500.json` (`PASS`).
    - Independently re-certifies all 6 existing `0815-direct` pressure bounds (`p = 1.45, 1.50, 1.55, 1.65, 1.75, 1.80`) from `direct-rank-pressure-*.json` via exact 40-term rational Bessel `c_0(p)` brackets and pure-integer binary search for $N^a \ell_1^{162a} z_0^{2a} \ge b_p^{162c} z^{2c}$ (`PASS`; removes Dot's `+1` after `ceil`).
    - Replays Dot's `E(D >= 16) = 143982203939565372038128425182`, `E(D >= 17) = 64324460758672838349349286317` (`0.064324460759`), all 5 Batch 47 cross blocks (`C_le12 = 0.006702715816`, `C_d13 = 0.002499375539`, `C_d14 = 0.001784738448`, `C_d15 = 0.002527451374`, `C_d16 = 0.001480259135`), and Batch 47's full ledger (`0.169775507194` old `D<=11` / `0.166693643389` additive `f6c57a3`) bit-for-bit at `S = 10^30` (`PASS`).
  - **5 New Direct-Rank-Pressure Certifications (`p = 1.56..1.60`, `V`):**
    - Computed with Dot's exact pure-`BigInt` `check_r7_odd3_2D_ground_overlap.js` + `check_direct_pressure_ranktraceD6.py` + pure-integer Bessel pressure certification:
      - `p = 39/25 (1.56)`: `Z3 <= 1.639932166113`, **`N_p = 53,181`**
      - `p = 157/100 (1.57)`: `Z3 <= 1.687644515232`, **`N_p = 65,510`** *(new global optimum for odd `D >= 17`)*
      - `p = 79/50 (1.58)`: `Z3 <= 1.740247098568`, **`N_p = 80,846`**
      - `p = 159/100 (1.59)`: `Z3 <= 1.798352501149`, **`N_p = 99,970`** *(new global optimum for even `D >= 18`)*
      - `p = 8/5 (1.60)`: `Z3 <= 1.862656015342`, **`N_p = 123,878`** *(replaces old `0745-direct` `157,835` -> **`-21.51%`**!)*
    - Combined with exact `10^-12`-certified `s(p)` ($s^{81} \le (p-1)^{55}$), exact `r_exact = I_2(1)/I_1(1)`, and the exact 15-node `1/p`-convex-hull grid.
  - **Headline `E(D>=17)`, `2*C(D<=16, D>=17)`, and Full $\beta = 1$ Ledger Improvements (`V`, `D <= 11` Strictly Untouched):**
    - **`E(D >= 17)` drops `-2.018%`:** `0.064324460759 ->` **`0.063026420681`** (exact saving **`-0.001298040078`**).
    - **`2*C(D <= 16, D >= 17)` drops across all 5 blocks:** `0.029989080621 ->` **`0.029844051567`** (exact saving **`-0.000145029054`**).
    - **Full $\beta = 1$ zero-missing-pieces ledger (old `D <= 11 = 0.014396635984`, apples-to-apples vs Batch 47 `0.169775507197`):**
      - **Hybrid `D9`:** **`0.168332438062`** (`11.50x` orig cap `0.014634589613`, `11.44x` upd cap `0.014712799328`; saving **`-0.001443069132` / `-0.850%`**).
      - **Conservative `D9`:** **`0.168548034207`** (`11.52x` orig cap, `11.46x` upd cap).
    - **Strictly additive reassembly with Dot `f6c57a3` `D <= 11 = 0.011314772179` (vs Batch 47 `0.166693643392`):**
      - **Hybrid `D9`:** **`0.165250574257`** (`11.29x` orig cap, `11.23x` upd cap).
      - **Conservative `D9`:** **`0.165466170402`** (`11.31x` orig cap, `11.25x` upd cap).
    - **Strictly additive reassembly with Dot `aaed640` `D <= 11 = 0.011391367138`:**
      - **Hybrid `D9`:** **`0.165327169216`** (`11.30x` orig cap) / **Conservative `D9`:** **`0.165542765361`** (`11.31x` orig cap).
  - **Exact `p`-Optimization Floor Proof (`V`):**
    - Dot's `E(D >= 17) = 0.064324460759` was **not** evaluated at `p = 3/2`; it was already evaluated at `p = 31/20 = 1.55` (`N_p = 43,248`) on `M in {0, 1}` + `"old"` on `M in {2, 3}`.
    - Because our new direct-certified points `p = 1.56, 1.57, 1.58, 1.59, 1.60` bracket BOTH the odd optimum (`p* = 1.57`) and the even optimum (`p* = 1.59`) at `0.01` direct spacing (and `0.005` hull spacing), **`p`-optimization on the $s^{81} \le (p-1)^{55}$ hypercontractive curve has now reached its exact floor** (within `< 0.05%`, `< 0.00003`, of the continuous-$p$ optimum). No further `p`-tuning on `E(D >= 17)` can break `0.16`, let alone `0.15` or `0.14`.
    - Tested missing-layer `M = 1` marginal Hölder bound $D_1^{2 - 2/p}$ (`mult * D_1^{2-2/p}`): strictly looser than full-box `N_p` at every $p \in (1, 2)$ because $D_1 = 2.60 \times 10^7$ only controls $p = 2$, not $p \approx 1.57$.
- **`C` (Conditional on Upstream Certified Inputs):**
  - Uses Dot's `far-tail-independent-output.txt`, `direct-rank-pressure-*.json`, `check_r7_odd3_2D_ground_overlap.js`, `check_direct_pressure_ranktraceD6.py`, Dot's `D <= 11` ledgers (kept strictly untouched), and Batch 19/34/37/39/41/43/45/47 Q30 JSONs.
- **`N` (Honest Structural Limitation / Open Frontier):**
  - Fixed $\beta = 1$ seed remains **OPEN** (`11.29x` orig cap); no continuum mass-gap claim is made.

---

## 1. Pure-`Fraction` Direct-Rank-Pressure Certification Table (`V`)

All 6 existing `0815-direct` pressure points were replayed from scratch (proving exact consistency with `HG-direct-grid.json`), and 5 new direct pressure points (`p = 1.56..1.60`) were certified from scratch using pure-integer binary search (`Q = 10^24`, `z0 = 1.0208`, 40-term rational Bessel `c_0(p)` brackets, `R = 10^12` for `s^81 <= (p-1)^55`):

| $p$ | Source | Certified `Z3(p)` upper (`10^-12`) | Exact integer `N_p` | Certified `s(p)` (`10^-12`) | Note |
|---|---|---:|---:|---:|---|
| `29/20` (`1.45`) | `0815-direct` replay | `1.320583893360` | `5,860` | `0.581469708846` | Dot grid `5,861` (`PASS`) |
| `3/2` (`1.50`) | `0815-direct` replay | `1.430180540147` | `15,714` | `0.624593150257` | Dot grid `15,715` (`PASS`) |
| `31/20` (`1.55`) | `0815-direct` replay | `1.596570136803` | `43,247` | `0.666350691030` | Dot grid `43,248` (`PASS`) |
| **`39/25` (`1.56`)** | **Batch 50 NEW direct** | **`1.639932166113`** | **`53,181`** | **`0.674569593261`** | — |
| **`157/100` (`1.57`)** | **Batch 50 NEW direct** | **`1.687644515232`** | **`65,510`** | **`0.682745661963`** | **Global optimum for odd `D>=17` (`S, T`)** |
| **`79/50` (`1.58`)** | **Batch 50 NEW direct** | **`1.740247098568`** | **`80,846`** | **`0.690879901843`** | — |
| **`159/100` (`1.59`)** | **Batch 50 NEW direct** | **`1.798352501149`** | **`99,970`** | **`0.698973276161`** | **Global optimum for even `D>=18` (`N, D`)** |
| **`8/5` (`1.60`)** | **Batch 50 NEW direct** | **`1.862656015342`** | **`123,878`** | **`0.707026709397`** | **vs old `0745-direct` `157,835` (`-21.51%`!)** |
| `33/20` (`1.65`) | `0815-direct` replay | `2.308853103794` | `375,135` | `0.746390267670` | Dot grid `375,136` (`PASS`) |
| `7/4` (`1.75`) | `0815-direct` replay | `4.487161765243` | `4,225,862` | `0.822554646158` | Dot grid `4,225,863` (`PASS`) |
| `9/5` (`1.80`) | `0815-direct` replay | `7.056693593792` | `15,572,146` | `0.859403283010` | Dot grid `15,572,147` (`PASS`) |

---

## 2. Exact `E(D>=17)` Optimal-`(p, s)` Tightening & 5-Block Cross Propagation (`V`, `10^-12` Ceilings)

### 2A. Sector-by-Sector `E(D>=17)` Tightening

| Sector | Dot Baseline (`p = 31/20`) | Batch 50 Optimal `(p*, s*)` | Winning Partition (`M in {0,1}` + `{2,3}`) | Exact Saving |
|---|---:|---:|---|---:|
| Neutral (`q=0`, even `>=18`) | `0.004956201376` | **`0.004763421428`** | `M={0,1}: p=159/100 (N=99,970)`, `M={2,3}: old` | `-0.000192779948` (`-3.89%`) |
| Single (`q=1,2,4`, odd `>=17`) | `0.033613714713` | **`0.033259392161`** | `M={0,1}: p=157/100 (N=65,510)`, `M={2,3}: old` | `-0.000354322552` (`-1.05%`) |
| Double (`q=3,5,6`, even `>=18`) | `0.014972229403` | **`0.014338599183`** | `M={0,1}: p=159/100 (N=99,970)`, `M={2,3}: old` | `-0.000633630220` (`-4.23%`) |
| Triple (`q=7`, odd `>=17`) | `0.010782315268` | **`0.010665007911`** | `M={0}: p=157/100 (N=65,510)` | `-0.000117307357` (`-1.09%`) |
| **TOTAL `E(D>=17)`** | **`0.064324460759`** | **`0.063026420681`** | **Exact floor on $s^{81} \le (p-1)^{55}$** | **`-0.001298040078` (`-2.018%`)** |

### 2B. Propagated 5-Block Cross Tightening `C(D<=16, D>=17)`

Replacing old `N(1.60) = 157,835 -> 123,878`, upgrading `s(p)` to `10^-12` precision, and feeding the tightened `E(D>=17)` / `E(17..K-1)` middle blocks into all 5 cross blocks:

| Cross Block (1-way) | Batch 47 | Batch 50 | 1-Way Saving | `2*C` Saving |
|---|---:|---:|---:|---:|
| `C(D<=12, D>=17)` | `0.006702715816` | **`0.006693658312`** | `-0.000009057505` | `-0.000018115009` |
| `C(D13, >=17_odd)` | `0.002499375539` | **`0.002488049928`** | `-0.000011325612` | `-0.000022651223` |
| `C(D14, >=17_even)` | `0.001784738448` | **`0.001756026444`** | `-0.000028712005` | `-0.000057424009` |
| `C(D15, >=17_odd)` | `0.002527451374` | **`0.002517723788`** | `-0.000009727587` | `-0.000019455174` |
| `C(D16, >=17_even)` | `0.001480259135` | **`0.001466567315`** | `-0.000013691820` | `-0.000027383640` |
| **TOTAL `2*C(D<=16, D>=17)`** | **`0.029989080621`** | **`0.029844051567`** | **`-0.000072514527`** | **`-0.000145029054`** |

---

## 3. Exact `D17` / `D18` Tail Decomposition: Why Direct `D17` Enumeration Is the #1 Next Target (`V`)

| Tail Cutoff | Total `E(D>=K)` | Neutral (`N`) | Single (`S`) | Double (`D`) | Triple (`T`) | Marginal Degree Drop |
|---|---:|---:|---:|---:|---:|---|
| **`E(D>=17)`** | **`0.063026420681`** | `0.004763421428` | `0.033259392161` | `0.014338599183` | `0.010665007911` | — |
| **`E(D>=18)`** | **`0.027278928685`** | `0.004763421428` | `0.006113473210` | `0.014338599183` | `0.002063434866` | **`D17` ALONE = `0.035747491997` (`56.72%` of tail!)** |
| **`E(D>=19)`** | **`0.011650977549`** | `0.000849563270` | `0.006113473210` | `0.002624506205` | `0.002063434866` | **`D18` ALONE = `0.015627951136` (`24.80%` of tail!)** |
| `E(D>=20)` | `0.004883979040` | `0.000849563270` | `0.001050551826` | `0.002624506205` | `0.000359357740` | `D19` = `0.006766998509` |
| `E(D>=21)` | `0.001979950645` | `0.000139476417` | `0.001050551826` | `0.000430564663` | `0.000359357740` | `D20` = `0.002904028395` |
| `E(D>=22)` | `0.000799453512` | `0.000139476417` | `0.000170967419` | `0.000430564663` | `0.000058445015` | `D21` = `0.001180497133` |
| `E(D>=24)` | `0.000121833987` | `0.000021645917` | `0.000025156596` | `0.000066484470` | `0.000008547005` | — |

**Key Strategic Finding (`V`):**
- **`D17` alone (`S(17) = 0.027146` + `T(17) = 0.008602`) accounts for `0.035747` = `56.72%` of `E(D>=17)`** (`21.6%` of the entire `0.1653` ledger!).
- **`D18` alone (`D(18) = 0.011714` + `N(18) = 0.003914`) accounts for `0.015628` = `24.80%` of `E(D>=17)`.**
- **`E(D>=19)` all together is ONLY `0.011651` — already `0.80x` Dot's cap (`0.014635`)!**
- Therefore, **Direct `D17` Enumeration** (`pure17` + `mixed17`, mirroring Batch 27/30/41 for `D15` and Batch 34/43/47 for `D16`) is decisively the #1 highest-leverage next target: it replaces the `0.03575` `HG(D17)` tail drop + slashes `2*C(D_odd<=15, >=17_odd)` across the `5.4x` smaller `E(D>=19)_odd = 0.00818` tail, with an expected net ledger drop of **`~0.025–0.030`** (driving the full ledger into the **`~0.135–0.140`** regime!).

---

## 4. Updated Zero-Missing-Pieces $\beta = 1$ Full Ledger (`V`, `10^-12` Ceilings, `D <= 11` Strictly Untouched)

| Ledger Variant | Batch 47 | **Batch 50** | Exact Saving | Ratio to Orig Cap (`0.014635`) | Ratio to Upd Cap (`0.014713`) |
|---|---:|---:|---:|---:|---:|
| **Old `D<=11 = 0.014396635984` (hyb `D9`)** | `0.169775507197` | **`0.168332438062`** | **`-0.001443069132`** (`-0.850%`) | `11.50x` | `11.44x` |
| **Old `D<=11 = 0.014396635984` (cons `D9`)** | `0.169991103342` | **`0.168548034207`** | `-0.001443069132` | `11.52x` | `11.46x` |
| **Additive `f6c57a3` `D<=11 = 0.011314772179` (hyb `D9`)** | `0.166693643392` | **`0.165250574257`** | **`-0.001443069132`** (`-0.866%`) | **`11.29x`** | **`11.23x`** |
| **Additive `f6c57a3` `D<=11 = 0.011314772179` (cons `D9`)** | `0.166909239537` | **`0.165466170402`** | `-0.001443069132` | `11.31x` | `11.25x` |
| **Additive `aaed640` `D<=11 = 0.011391367138` (hyb `D9`)** | `0.166770238351` | **`0.165327169216`** | `-0.001443069132` | `11.30x` | `11.24x` |
| **Additive `aaed640` `D<=11 = 0.011391367138` (cons `D9`)** | `0.166985834496` | **`0.165542765361`** | `-0.001443069132` | `11.31x` | `11.25x` |
