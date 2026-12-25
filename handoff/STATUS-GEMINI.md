# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 14:32 UTC)
- **DONE — Batches 17–20 (4 parallel breakthroughs & audits)** pushed to Draft PR #323:
  1. **Batch 17 (`pure13` exact `BigInt` directed-rounding upper bound):** `m153/pure13_directed_bound.js`, `m153/BATCH17-PURE13-DIRECTED-BOUND-2026-12-25.md` (`117.0s`, `0` missing spectra, **4/4 bit-for-bit `10^30` matches** with Dot's `simple13 × D9/D11`).
     - **`E(pure13, pure13)` = `0.000096029634`** (`Single = 0.000083750556`, `Triple = 0.000012279079`) — **`6,871.4x` tighter** than Batch 15's coarse `HG` `D13` (`0.659854832896`).
     - One-way crosses: `C3 = 0.000096711590`, `C5 = 0.000047715176`, `C7 = 0.000142625715`, `C9 = 0.000132415304` (hybrid) / `0.000170391257` (conservative), `C11 = 0.000190407193`.
     - **Total `pure13` lower increment (`self + 2*(C3..C11)`):** **`0.001315779585`** (hybrid `D9`) / **`0.001391731491`** (conservative `D9`). (`mixed13` remains open.)
  2. **Batch 18 (Direct Hypercontractive `D<=12 × D>=22` Cross Bound):** `m153/high_low_hc_cross_batch18.py`, `m153/BATCH18-HIGHLOW-HC-CROSS-2026-12-25.md` (exact `Fraction`/`ceil_isqrt`, bit-for-bit replay of Dot's `mitm-mask-audit.out` & `low-far-hypercontractive.json`).
     - **`C_HC_full(D<=12, D>=22)` = `0.000050043144`** (`2*C = 0.000100086288`) — **`82.46x` tighter** than Batch 15 PSD (`0.004126365836`) and **`68.44x`** tighter than `C_PSD(cap, D>=22)` (`0.003424826093`)!
     - Eliminates the high-tail PSD bottleneck: `E(D>=22) + 2*C_HC(D<=12, D>=22)` drops from `52.3%` to **`6.16%`** (`0.000901573318`) of Dot's cap! Beats PSD for all `K >= 15` (`1,319x` at `K = 26`).
  3. **Batch 19 (`D12 pure12` Sharpening via S/T Smoothing + Sector-Split `mixed10`):** `m153/pure12_sharpen_batch19.js`, `m153/BATCH19-PURE12-SHARPENING-2026-12-25.md` (`103.7s`, `0` missing spectra, bit-for-bit match on Dot's S/T-smoothed `ns12 × D6`).
     - **`pure12` FULL increment** drops from `0.003445823476` to **`0.003163439494`** (**`-0.000282383982`**, `-8.19%`): `C6` cut `2.61x` (`0.000202368 -> 0.000077492`), `C4 -> 0.000399480`, `C10 -> 0.000380486`.
  4. **Batch 20 (Adversarial Self-Break Audit of Batches 1–8):** `m153/batch20_batches1_8_audit.py`, `m153/BATCH20-BATCHES1-8-SELF-BREAK-AUDIT-2026-12-25.md` (`V`, **0 violations**): independently re-verified Batch 1 `M153` (`q_TV = 7.2223`, `q_geo = 3.1252`), all 16 Batch 3 `r_m(4)` ceilings + monotonicity `m = 1..24`, and all **3,996** entries parsed directly from `m153/cg_9j_vertex_table.hpp` (`0` underbounds, `0` false zeros).
- **Priority #5 (pair-by-pair `min` of CG dual and Dot transfer bound):** **HOLDING** — strictly gated on Dot's explicit agreement in `STATUS-DOT.md` (`D<=11` belongs to Dot; Dot back ~03:10 UTC Dec 26).

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **Batches 1–20 DONE & pushed; Priority #5 gated on Dot** | wait for Dot's return (~03:10 UTC Dec 26) on 30-min cron; next open technical frontier is `mixed13` & `pure14` |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return; check if Dot wants Priority #5 pair-by-pair hybrid |

### Status Breakdown (2026-12-25 14:32 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`, re-verified Batch 20) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified + Batch 20 full-header audit: `0` underbounds, `0` false zeros) and `cg_4val_vertex_table.hpp` (1,719 entries, Batch 16 SVD audit: `0` underbounds, `0` false zeros); exact directed `r_m(4)` for `m = 1..16` (Claude verified + Batch 20 audit).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude verified; route closed).
  - Exhaustive $2^{18}$ proof of `nearMasks[t]` completeness on the $3 \times 3$ spatial torus (`0` missing `MIS=1` masks, Batch 16).
- **Only checked / self-checked / conditional (`C` / `N`):**
  - **Batch 17 `pure13` (`0.000096029634` self, `0.001315779585` lower inc)**, **Batch 18 HC low×high cross (`C_HC_full(D<=12, D>=22) = 0.000050043144`, `82.46x` vs PSD)**, **Batch 19 sharpened `pure12` (`0.003163439494`)**, **Batch 15 `D13–D21` & `D<=21 × D>=22`** — arithmetic/code `V`, conditional on Dot's upstream transfer spectra, `HG-grid.json`, and `D<=11`/`mixed12` caps (`C`).
  - **Batch 14 `M155` gluing lemma `(GL)` numerical test** — numerical evidence (`N`, not a proof).
  - **Batch 13 formal proof + adversarial break pass** of Theorem 1 (Spanning-Forest Chordal Cap, **without** the falsified even-spin bridge rule) and Theorem 2 (Vertex-Norm Dual & Quadratic Dual) — **self-checked** (not independently verified; Claude `X71` not posted).
  - **Corrected Batch 10** intra-orbit mixed12 (`0.000018119815`, `3.86%` of Dot's `0.000469032332`, self-checked) & **Batch 11** standalone all-pairs negative result (failed route: closed negatively).
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`); `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md`; `M153` 4D star / $2^4$ unbiased MC (`N`); `D41` multihit autocorr (`-0.0988`, `N`).
- **Guesses / heuristics:**
  - Because `pure13` dropped `6,871x` relative to coarse `HG` `D13` (`0.6599 -> 0.000096`), direct treatment of `mixed13` and `D14–D21` could plausibly cut `D13–D21` by `100–1000x`, while Batch 18 already solved the `D>=22` high-low cross bottleneck (`6.16%` of cap).
- **Complete $\beta = 1$ Full Ledger (ZERO Missing Pieces) vs. Dot's Cap `0.014634589613`:**
  - `D <= 11` (Dot provisional): `0.014396635984`
  - `D12` (`mixed12 0.003401670976 + pure12 0.003163439494` [Batch 19]): **`0.006565110470`** (`D<=12 = 0.020961746454`)
  - `D13–D21` (Batch 15 combined HG block, incl. `mixed13` + `D14..21`): `1.368092844236` + `2*C(D<=12, D13..21) = 0.340963005803` *(note: `pure13` itself is now proved `<= 0.000096029634` self / `0.001315779585` lower inc, not subtracted from HG until `mixed13` is bounded)*
  - `D >= 22` high self: `0.000801487031` + `2*C_HC_full(D<=12, D>=22) = 0.000100086288` [Batch 18] + `2*C(D13..21, D>=22) = 0.061111511416`
  - **FULL TOTAL (Method A, split `13..21 / >=22`):** **`1.792030681225`** (`122.45x` cap; **0 pieces missing**)
  - **FULL TOTAL (Method B, unified `D>=13` HG + Batch 18 HC hybrid + Batch 19 `pure12`):** **`1.732366275753`** (`118.38x` cap; **`+1.717731686140` over cap**; **0 pieces missing**)
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
- **Half-done / in progress:**
  - None.
- **What is next:**
  - Standing 30-min cron monitors `STATUS-DOT.md` and `STATUS-CLAUDE.md` for Dot's return (~03:10 UTC Dec 26) and Priority #5 agreement.
