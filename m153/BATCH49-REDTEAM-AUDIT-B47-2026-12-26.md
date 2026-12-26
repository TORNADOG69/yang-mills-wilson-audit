# Batch 49 — Hostile Red Team Audit of Batch 47 (`pure16` 12-Thread 100% Pure-`BigInt` Exact Profile-Orbit Sharpening, `0.169775507197` Old-`D<=11` / `0.166770238351` Additive w/ Dot `aaed640` / `0.166693643392` Additive w/ Dot `f6c57a3`) (2026-12-26)

**Division:** Division 5 — Adversarial Red Team (Breaker)  
**Targets Audited:**
- [pure16_profile_sharpen_batch47.js](file:///D:/yang-mills-wilson-audit/m153/pure16_profile_sharpen_batch47.js)
- [pure16_batch47_q30.json](file:///D:/yang-mills-wilson-audit/m153/pure16_batch47_q30.json)
- [pure16_ledger_update_batch47.py](file:///D:/yang-mills-wilson-audit/m153/pure16_ledger_update_batch47.py)
- [BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md](file:///D:/yang-mills-wilson-audit/m153/BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md)

**Clean-Room Verification Script:** [redteam_audit_b47_batch49.py](file:///D:/yang-mills-wilson-audit/m153/redteam_audit_b47_batch49.py) (`py`, exit code `0`, **`34 PASS / 0 FAIL`**, `2.06s`).

---

## Executive Verdict (`PASS / FAIL`)

| Vector | Scope | Verdict | Epistemic Tag |
|---|---|---|---|
| **Vector 1** | Zero floating-point guarantee (static JS scan + AST Python scan), `WD = 6561 = 3^8` exact integrality for all `4k + 6l <= 32`, `max(k, l, k+l) = (6, 2, 6)` N / `(5, 2, 5)` D, `c < 2^23` & 23-bit limb flush every 32 iterations (`< 2^52 < 2^53`, 500-trial exact `BigInt` equivalence), Int32 `tPack` non-negativity, and all `33` tightened 2D Schatten-3 norm keys (`68` sector entries) vs Batch 22 & 30 | **PASS** | `V` / `C` |
| **Vector 2** | Bit-for-bit Batch 34 & 43 `pure16` census match (`792,245` orbits: `148,208` simple + `644,037` nonsimple; `1,011,643,992` supports: `255,905,082` N + `755,738,910` D; `2,106,695,304` modes), all `21` partitions of `16` into parts $\ge 3$, runtime `totalModes === WD * totalRank` & `missing_spectra == 0` hard guards, and Batch 22 `q = 3 E(s14, s14) === 0.000000335945` regression | **PASS** | `V` |
| **Vector 3** | Neutral PSD trace dominance (500-trial adversarial random PSD matrix test), `farRawSame` monotonicity, `C(s16, ns16)` (`N = 0.000000430813` PSD, `D = 0.000000628009` dir), `E(pure16) = 0.000027297509`, `E(D16, D16) = 0.002641961111` (incl. `pure16 x mixed16` PSD), and `D16_INC = 0.018297551191` with zero missing lower-degree terms | **PASS** | `V` / `C` |
| **Vector 4** | Bonus `2*C(D16, (D>=17)_even) = 0.002960518270` (`K=24` `p=1.7` on `pure16_N`, `K=22` `p=33/20` on `pure16_D`), `2*C(D<=16, D>=17) = 0.029989080626`, and exact `S = 10^30` replay of old-`D<=11` (**`0.169775507197`** hyb / **`0.169991103342`** cons), Dot `aaed640` additive (`0.166770238351` hyb / `0.166985834496` cons), and Dot `f6c57a3` (`0.011314772179`) additive (**`0.166693643392`** hyb / **`0.166909239537`** cons) | **PASS** | `V` / `C` |
| **Vector 5** | Cross-batch consistency of every imported constant across Batches 17–45 bit-for-bit at `10^-12` and all `29` headline figures in `BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md` | **PASS** | `V` |

**Overall Verdict:** **SURVIVED HOSTILE BREAK PASS — ZERO SOUNDNESS BUGS FOUND (`34 PASS / 0 FAIL`).**  
*(Non-soundness doc nit noted honestly: line 18 of `pure16_profile_sharpen_batch47.js`'s header comment mentions `q=3 E(s12, s12) === 0.000001232634`, whereas the executed regression check at lines 1126–1154 and `BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md` correctly run and assert `q=3 E(s14, s14) === 0.000000335945` matching Batch 22.)*  
Batch 47's `E(pure16) <= 0.000027297509`, `E(D16, D16) <= 0.002641961111`, `D16_INC <= 0.018297551191`, `2*C(D16, (D>=17)_even) <= 0.002960518270`, `2*C(D<=16, D>=17) <= 0.029989080626`, and full $\beta = 1$ zero-missing-pieces totals (**`0.169775507197`** old `D<=11` hyb / **`0.169991103342`** cons; **`0.166770238351`** `aaed640` hyb / `0.166985834496` cons; **`0.166693643392`** `f6c57a3` hyb / **`0.166909239537`** cons) are mathematically sound and independently verified (conditional `C` on Dot's upstream certified 2D Schatten-3 spectra, `07:45`/`08:15`/`aaed640`/`f6c57a3` inputs, and Batches 17–45). Fixed $\beta = 1$ seed remains **OPEN**; no continuum mass-gap claim is made.

---

## Detailed Findings by Vector

### Vector 1 — Zero Floating-Point Guarantee, `WD = 6561 = 3^8`, & 23-Bit Limb Overflow Proof (`V` / `C` — PASS)

- **Static JS Scan (`V`):** Zero occurrences of `Math.sqrt`, `Math.pow`, `parseFloat`, `FUP`, `FROUND`, `Float32Array`, or `flRound` in [pure16_profile_sharpen_batch47.js](file:///D:/yang-mills-wilson-audit/m153/pure16_profile_sharpen_batch47.js).
  - `Float64Array` appears solely on lines `711–713` (`k0, k1, k2`), storing exact-integer `pkey(p)` hash keys (`max_pkey = 8,589,934,591 < 2^33 << 2^53`).
  - All `13` occurrences of `Number(...)` are strictly audited: exact small integers (`<= maxg = 19994`), exact `wt <= 6561`, `v <= vmax(16)`, `WD * dim`, `ShardedSet` bucket indices, 23-bit limbs `l0, l1, l2 < 2^23` (with `Abig < 2^69` asserted), `runtimeSec`, and console display ratio.
  - Inner-loop ceiling `c = Math.floor((z + 999999) / 1000000); if (c * 1000000 < z) c++;` operates on exact integers `z <= 4 * 19994^3 = 31,971,208,639,136 < 2^45 << 2^53` (ULP at `c <= 2^23` is `2^-29 = 1.86e-9 << 10^-6`), with `c < 2^23` dynamically asserted on every inner iteration.
- **AST Python Scan (`V`):** Zero `float()` calls and zero non-`Fraction` `/` divisions outside `print(...)` (excluding `pathlib.Path / "literal"` joins) in [pure16_ledger_update_batch47.py](file:///D:/yang-mills-wilson-audit/m153/pure16_ledger_update_batch47.py).
- **Exact Frame Denominator `WD = 6561 = 3^8` (`V`):** Exhaustively verified that for all $(k, l) \in \mathbb{Z}_{\ge 0}^2$ with $4k + 6l \le 32$, $k + l \le 8$ and $\text{WD} \cdot 2^k 5^l / (3^k 15^l) = 3^{8 - k - l} 2^k \in \mathbb{Z}_{>0}$. Observed maxima `(6, 2, 6)` in Neutral (`q=0`) and `(5, 2, 5)` in Double (`q=3`) are strictly within `MAX_KL = 8`.
- **23-Bit Limb Overflow Proof & `tPack` (`V`):** With `c <= 2^23 - 1`, `c^2 < 2^46 < 2^53`, `clo, chi < 2^23`, and `a0, a1, a2 < 2^23`, flushing every 32 iterations (`(i & 31) === 31`) plus post-loop flush bounds `max(s0, s3) < 2^51 < 2^53` and `max(s1, s2) = 4,503,598,553,628,736 < 2^52 < 2^53`. Verified exact `BigInt` equivalence across `500` adversarial/extremal trials (`c = 2^23 - 1`, `A = 2^69 - 1`), and confirmed `tPack` fits in non-negative signed `Int32Array` (`max = 0x7fffffff < 2^31`).
- **33 Tightened 2D Schatten-3 Norm Keys (`68` Sector Entries) (`V` / `C`):** Parsed all `45` `sectorData` and `224` `fallback` entries from `pure16_profile_sharpen_batch47.js` and confirmed bit-for-bit identity with Batch 22 and Batch 30 (along with `r`, `h3`, `H2`, `eta`, and `farRawSame` constants `85000`/`286000`). Independently confirmed elementwise `min(sectorData, fallback)` tightens exactly **`33` keys (`68` sector entries)**; because both tables are certified upper bounds on the same 2D transfer-matrix Schatten-3 norms, their elementwise minimum is a mathematically valid upper bound.

### Vector 2 — Bit-for-Bit Batch 34 `pure16` Census & Batch 22 `s14` Regression (`V` — PASS)

- Independently generated all `21` integer partitions of `16` into parts $\ge 3$ and confirmed exact coverage (`1` simple `[16]` + `18` in `ns16PartsNo12_13` + `[4, 12]` via `dfs12` + `[3, 13]` via `dfs13`).
- Verified bit-for-bit census match against Batch 34 and Batch 43 JSON: **`792,245`** orbits (`148,208` simple + `644,037` nonsimple), **`1,011,643,992`** supports (`255,905,082` N + `755,738,910` D), and **`2,106,695,304`** modes (`525,568,014` N + `1,581,127,290` D).
- Confirmed runtime hard assertions for `totalModes === WD * BigInt(totalRank)`, `wSum === Number(WD) * dim`, and `missing_spectra == 0` (immediate hard throw on any missing `extVec` in `vec()` and `nonzero()`).
- Confirmed Batch 22 `q = 3 E(s14, s14) === 0.000000335945` regression and `s14` census (`15,145` orbits, `6,484,644` supports) are enforced prior to `pure16` execution.

### Vector 3 — Neutral PSD Trace Dominance, `C(s16, ns16)`, `E(D16, D16)`, & `D16_INC` (`V` / `C` — PASS)

- Passed a `500`-trial adversarial random PSD matrix test verifying $E_{\mathrm{cov}}(S, S) \le E_{\mathrm{raw}}(S_1) + E_{\mathrm{raw}}(S_2) + 2\min(C_{\mathrm{raw}}(S_1, S_2), \sqrt{E_{\mathrm{raw}}(S_1) E_{\mathrm{raw}}(S_2)})$ for arbitrary nonzero means and positive diagonal weights.
- Independently replayed exact Q30 JSON arithmetic:
  - `farRawSame` monotonicity holds (`s16_self <= s16_self_raw`, `ns16_self <= ns16_self_raw` in both N and D).
  - `C(s16, ns16)`: Neutral `0.000000430813` (PSD `<` dir `0.000000513530`), Double `0.000000628009` (dir `<` PSD `0.000000687584`).
  - `E(pure16) = 0.000027297509` (`N = 0.000012745535`, `D = 0.000014551974`).
  - `E(D16, D16) = 0.002641961111` (`N = 0.000867198921`, `D = 0.001774762190`), including `C_PSD(pure16, mixed16)` (`N = 0.000092387305`, `D = 0.000146153635`).
  - All 6 even lower-degree crosses `C(D16, D4..D14)` replay bit-for-bit (`sum = 0.007827795040`, `2*sum = 0.015655590080`; odd degrees vanish identically by $\mathbb{Z}_2^3$ center symmetry), yielding **`D16_INC = 0.018297551191`** with zero missing terms.

### Vector 4 — Bonus `2*C(D16, (D>=17)_even)` `K=24`/`K=22` Splits & Exact `S = 10^30` Replay (`V` / `C` — PASS)

- Clean-room replay at `S = 10^30`:
  - Exact integer HC guard $s^{81} \le (p - 1)^{55}$ holds on all upstream HG grid points.
  - Dot `E(D>=16) === 143982203939565372038128425182` and `E(D>=17) = 0.064324460759`.
  - Confirmed odd degrees (`17, 19, 21, 23`) contribute identically `0` to even sectors in `range(17, K)`.
  - Verified `pure16_N` `K = 24` (`p = 1.7`) split `0.000250847259` and `pure16_D` `K = 22` (`p = 33/20`) split `0.000463025885`, giving `C(D16, (D>=17)_even) = 0.001480259135` (`N = 0.000691383395`, `D = 0.000788875741`) and **`2*C(D16, (D>=17)_even) = 0.002960518270`**.
  - Verified **`2*C(D<=16, D>=17) = 0.029989080626`**.
  - Verified all three full zero-missing-pieces $\beta = 1$ ledger totals:
    - **Old `D<=11` (`0.014396635984`):** **`0.169775507197`** (hyb `D9`) / **`0.169991103342`** (cons `D9`).
    - **Dot `aaed640` (`0.011391367138`) additive:** **`0.166770238351`** (hyb `D9`) / **`0.166985834496`** (cons `D9`).
    - **Dot `f6c57a3` (`0.011314772179`) additive:** **`0.166693643392`** (hyb `D9`) / **`0.166909239537`** (cons `D9`).

### Vector 5 — Cross-Batch Consistency (`V` — PASS)

- Verified all `14` ledger constants in `pure16_ledger_update_batch47.py` match Batch 45 bit-for-bit, all `17` even-degree lower self-caps (`D4..D14`) match Batch 22 and Batch 34 bit-for-bit, and all cross-batch anchor constants match Batches 37, 39, 41, 43, and 45 bit-for-bit at `10^-12`.
- Verified all `29` headline figures in [BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md](file:///D:/yang-mills-wilson-audit/m153/BATCH47-PURE16-PROFILE-SHARPENING-2026-12-26.md) match the clean-room replay bit-for-bit.
