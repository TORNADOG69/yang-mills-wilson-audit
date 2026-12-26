# Batch 17 — Exact Directed-Rounding `pure13` Upper Bound (2026-12-25)

## Epistemic Status Summary

- **Verified (`V` on clean-room code + exact BigInt directed arithmetic; `C` on Dot's upstream 2D/3D transfer spectra & `E3/E5/E7/E9/E11` odd-sector caps):**
  - Standalone exact `BigInt` (`Q = 10^30`, upward rounding `ce(a, b) = (a + b - 1n) / b`, final output ceilings in `10^-12`) script: [pure13_directed_bound.js](file:///D:/yang-mills-wilson-audit/m153/pure13_directed_bound.js).
  - Full run completed in **`117.0s`** on Node.js `v24.14.0` (`--max-old-space-size=8192`) with **`0` missing spectra**, `maxg = 10561`, all `f.v <= vmax(n)` assertions passed, and all supports satisfying `k + l <= 4`, `l <= 1` (`WD = 81n` exact with zero silent drops).
  - **Bit-for-bit `10^30` cross-check against Dot's `2026-12-25-r7-odd3-simple13-D9-11-pure-frame-cross.md` (`V`):**
    - `C_dir(pure13_simple, D9_pure_nonsimple) [q=1, mult 3]` = `4053401548804535784078678` (`0.000004053402`) — **EXACT MATCH**.
    - `C_dir(pure13_simple, D11_pure_nonsimple) [q=1, mult 3]` = `5930111365206556745635324` (`0.000005930112`) — **EXACT MATCH**.
    - `C_dir(pure13_simple, D9_pure_nonsimple) [q=7, mult 1]` = `216504657177438865578219` (`0.000000216505`) — **EXACT MATCH**.
    - `C_dir(pure13_simple, D11_pure_nonsimple) [q=7, mult 1]` = `550153998111853755062200` (`0.000000550154`) — **EXACT MATCH**.
  - **Headline `pure13` Self Bound:** **`0.000096029634`** (`Single`: `0.000083750556`, `Triple`: `0.000012279079`).
    - Compared against Batch 15's coarse hypercontractive (`HG`) `D13` self bound (`0.659854832896`: Single `0.526094992250`, Triple `0.133759840647`), `pure13` self is **`6,871.4x` smaller** (`6,281.7x` in Single, `10,893.3x` in Triple).
  - **Headline `pure13` Lower-Degree Increment (`self + 2*(C3+C5+C7+C9+C11)`):**
    - **`0.001315779585`** (using hybrid `D9_S = pure9_dir + mixed9_S PSD`), or **`0.001391731491`** (conservative whole `D9_S` PSD).
- **Not Done / Open (`N`):**
  - `mixed13` (higher-spin/adjoint/theta/bridge operators at degree 13) is **NOT** included in `pure13`; Batch 15's `HG` `D13` bound covers both `pure13` and `mixed13`, so `mixed13` self + `pure13 × mixed13` + `D13 × D>=15` crosses remain open.
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

---

## 1. Exact `pure13` Census on the $3^3$ Torus (`V`)

Even-popcount charges (`q in {0, 3, 5, 6}`) have **0** degree-13 pure-fundamental supports (parity of loop length equals $w_0 + w_1 + w_2 \pmod 2$). Odd-popcount charges decompose into:
- **Single (`q = 1`, multiplicity 3 for `q in {1, 2, 4}`):** symmetry group order `432` (`2` transverse axis permutations $\times 8$ sign flips $\times 27$ translations); two inequivalent time-axis types (`type 0`: charged axis `t=0`, `Hsize=432`; `type 1`: transverse axes `t=1,2`, `Hsize=216`).
- **Triple (`q = 7`, multiplicity 1):** symmetry group order `1,296` (full `6` axis permutations $\times 8 \times 27$); single time-axis type (`t in {0,1,2}`, `Hsize=432`).

Simple loop pool `L[3..10]` (`V`):
`L[3]=27`, `L[4]=81`, `L[5]=324`, `L[6]=972`, `L[7]=4,536`, `L[8]=18,387`, `L[9]=65,088`, `L[10]=228,744`.

### Disjoint Decomposition `pure13 = pure13_simple ⊔ pure13_nonsimple`

| Sector | Family | Supports | Intertwiner Rank | Orbit Reps | Frame Records | `max(k, l, k+l)` |
|---|---|---:|---:|---:|---:|---|
| Single (`q=1`, per charge) | `pure13_simple` (`[13]`) | `1,972,512` | `1,972,512` | `4,658` | `4,658` | `(0, 0, 0)` |
| Single (`q=1`, per charge) | `pure13_nonsimple` (9 partitions) | `4,252,554` | `7,250,580` | `10,707` | `20,068` | `(4, 1, 4)` |
| Triple (`q=7`) | `pure13_simple` (`[13]`) | `2,349,000` | `2,349,000` | `1,858` | `1,858` | `(0, 0, 0)` |
| Triple (`q=7`) | `pure13_nonsimple` (9 partitions) | `3,457,323` | `6,492,555` | `2,869` | `5,461` | `(3, 1, 3)` |

*Sequential incremental support additions by Eulerian partition of 13 into parts $\ge 3$ (deduplicated into the support set `S` in listed order):*
- `q = 1`: `3+10: +1,055,484`, `4+9: +835,272`, `5+8: +810,756`, `6+7: +642,816`, `3+3+7: +234,036`, `3+4+6: +293,112`, `3+5+5: +178,200`, `4+4+5: +167,184`, `3+3+3+4: +35,694` (total `4,252,554`).
- `q = 7`: `3+10: +1,089,612`, `4+9: +734,184`, `5+8: +746,496`, `6+7: +283,176`, `3+3+7: +224,532`, `3+4+6: +167,670`, `3+5+5: +175,932`, `4+4+5: +0`, `3+3+3+4: +35,721` (total `3,457,323`).
- Both `pure13_simple` counts (`1,972,512` / `4,658` reps for `q=1`; `2,349,000` / `1,858` reps for `q=7`) match Dot's census identically.

---

## 2. `pure13` Self Term (`10^-12` Directed Ceilings) vs. Batch 15 `HG` `D13` (`V`/`C`)

| Component | Single (`q=1`, mult 3) | Triple (`q=7`, mult 1) | Total | Method & Timing |
|---|---:|---:|---:|---|
| `E(pure13_simple, pure13_simple)` | `0.000000841743` | `0.000000204811` | `0.000001046554` | Direct profile-orbit `farRaw + nearRank` (`7.2s` / `1.7s`; raw `8.89984e-7` / `2.13568e-7`) |
| `E(pure13_nonsimple, pure13_nonsimple)` | `0.000069596045` | `0.000010173124` | `0.000079769169` | Direct profile-orbit `farRaw + nearRank` (`22.9s` / `2.4s`; raw `7.4662289e-5` / `1.1036765e-5`) |
| `C(pure13_simple, pure13_nonsimple)` (one-way) | `0.000006656385` | `0.000000950572` | `0.000007606957` | Direct (`10.1s` / `1.6s`) `<` PSD (`0.000007653885` / `0.000001443457`) |
| **`E(pure13, pure13)` = `s + ns + 2*C(s,ns)`** | **`0.000083750556`** | **`0.000012279079`** | **`0.000096029634`** | Exact `10^-30` sum before final `10^-12` ceiling |
| *Compare: Batch 15 coarse `HG` `D13` self* | *`0.526094992250`* | *`0.133759840647`* | *`0.659854832896`* | *`HG` covers `pure13 + mixed13`; ratio `HG / pure13` = **`6,871.4x`** (`6,281.7x` S, `10,893.3x` T)* |

---

## 3. `pure13` Cross Terms to `D3`, `D5`, `D7`, `D9`, and `D11` (One-Way `10^-12` Ceilings, `V`/`C`)

Upstream certified odd-degree sector self-bounds (`C`, from Dot's `check_D10_D11_updated_ledger.py` and `2026-12-25-r7-D11-C3-routewise-Bessel-ANOVA-min.md`):
- `E3_S = 0.005201613630` (100% pure simple; zero triple)
- `E5_S = 0.000251898627` (100% pure simple; zero triple)
- `E7_S = combine(0.000036169235, 0.000068879415, 0.000002858439, 0.000013951326) = 0.000389639490` (`E7_mixed_S = 0.000013951326`; zero triple)
- `E9_S = 0.000321623376`, `E9_T = 0.000063866617`, `E9_mixed_S = combine(0.000003297988, 0.000001152207, 0.000000607734, 0.000000000001)` (zero `mixed9_T`)
- `E11_ns_S = 0.000124284236533`, `E11_s_S = 0.000003000955`, `C11_s_ns_S = 0.000015336097`; `E11_ns_T = 0.000007474732286`, `E11_s_T = 0.000000652843`, `C11_s_ns_T = 0.000001143962`; `E11_mixed_tot = 0.000076300616`

| Cross (one-way) | Single (`q=1`) | Triple (`q=7`) | Combined / Total | Tightest Method |
|---|---:|---:|---:|---|
| `C(pure13, D3)` | `0.000096711590` | `0` | **`0.000096711590`** | Direct (`s13`: `2.766881e-6`, `ns13`: `9.3944710e-5`) `<` PSD (`0.000660028811`) |
| `C(pure13, D5)` | `0.000047715176` | `0` | **`0.000047715176`** | Direct (`s13`: `2.470625e-6`, `ns13`: `4.5244552e-5`) `<` PSD (`0.000145246859`) |
| `C(pure13, D7)` | `0.000142625715` | `0` | **`0.000142625715`** | Hybrid (`pure7_dir`: `s13 4.848901e-6 + ns13 1.03594489e-4` + `mixed7_psd`) `<` whole PSD (`0.000180644745`) |
| `C(pure13, D9)` (hybrid `D9_S`) | `0.000126146369` | `0.000006268936` | **`0.000132415304`** | `S`: hybrid (`pure9_dir 0.000092560075 + mixed9_S psd`) `<` PSD (`0.000164122322`); `T`: direct `<` PSD (`0.000028003986`) |
| *`C(pure13, D9)` (conservative)* | *`0.000164122322`* | *`0.000006268936`* | *`0.000170391257`* | *Whole `D9_S` PSD without `mixed9_S` split + `T` direct* |
| `C(pure13, D11)` | `0.000095076721` (`pure11_S`) | `0.000009731873` (`pure11_T`) | **`0.000190407193`** | `pure11_S` direct `<` PSD (`0.000115017472`); `pure11_T` direct `<` PSD (`0.000011308967`); `+ mixed11_tot` PSD `0.000085598600` |

### `pure13` Lower-Degree Increment Totals (`self + 2 * (C3 + C5 + C7 + C9 + C11)`)
- **Hybrid `D9_S`:** **`0.001315779585`**
- **Conservative whole `D9_S` PSD:** **`0.001391731491`**

---

## 4. Structural Takeaways & Open Items (`V`/`N`)

1. **Direct profile-orbit bounds crush `HG` on `pure13` by `~6,871x`** (`0.000096029634` vs `0.659854832896`) and beat pure PSD on **every single lower odd degree (`D3, D5, D7, D9, D11`)** in both sectors (`q=1` and `q=7`), completing the entire exact BigInt run in under 2 minutes (`117.0s`).
2. **Even at degree 13, the pure-fundamental self term (`9.60e-5`) is `3x` smaller than Batch 12's `pure12` self term (`2.88e-4`)**, confirming rapid decay of the pure-fundamental sector (`r^2 ~ 0.0577` per degree vs combinatorial growth).
3. **What remains open (`N`):**
   - `mixed13` (higher-spin/adjoint/theta/bridge terms at degree 13) and its crosses to `pure13` and `D<=11`.
   - `D14–D21` direct bounds (`pure14+` and `mixed14+`) and `D<=21 × D>=22` non-PSD cross bounds.
   - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
