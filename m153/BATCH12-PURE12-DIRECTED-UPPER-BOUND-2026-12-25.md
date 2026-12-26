# Batch 12 — Complete `pure12` Directed-Rounding Upper Bound (2026-12-25)

## Epistemic Status Summary

- **Proved / Exact Directed-Rounding Computation (`V` on code + arithmetic; `C` on Dot's upstream 2D/3D transfer spectra & `E4/E6/E8/E10/mixed12` sector caps):**
  - Clean-room standalone `BigInt` (`Q = 10^30`, every mul/div/sqrt rounded upward via `ce(a, b) = (a + b - 1n) / b`, output rounded upward to `10^-12`) script: [pure12_directed_bound.js](file:///D:/yang-mills-wilson-audit/m153/pure12_directed_bound.js) (runtime `66.9s` on Node.js, `0` missing spectra, `maxg = 10561`, all `f.v <= vmax(n)` assertions passed).
  - Exhaustive and disjoint decomposition of all pure-fundamental degree-12 supports on the $3^3$ torus:
    - Odd-popcount charges (`q in {1,2,4,7}`) have **0** degree-12 supports (loop length $\equiv w_0+w_1+w_2 \pmod 2$).
    - `pure12 = pure12_simple ⊔ pure12_nonsimple` (Veblen Eulerian cycle decomposition into parts $\ge 3$: `[12]` vs. `[3,9],[4,8],[5,7],[6,6],[3,3,6],[3,4,5],[4,4,4],[3,3,3,3]`).
    - Exact census:
      - `q = 0` (neutral, mult 1): `pure12_simple` = `566,730` supports (`566,730` rank, `499` reps); `pure12_nonsimple` = `1,238,004` supports (`1,886,841` rank, `1,203` reps, `1,997` frame records).
      - `q = 3` (double, mult 3): `pure12_simple` = `672,012` supports (`672,012` rank, `1,603` reps); `pure12_nonsimple` = `937,062` supports (`1,555,218` rank, `2,464` reps, `4,319` frame records).
  - **Bit-for-bit cross-check against Dot's `simple10-12-D10-pure-frame-cross`:**
    - `C_dir(pure12_simple, D10_pure_nonsimple) [q=0]` = `0.000014662807` (exact match).
    - `C_dir(pure12_simple, D10_pure_nonsimple) [q=3]` = `0.000002965662` (exact match).
- **Not Done / Missing:**
  - `pure12` crosses to `D13–D21` and `D>=22` are not yet included (`D13–D21` itself is missing).
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.

---

## 1. `pure12` Self Term (`10^-12` Directed Ceilings)

| Component | Neutral (`q=0`, mult 1) | Double (`q=3`, mult 3) | Total | Method |
|---|---:|---:|---:|---|
| `E(pure12_simple, pure12_simple)` | `0.000001475035` | `0.000001232634` | `0.000002707669` | Direct profile-orbit `farRaw + nearRank` (raw: `1.6018e-6` / `1.2496e-6`) |
| `E(pure12_nonsimple, pure12_nonsimple)` | `0.000195444493` | `0.000051425049` | `0.000246869542` | Direct profile-orbit `farRaw + nearRank` (raw: `2.0117e-4` / `5.7294e-5`) |
| `C(pure12_simple, pure12_nonsimple)` (one-way) | `0.000014469425` | `0.000004882084` | `0.000019351509` | Direct (`<` PSD `0.000016979027` / `0.000007961675`) |
| **`E(pure12, pure12)` = `s + ns + 2*C(s,ns)`** | **`0.000225858376`** | **`0.000062421851`** | **`0.000288280226`** | Exact `10^-30` sum before final `10^-12` ceiling |

---

## 2. `pure12` Cross Terms to `D4`, `D6`, `D8`, `D10`, and `mixed12` (One-Way `10^-12` Directed Ceilings)

Upstream certified sector self bounds taken from Dot's `check_D10_D11_updated_ledger.py` (08:15 root) and Batch 5–8 `mixed12` assembly:
- `E4_N = 0.000751942676`
- `E6_N = 0.000119114495693`, `E6_D = 0.000045760793146`
- `E8_N = 0.000141959109`, `E8_D = 0.000019847331850`
- `E10_pure_N = 0.000038524545960 + 0.000005700261 + 2 * 0.000014818905 = 0.000073862617`, `E10_pure_D = 0.000063617115654 + 0.000005235431 + 2 * 0.000006721188 = 0.000082294923`, `E10_mixed_tot = 0.000135860876`
- `E_mixed12_N = 0.000326298401`, `E_mixed12_D = 0.000142733931`

| Cross (one-way) | Neutral (`q=0`) | Double (`q=3`) | Combined / Total | Tightest Method |
|---|---:|---:|---:|---|
| `C(pure12, D4)` | `0.000412107451` | `0` | **`0.000412107451`** | PSD (`<` direct `0.000914557758`) |
| `C(pure12, D6)` | `0.000164021360` | `0.000038346401` | **`0.000202367761`** | N: PSD; D: direct (`<` PSD `0.000053445986`) *(Note: folding Dot's S/T-smoothed `ns12 × D6` would reduce this further to ~`0.0000896`)* |
| **`C(pure12, D8)`** | `0.000179060475` | `0.000035198114` | **`0.000214258589`** | N: PSD (`<` direct pure8 `0.000415759662`); D: PSD (`<` hybrid `0.000049809518`) |
| **`C(pure12, D10)`** | `0.000129160718` (`pure10_N`) | `0.000057109458` (`pure10_D`) | **`0.000384174202`** | `pure10_N`: PSD; `pure10_D`: direct; `+ mixed10 PSD 0.000197904028` (Cauchy-Schwarz over N+D) |
| **`C(pure12, mixed12)`** | `0.000271472332` | `0.000094391293` | **`0.000365863624`** | Exact sector-by-sector `BigInt` PSD (`ceil_isqrt`) |

### `pure12` Increment Totals (including `2x` on all cross terms)
- `pure12 self + 2 * (C8 + C10 + C_mixed12)` = **`0.002216873054`**
- **`pure12 FULL = self + 2 * (C4 + C6 + C8 + C10 + C_mixed12)`** = **`0.003445823476`**

---

## 3. Updated Full $\beta = 1$ Ledger vs. Dot's Cap (`0.014634589613`)

| Piece | Value | Status |
|---|---:|---|
| `D <= 11` (Dot 08:15 provisional) | `0.014396635984` | `C` (Dot owns `D <= 11`) |
| `D12 mixed12` (Batch 5–8 complete 08:15 assembly) | `0.003401670976` | `C` (sums `V`, Dot native C++ `C`) |
| `D12 pure12` (Batch 12 directed-rounding upper bound) | **`0.003445823476`** | `V` arithmetic / `C` upstream spectra |
| **Subtotal `D12` (`mixed12 + pure12`)** | **`0.006847494452`** | Complete for `D <= 12` |
| `D13–D21` (self + all crosses) | **MISSING** | Open (Priority #4) |
| `D >= 22` (all-label high self only) | `0.000801487030` | `D <= 21 × D >= 22` crosses **MISSING** |
| **Known Sum (`D<=11 + D12 + D>=22 self`)** | **`0.022045617466`** | **`+0.007411027853` over cap `0.014634589613`** |

**Conclusion:** Complete `D12` (`mixed12 + pure12`) adds `0.006847494452` at the current bound level, pushing the known $\beta = 1$ sum to `0.022045617466` (`1.506x` Dot's cap `0.014634589613`), with `D13–D21` and `D<=21 × D>=22` crosses still missing. Fixed $\beta = 1$ seed remains **OPEN**.
