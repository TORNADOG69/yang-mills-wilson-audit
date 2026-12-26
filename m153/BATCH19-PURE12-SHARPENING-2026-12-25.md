# Batch 19 — Sharpening `D12 pure12` Directed-Rounding Upper Bound (2026-12-25)

## Epistemic Status Summary (`V` / `C` / `N`)

- **`V` (Verified locally, exact `BigInt` directed rounding `Q = 10^30`, ceilings to `10^-12`):**
  - Standalone script [pure12_sharpen_batch19.js](file:///D:/yang-mills-wilson-audit/m153/pure12_sharpen_batch19.js) (`103.7s` on `D:\node.exe`, exit `0`, `missing_spectra = 0`, `maxg = 10561`, all assertions passed).
  - Exact bit-for-bit reproduction of Dot's S/T-smoothed `pure12_nonsimple x D6` (`q = 0, 3`) `10^30` numerators from `2026-12-25-r7-odd3-D12-pure-direct-smoothed-low46.md`:
    - `q = 0`: `simple6 = 60343682222803254941083622` (`0.000060343683`), `wind6 = 2392046225612394042458274` (`0.000002392047`), `better = 39004 / 1460160`.
    - `q = 3`: `simple6 = 2110635535078943750877882` (`0.000002110636`), `wind6 = 4469788512847444292268034` (`0.000004469789`), `better = 4797 / 1026792`.
  - Exact bit-for-bit reproduction of Dot's `pure12_simple x D8_nonsimple` (`q = 0`: `0.000014742403`, `q = 3`: `0.000001594092`) and `pure12_simple x D10_nonsimple` (`q = 0`: `0.000014662807`, `q = 3`: `0.000002965662`), as well as all Batch 12 `pure12` self bounds (`P12_N = 0.000225858376`, `P12_D = 0.000062421851`, `P12_TOT = 0.000288280226`).
  - New exact S/T-smoothed (`smoothTable + capSmooth + sameRaw`) direct bounds on `pure12_simple x D4` (`q = 0`), `pure12_nonsimple x D4` (`q = 0`), and `pure12_simple x D6` (`q = 0, 3`), combined with per-component `min(smoothed_direct, PSD)`.
  - New exact `C(pure12, D10)` tightenings via column-grouped `pure10_N` (`s10` direct + `ns10` PSD) and sector-split `mixed10` PSD (`N` and `D` separately).
- **`C` (Conditional on Dot's upstream 2D/3D transfer spectra & `08:15` sector self caps):**
  - Upstream sector self caps: `E4_N`, `E6` component ledger (`E6_s_N`, `E6_w_N`, `E6_adj_N`, `E6_s_D`, `E6_w_D`), `E8` component ledger (`E8_N`, `E8_s_D`, `E8_F35_D`, `E8_pure_D`, `E8_mixed_D`, `E8_D`), `E10` (`E10_s`, `E10_ns`, `E10_mixed_N = 0.000084613196`, `E10_mixed_D = 0.000051247680` summing to `0.000135860876` from `2026-12-25-r7-odd3-D12-mixed-0815-member-two-sided-native.md`), and `E_mixed12_N / E_mixed12_D`.
- **`N` (Not done / Open):**
  - `pure12` self (`0.000288280226`), `C(pure12, D8)` (`0.000214258589`), and `C(pure12, mixed12)` (`0.000365863624`) remain at Batch 12 levels; `D13–D21` and `D<=21 x D>=22` crosses remain open. Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

---

## 1. Exact S/T-Smoothed Low-Degree Crosses (`D4` and `D6`)

### 1A. `C(pure12, D4)` (`q = 0` only; `E4_N = 0.000751942676`)

| Block | S/T Smoothed (`10^-12`) | Raw (`10^-12`) | Component PSD (`10^-12`) | `min(smooth, PSD)` | `better / cnt` |
|---|---:|---:|---:|---:|---:|
| `pure12_simple x D4` | `0.000016122746` | `0.000019649130` | `0.000033303773` | **`0.000016122746`** (smooth) | `783 / 40,419` |
| `pure12_nonsimple x D4` | `0.000481387800` | `0.000533922104` | `0.000383357607` | **`0.000383357607`** (PSD) | `2,209 / 168,480` |
| **Total `C(pure12, D4)`** | — | — | Whole PSD `0.000412107451` | **`0.000399480352`** | **1-way saving: `0.000012627099`** |

### 1B. `C(pure12, D6)` (`q = 0` and `q = 3`)

| Sector | Block | S/T Smoothed (`10^-12`) | Component PSD (`10^-12`) | `min(smooth, PSD)` | Status / Notes |
|---|---|---:|---:|---:|---|
| `q = 0` | `s12 x simple6` | `0.000002660564` | `0.000012394258` | **`0.000002660564`** (smooth) | `V` (`E6_s_N = 0.000104145124`) |
| `q = 0` | `s12 x wind6` (`3+3`) | `0.000000150598` | `0.000002500013` | **`0.000000150598`** (smooth) | `V` (`E6_w_N = 0.000004237231009`) |
| `q = 0` | `ns12 x simple6` | `0.000060343683` | `0.000142669517` | **`0.000060343683`** (smooth) | `V` bit-for-bit match to Dot (`60343682222803254941083622`) |
| `q = 0` | `ns12 x wind6` (`3+3`) | `0.000002392047` | `0.000028777482` | **`0.000002392047`** (smooth) | `V` bit-for-bit match to Dot (`2392046225612394042458274`) |
| `q = 0` | `pure12 x adj6` | — | `0.000004853783` | **`0.000004853783`** (PSD) | `C` (`E6_adj_N = 0.000000104309652`) |
| **`q = 0` Subtotal** | **`C(pure12_N, D6_N)`** | — | Whole PSD `0.000164021360` | **`0.000070400673`** | **2.33x tighter than Batch 12** |
| `q = 3` | `s12 x simple6` | `0.000000211122` | `0.000004669283` | **`0.000000211122`** (smooth) | `V` (`E6_s_D = 0.000017687493`) |
| `q = 3` | `s12 x wind6` (`3+3`) | `0.000000299306` | `0.000004618194` | **`0.000000299306`** (smooth) | `V` (`E6_w_D = 0.000017302554`) |
| `q = 3` | `ns12 x simple6` | `0.000002110636` | `0.000030159248` | **`0.000002110636`** (smooth) | `V` bit-for-bit match to Dot (`2110635535078943750877882`) |
| `q = 3` | `ns12 x wind6` (`3+3`) | `0.000004469789` | `0.000029829259` | **`0.000004469789`** (smooth) | `V` bit-for-bit match to Dot (`4469788512847444292268034`) |
| **`q = 3` Subtotal** | **`C(pure12_D, D6_D)`** | — | Batch 12 dir `0.000038346401` | **`0.000007090852`** | **5.41x tighter than Batch 12** (no `mixed6` double) |
| **Total `C(pure12, D6)`** | **`N + D`** | — | Batch 12 `0.000202367761` | **`0.000077491524`** | **1-way saving: `0.000124876237`** |

---

## 2. Tightening Checks on `D8`, `D10`, and `mixed12`

- **`C(pure12, D8)` = `0.000214258589` (unchanged from Batch 12):**
  - `q = 0`: `C8_N = 0.000179060475` (whole PSD; no tighter `pure8_N`/`mixed8_N` split exists in 08:15).
  - `q = 3`: Individual `s12` crosses beat their component PSDs (`s12 x simple8 = 0.000001596624` vs PSD `0.000002135`; `s12 x ns8 = 0.000001594092` vs PSD `0.000002844`), but adding `ns12 x pure8` PSD (`0.000026825336`) and `pure12 x mixed8_D` PSD (`0.000005643443`) gives `0.000035730275`, which is slightly above whole `PSD(P12_D, E8_D) = 0.000035198114`. Whole PSD remains tightest.
- **`C(pure12, D10)` = `0.000380485547` (Batch 12: `0.000384174202`; 1-way saving `0.000003688655`):**
  - **`pure10_N`:** Column-grouping `min(C_dir(pure12_N, s10_N), PSD(P12_N, E10_s_N)) + min(C_dir(pure12_N, ns10_N), PSD(P12_N, E10_ns_N))` uses direct `0.000002898372 + 0.000032397506 = 0.000035295878` on `s10_N` (`<` PSD `0.000035881078`) + PSD `0.000093279640` on `ns10_N`, yielding **`0.000128575518`** (vs Batch 12 `0.000129160718`, 1-way saving `0.000000585200`).
  - **`pure10_D`:** Direct profile-orbit remains tightest across all 4 blocks at **`0.000057109458`** (unchanged).
  - **`mixed10`:** Replacing Batch 12's pooled `PSD(P12_TOT, E10_mixed_tot) = 0.000197904028` with Dot's exact `08:15` charge-sector split (`E10_mixed_N = 0.000084613196`, `E10_mixed_D = 0.000051247680`, sum `= 0.000135860876`) gives `N_psd = 0.000138241090` + `D_psd = 0.000056559483` = **`0.000194800573`** (1-way saving `0.000003103455`). Note: splitting `P12_D` into Dot's direct `s12_D x mixed10` (`0.000006237025`) + `ns12_D` PSD gives `0.000057573313 > 0.000056559483`, so whole `PSD(P12_D, E10_mixed_D)` wins.
- **`C(pure12, mixed12)` = `0.000365863624` (unchanged from Batch 12):**
  - Sector-by-sector PSD (`N = 0.000271472332`, `D = 0.000094391293`) is strictly tighter than splitting `s12 + ns12` under PSD.

---

## 3. Complete Batch 19 `pure12` Increment & Savings vs. Batch 12

| Term | Weight | Batch 12 (`10^-12`) | Batch 19 (`10^-12`) | Exact Saving (weighted) |
|---|---:|---:|---:|---:|
| `E(pure12, pure12)` (self) | `1x` | `0.000288280226` | `0.000288280226` | `0.000000000000` |
| `C(pure12, D4)` | `2x` | `0.000412107451` | **`0.000399480352`** | `0.000025254198` |
| `C(pure12, D6)` | `2x` | `0.000202367761` | **`0.000077491524`** | `0.000249752474` |
| `C(pure12, D8)` | `2x` | `0.000214258589` | `0.000214258589` | `0.000000000000` |
| `C(pure12, D10)` | `2x` | `0.000384174202` | **`0.000380485547`** | `0.000007377310` |
| `C(pure12, mixed12)` | `2x` | `0.000365863624` | `0.000365863624` | `0.000000000000` |
| **`pure12` FULL Increment** | — | **`0.003445823476`** | **`0.003163439494`** | **`0.000282383982` (`-8.19%`)** |

---

## 4. Updated Full $\beta = 1$ Ledger vs. Dot's Cap (`0.014634589613`)

| Piece | Value (`10^-12` ceiling) | Status |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `C` |
| `D12 mixed12` (Batch 5–8 08:15 assembly) | `0.003401670976` | `C` |
| `D12 pure12` (Batch 19 sharpened) | **`0.003163439494`** | `V` arithmetic / `C` upstream spectra |
| **Subtotal `D12` (`mixed12 + pure12`)** | **`0.006565110470`** | Down from `0.006847494452` |
| `D13–D21` (self + all crosses) | **MISSING** | `N` |
| `D >= 22` (all-label high self only) | `0.000801487030` | `C` (`D<=21 x D>=22` crosses `N`) |
| **Known Sum (`D<=11 + D12 + D>=22 self`)** | **`0.021763233484`** | **`+0.007128643871` over cap `0.014634589613`** |

Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
