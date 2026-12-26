# Batch 22 — Exact Directed-Rounding `pure14` Upper Bound (2026-12-25)

## Epistemic Status Summary (`V` / `C` / `N`)

- **`V` (Verified locally, exact `BigInt` directed rounding `Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, final output ceilings in `10^-12`):**
  - Clean-room standalone script: [pure14_directed_bound_batch22.js](file:///D:/yang-mills-wilson-audit/m153/pure14_directed_bound_batch22.js).
  - Full run completed in **`696.4s`** (`11m 37s`) on `D:\node.exe` (`v24.14.0`, `--max-old-space-size=8192`), exit code `0`, **`0` missing spectra**, `maxg = 10561`, all `f.v <= vmax(n)` assertions passed, and all orbit-closure / support-count / frame-rank assertions passed.
  - **Degree/rank guard upgrade (`V`):** On degree 14, `q = 3` `pure14_nonsimple` reaches `max(k, l, k+l) = (5, 1, 5)` (specifically `1` orbit representative has `(k, l) = (5, 0)`). Upgrading the frame denominator from `WD = 81n = 3^4` to **`WD = 243n = 3^5`** keeps `wt = WD * 2^k * 5^l / (3^k * 15^l) = 3^(5-k-l) * 2^k` an exact integer across every support with `k + l <= 5` (verified with zero remainder).
  - **Sharded support enumeration (`V`):** Neutral `pure14_nonsimple` has `17,081,442` supports, exceeding V8's single-`Set` limit (`2^24 = 16,777,216`). Using a 32-shard `Set` with in-place symmetry-orbit deletion enumerates all 12 Eulerian partitions of 14 into parts $\ge 3$ and verifies exact symmetry closure with zero dropped supports.
  - **Sanity cross-check against Batch 12 (`V`):** `q = 0 E(pure12_simple, pure12_simple) = 0.000001475035` reproduces Batch 12 bit-for-bit under `WD = 243n` and the typed-array `rowEval` engine.
  - **Two-axis-type orbit grouping for `q = 3` (`V`):** Adds the uncharged axis `t = 2` (`Hsize = 432`, `Taxes = [2]`, `perm[3] === 3` for all 72 spatial transforms) alongside charged axes `t = 0, 1` (`Hsize = 216`, `Taxes = [0, 1]`), matching `td = WD * 432 * QS^2` identically; `t = 2` tightened `1,821 / 15,145` `simple14` frames and `15,448 / 77,119` `nonsimple14` frames.
  - **Headline `pure14` Self Bound:** **`0.000110259595`** (`Neutral`: `0.000068734239`, `Double`: `0.000041525357`).
    - Compared against Batch 15's coarse hypercontractive (`HG`) `D14` self bound (`0.345579023923`: Neutral `0.100936414169`, Double `0.244642609754`), `pure14` self is **`3,134.2x` smaller** (`1,468.5x` in Neutral, `5,891.4x` in Double).
  - **Headline `pure14` Lower-Degree Increment (`self + 2*(C4 + C6 + C8 + C10 + C12)`):** **`0.002172167543`**.
- **`C` (Conditional on Dot's upstream 2D/3D transfer spectra & certified even-sector caps):**
  - Upstream sector self caps: `E4_N`, `E6_N/D` (`E6_adj_N`), `E8_N/D` (`E8_mixed_D`), `E10` (`E10_s/ns`, `E10_mixed_N/D`), and `E12` (Batch 12 `E12_pure_N/D` + Batch 5–8 `E12_mixed_N/D`).
- **`N` (Not done / Open):**
  - `mixed14` (higher-spin/adjoint/theta/bridge operators at degree 14) is **NOT** included in `pure14`; Batch 15's `HG` `D14` bound covers `pure14 + mixed14`, so `mixed14` self + `pure14 × mixed14` + `D14 × D>=16` crosses remain open.
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

---

## 1. Exact `pure14` Census on the $3^3$ Torus (`V`)

Odd-popcount charges (`q in {1, 2, 4, 7}`) have **0** degree-14 pure-fundamental supports (parity of loop length equals $w_0 + w_1 + w_2 \pmod 2$). Even-popcount charges decompose into:
- **Neutral (`q = 0`, multiplicity 1):** symmetry group order `1,296` (`6` axis permutations $\times 8$ sign flips $\times 27$ translations); single time-axis type (`t in {0, 1, 2}`, `Hsize = 432`, `Taxes * Hsize = 1,296`).
- **Double (`q = 3`, multiplicity 3 for `q in {3, 5, 6}`):** symmetry group order `432` (`2` permutations of charged axes `0, 1` $\times 8 \times 27$); two time-axis types (`type 0`: charged axes `t in {0, 1}`, `Hsize = 216`; `type 1`: uncharged axis `t = 2`, `Hsize = 432`; both have `Taxes * Hsize = 432`).

Simple loop pool `L[3..11]` (`V`):
`L[3] = 27`, `L[4] = 81`, `L[5] = 324`, `L[6] = 972`, `L[7] = 4,536`, `L[8] = 18,387`, `L[9] = 65,088`, `L[10] = 228,744`, `L[11] = 780,192`.

### Disjoint Decomposition `pure14 = pure14_simple ⊔ pure14_nonsimple`

| Sector | Family | Supports | Intertwiner Rank | Orbit Reps | Frame Records | Profile Orbits (`orb`) | Target Profiles (`tgt`) | `max(k, l, k+l)` |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Neutral (`q=0`) | `pure14_simple` (`[14]`) | `5,585,760` | `5,585,760` | `4,447` | `4,447` | `1,085` | `383,238` | `(0, 0, 0)` |
| Neutral (`q=0`) | `pure14_nonsimple` (12 partitions) | `17,081,442` | `31,259,358` | `14,260` | `30,447` | `2,393` | `820,717` | `(4, 1, 4)` |
| Double (`q=3`, per charge) | `pure14_simple` (`[14]`) | `6,484,644` | `6,484,644` | `15,145` | `15,145` | `[2,181, 1,276]` | `[441,720, 481,716]` | `(0, 0, 0)` |
| Double (`q=3`, per charge) | `pure14_nonsimple` (12 partitions) | `15,171,003` | `29,324,214` | `36,571` | `77,119` | `[3,769, 1,647]` | `[724,509, 603,897]` | `(5, 1, 5)` |

*Sequential incremental support additions by all 12 Eulerian partitions of 14 into parts $\ge 3$ (deduplicated into the sharded support set `S` in listed order):*
- `q = 0`: `3+11: +3,330,072`, `4+10: +2,563,812`, `5+9: +2,641,572`, `6+8: +2,157,030`, `7+7: +1,532,520`, `3+3+8: +858,438`, `3+4+7: +1,397,412`, `3+5+6: +941,868`, `4+4+6: +847,908`, `4+5+5: +521,964`, `3+3+3+5: +138,024`, `3+3+4+4: +150,822` (total `17,081,442`).
- `q = 3`: `3+11: +3,513,240`, `4+10: +2,706,156`, `5+9: +2,514,132`, `6+8: +1,895,643`, `7+7: +944,460`, `3+3+8: +884,196`, `3+4+7: +1,001,484`, `3+5+6: +906,336`, `4+4+6: +167,400`, `4+5+5: +381,564`, `3+3+3+5: +143,964`, `3+3+4+4: +112,428` (total `15,171,003`).

---

## 2. `pure14` Self Term (`10^-12` Directed Ceilings) vs. Batch 15 `HG` `D14` (`V`/`C`)

| Component | Neutral (`q=0`, mult 1) | Double (`q=3`, mult 3) | Total | Method & Timing |
|---|---:|---:|---:|---|
| `E(pure14_simple, pure14_simple)` | `0.000000207710` | `0.000000335945` | `0.000000543655` | Direct profile-orbit `farRaw + nearRank` (`17.0s` / `43.6s`; raw `2.21946e-7` / `3.52401e-7`) |
| `E(pure14_nonsimple, pure14_nonsimple)` | `0.000061437049` | `0.000035954271` | `0.000097391319` | Direct profile-orbit `farRaw + nearRank` (`92.0s` / `110.9s`; raw `6.2588746e-5` / `3.7514670e-5`) |
| `C(pure14_simple, pure14_nonsimple)` (one-way) | `0.000003544741` | `0.000002617571` | `0.000006162312` | Direct (`48.3s` / `65.0s`) `<` PSD (`0.000003572267` / `0.000003475435`) |
| **`E(pure14, pure14)` = `s + ns + 2*C(s,ns)`** | **`0.000068734239`** | **`0.000041525357`** | **`0.000110259595`** | Exact `10^-30` sum before final `10^-12` ceiling |
| *Compare: Batch 15 coarse `HG` `D14` self* | *`0.100936414169`* | *`0.244642609754`* | *`0.345579023923`* | *`HG` covers `pure14 + mixed14`; ratio `HG / pure14` = **`3,134.2x`** (`1,468.5x` N, `5,891.4x` D)* |

---

## 3. `pure14` Cross Terms to `D4`, `D6`, `D8`, `D10`, and `D12` (One-Way `10^-12` Ceilings, `V`/`C`)

Upstream certified even-degree sector self-bounds (`C`, from Dot's `08:15` ledger, Batch 5–8 `mixed12`, Batch 12 `pure12`, and Batch 19 `E10_mixed` split):
- `E4_N = 0.000751942676`
- `E6_N = 0.000119114495693`, `E6_D = 0.000045760793146`, `E6_adj_N = 0.000000104309652`
- `E8_N = 0.000141959109`, `E8_D = 0.000019847331850`, `E8_mixed_D = 0.000000510213`
- `E10_s_N = 0.000005700261`, `E10_ns_N = 0.000038524545960`, `E10_s_D = 0.000005235431`, `E10_ns_D = 0.000063617115654`, `E10_mixed_N = 0.000084613196`, `E10_mixed_D = 0.000051247680`
- `E12_s_N = 0.000001475035`, `E12_ns_N = 0.000195444493`, `E12_pure_N = 0.000225858376`, `E12_s_D = 0.000001232634`, `E12_ns_D = 0.000051425049`, `E12_pure_D = 0.000062421851`, `E12_mixed_N = 0.000326298401`, `E12_mixed_D = 0.000142733931`

| Cross (one-way) | Neutral (`q=0`) | Double (`q=3`) | Combined / Total | Tightest Method |
|---|---:|---:|---:|---|
| `C(pure14, D4)` | `0.000221097253` | `0` | **`0.000221097253`** | Component (`s14` dir `6.162057e-6` + `ns14` PSD) `<` dir (`0.000225297602`) `<` whole PSD (`0.000227341609`) |
| `C(pure14, D6)` | `0.000086184954` | `0.000019467106` | **`0.000105652059`** | `N`: hybrid (`pure6` dir `8.3507336e-5` + `adj6` PSD) `<` PSD (`0.000090483392`); `D`: direct `<` PSD (`0.000043591665`) |
| `C(pure14, D8)` | `0.000098779812` | `0.000028708319` | **`0.000127488131`** | `N`: whole PSD (`pure8` dir `0.000126695041`); `D`: whole PSD (`<` hybrid `0.000029276025`) |
| `C(pure14, D10)` | `0.000065463673` (`p10_N`) + `0.000076261548` (`m10_N`) | `0.000035036665` (`p10_D`) + `0.000046131098` (`m10_D`) | **`0.000222892983`** | `p10_N`: col-grouped (`s10` dir `1.4005387e-5` + `ns10` PSD) `<` PSD (`0.000071252304`); `p10_D`: direct `<` PSD (`0.000058457900`); `m10_N/D`: sector PSD |
| `C(pure14, D12)` | `0.000086091683` (`p12_N`) + `0.000149759381` (`m12_N`) | `0.000040984973` (`p12_D`) + `0.000076987515` (`m12_D`) | **`0.000353823550`** | `p12_N`: direct (`s14×s12 4.18260e-7 + s14×ns12 3.747309e-6 + ns14×s12 6.273742e-6 + ns14×ns12 7.5652373e-5`) `<` PSD (`0.000124596162`); `p12_D`: direct `<` PSD (`0.000050912569`); `m12_N/D`: sector PSD |

### `pure14` Lower-Degree Increment Total (`self + 2 * (C4 + C6 + C8 + C10 + C12)`)
- **`E(pure14, pure14) + 2 * (C4 + C6 + C8 + C10 + C12)` = `0.002172167543`**

---

## 4. Structural Takeaways & Open Items (`V` / `N`)

1. **Direct profile-orbit bounds crush `HG` on `pure14` by `3,134.2x`** (`0.000110259595` vs `0.345579023923`), and beat whole-sector PSD on `C(pure14, D4)`, `C(pure14, D6)`, `C(pure14, D10_pure)`, and `C(pure14, D12_pure)` in both charge sectors.
2. **Continued pure-fundamental decay across degrees (`V`):**
   - `pure12` self (Batch 12): `0.000288280226`
   - `pure13` self (Batch 17): `0.000096029634`
   - `pure14` self (Batch 22): **`0.000110259595`** (`2.61x` smaller than `pure12`, with Neutral `0.000068734239` `3.29x` smaller than `pure12_N` and Double `0.000041525357` `1.50x` smaller than `pure12_D`).
   - Similarly, `pure14` full lower increment (`0.002172167543`, covering 5 lower degrees `D4..D12`) is `1.46x` smaller than Batch 19's sharpened `pure12` increment (`0.003163439494`).
3. **What remains open (`N`):**
   - `mixed13` and `mixed14` (higher-spin/adjoint/theta/bridge operators at degrees 13 and 14) and their crosses to `pure13`/`pure14` and `D<=12`.
   - `D15–D21` direct bounds and `D<=21 × D>=22` non-PSD cross bounds.
   - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
