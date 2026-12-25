# Batch 15 — Directed-Rounding `D13–D21` Self/Crosses, `D<=21 × D>=22` Crosses, and First Zero-Missing-Pieces $\beta = 1$ Ledger (2026-12-25)

## Epistemic Status Summary

- **Proved / Exact Directed-Rounding Arithmetic (`V` on code + exact `Fraction`/`ceil_isqrt`; `C` on Dot's upstream `HG-grid.json`, `far-tail-independent-output.txt`, and `D<=11` / `mixed12` caps):**
  - Clean-room script: [d13_to_d21_and_highlow_cross.py](file:///D:/yang-mills-wilson-audit/m153/d13_to_d21_and_highlow_cross.py) (exact `Fraction` + integer `ceil_isqrt` at scale `S = 10^30`, output ceilings in `10^-12`).
  - **Bit-for-bit exact integer match** with Dot's `HG-stratified-far-self-amgm-final.json` at `10^30`:
    - `D >= 22` self: `801487030102303432353399161` (`ceil12 = 0.000801487031`)
    - `D >= 13` self: `1370834110815065062549242180720` (`ceil12 = 1.370834110816`)
  - **First complete, ZERO-MISSING-PIECES $\beta = 1$ full covariance upper bound:**
    - Method A (split `D<=12` / `D13..21` / `D>=22`): **`1.800465710591`** (`123.03x` Dot's cap `0.014634589613`).
    - Method B (unified `D>=13` HG block + `2*C(D<=12, D>=13)`): **`1.733382672259`** (`118.44x` Dot's cap `0.014634589613`, overage `+1.718748082646`).
- **Key Negative / Structural Finding (Real Result):**
  - Using Dot's current hypercontractive (`HG`) + density-mark strata, `D13–D21` alone contributes **`1.368092844236`** (`93.5x` the whole cap, dominated by `D13 = 0.6599`, `D14 = 0.3456`, `D15 = 0.1696`).
  - Furthermore, **even if `D <= 21` were somehow shrunk all the way down to Dot's cap `0.014634589613`**, the pure-PSD high-low cross `2 * C(cap, D >= 22)` alone is **`0.006849652186`** (`46.8%` of the entire cap!), and `E(D>=22) + 2*C(cap, D>=22) = 0.007651139216` (`52.3%` of the cap). Thus closing $\beta = 1$ requires both direct tightening of `D13–D21` (by ~`100–500x`) and direct non-PSD low×high cross bounds (or pushing the `HG` cutoff to `K >= 26`).
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

---

## 1. Individual Degree Self Bounds `D13–D21` (`10^-12` Directed Ceilings)

| Degree | Neutral (`q=0`) | Single (`q=1,2,4`) | Double (`q=3,5,6`) | Triple (`q=7`) | **Total `E(d)`** |
|---|---:|---:|---:|---:|---:|
| `D13` | `0.000000000000` | `0.526094992250` | `0.000000000000` | `0.133759840647` | **`0.659854832896`** |
| `D14` | `0.100936414169` | `0.000000000000` | `0.244642609754` | `0.000000000000` | **`0.345579023923`** |
| `D15` | `0.000000000000` | `0.132649166586` | `0.000000000000` | `0.036971929574` | **`0.169621096159`** |
| `D16` | `0.020634967901` | `0.000000000000` | `0.057945165758` | `0.000000000000` | **`0.078580133658`** |
| `D17` | `0.000000000000` | `0.026561359293` | `0.000000000000` | `0.008501164924` | **`0.035062524217`** |
| `D18` | `0.003911722066` | `0.000000000000` | `0.011842124340` | `0.000000000000` | **`0.015753846405`** |
| `D19` | `0.000000000000` | `0.005302281936` | `0.000000000000` | `0.001808475477` | **`0.007110757413`** |
| `D20` | `0.000708824883` | `0.000000000000` | `0.002200135150` | `0.000000000000` | **`0.002908960032`** |
| `D21` | `0.000000000000` | `0.000879103342` | `0.000000000000` | `0.000301546989` | **`0.001180650331`** |

---

## 2. Combined `D13–D21` Block (Self + All Internal Crosses `13 <= d < d' <= 21`)

Within a fixed-$p$ AM-GM hypercontractive (`HG`) block, all internal cross terms `D_d × D_{d'}` are already included in the single quadratic sum:
- **Combined `E(D13..D21)`:** **`1.368092844236`** (`2.51x` tighter than naive pairwise PSD `3.437273326757`).
  - Neutral (`q=0`): `0.130285930556`
  - Single (`q=1,2,4`): `0.725095286351`
  - Double (`q=3,5,6`): `0.322796369634`
  - Triple (`q=7`): `0.189915257696`

---

## 3. Cross Terms (One-Way, Exact Directed `10^-12` Ceilings)

| Cross (one-way) | Value | Method |
|---|---:|---|
| `C(D<=12, D13..D21)` | **`0.170481502902`** | Exact integer `ceil_isqrt` PSD (`E(D<=12) = 0.021244130436`) |
| `C(D<=12, D>=22)` | **`0.004126365836`** | Exact integer `ceil_isqrt` PSD |
| `C(D13..D21, D>=22)` | **`0.030555755708`** | Sector-by-sector (`q=0..7`) exact `ceil_isqrt` PSD |
| **`C(D<=21, D>=22)` TOTAL** | **`0.034682121543`** | Sum of `C(D<=12, D>=22) + C(D13..21, D>=22)` (`2*C = 0.069364243086`) |
| *(Compare: `C(D<=12, D>=13)` unified)* | `0.170652215504` | Exact `ceil_isqrt` PSD against unified `D>=13` HG block |

---

## 4. Complete $\beta = 1$ Full Ledger (ZERO Missing Pieces) vs. Cap `0.014634589613`

| Piece | Value | Notes |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | Dot owns `D <= 11` |
| `D12 mixed12` (Batch 5–8 complete 08:15 assembly) | `0.003401670976` | Complete `mixed12` self + lower crosses |
| `D12 pure12` (Batch 12 directed-rounding) | `0.003445823476` | Complete `pure12` self + `D4/D6/D8/D10/mixed12` |
| `D13–D21` (self + all internal crosses) | `1.368092844236` | Combined HG/density-mark block |
| `2 * C(D<=12, D13..D21)` | `0.340963005803` | Exact directed PSD |
| `D >= 22` (all-label high self) | `0.000801487031` | Exact `ceil12` of Dot's `HG` tail |
| `2 * C(D<=21, D>=22)` | `0.069364243086` | `2 * (0.004126365836 + 0.030555755708)` |
| **FULL TOTAL (Method A, split at 21/22)** | **`1.800465710591`** | **`123.03x` cap (0 pieces missing)** |
| **FULL TOTAL (Method B, unified `D>=13` HG)** | **`1.733382672259`** | **`118.44x` cap (`+1.718748082646` over cap; 0 pieces missing)** |

---

## 5. Cutoff Sensitivity: High-Tail Bottleneck `E(D>=K) + 2*sqrt(CAP * E(D>=K))`

Even assuming an idealized `D < K` bound already at Dot's cap `0.014634589613`, pure PSD against the `HG` tail `D >= K` costs:

| Cutoff `K` | `E(D>=K)` | `2 * C(cap, D>=K)` | `E(D>=K) + 2*C` | Share of Cap |
|---:|---:|---:|---:|---:|
| `18` | `0.028513637974` | `0.040855128938` | `0.069368766911` | `474.0%` |
| `20` | `0.004900755148` | `0.016937596097` | `0.021838351245` | `149.2%` |
| `22` | `0.000801487031` | `0.006849652186` | `0.007651139216` | `52.3%` |
| `24` | `0.000121869977` | `0.002670967687` | `0.002792837663` | `19.1%` |
| `26` | `0.000017611099` | `0.001015344659` | `0.001032955758` | `7.1%` |
| `27` | `0.000006467964` | `0.000615324295` | `0.000621792259` | `4.2%` |
