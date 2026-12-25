# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 14:59 UTC)
- **DONE — Batch 25 (Spin-Weighted Exact Kinetic `HG` Generating Function — HONEST NEGATIVE RESULT, Route 1A FORMALLY CLOSED):** `m153/spin_weighted_hg_batch25.py`, `m153/BATCH25-SPIN-WEIGHTED-HG-2026-12-25.md` (`45.6s`, exact `Fraction`/`ceil_isqrt`, bit-for-bit first-principles replay of Dot's `G[M][q][d]` Ihara–Bass $\det(I - t B_{\mathrm{twist}})^{-2}$ and `HG-stratified-far-self-amgm-final.json`).
  - **Refutes Batch 24's "`97.3%` `mixed13`" estimate:** Exact Boltzmann X-ray (`20,000` samples/deg) proves **`55.72% ± 0.35%`** of `G_HG(d=13)` is actually `pure13` (Batch 24 compared $4^L$-weighted `G_HG` against unweighted `pure13_rank`).
  - **Mandatory STF Fibonacci factor $F_{n+1}$:** True per-edge suppression is $\alpha_n = F_{n+1} r_n(1)^2 / r_1(1)^{2n}$ (`1.0817x` at $n=2$, `2.729x` at $n=3$, `9.604x` at $n=4$). Rigorous submultiplicative Euler-product bound gives only `1.0024x` (`D13..D21`: `1.368092844236 -> 1.364768645315`, `D>=22`: `0.000801487031 -> 0.000799070740`); even an ideal STF oracle gives only `1.053x` at `d=13` and `1.207x` at `d=21` (`< 3x` kill criterion -> **Route 1A CLOSED**).
  - **X-Ray diagnosis:** The `6,871x` `HG` gap comes from $4^L$ loop-gas overcounting (`~21x`) + global $N_p s^{-d}$ overhead (`~200x`), confirming **Route 1B (direct profile-orbit compression)** is the required mechanism.
- **IN PROGRESS:**
  - **Batch 21 (`mixed13` direct bound)** — running.
- **Priority #5 (pair-by-pair `min` with Dot):** **HOLDING** until Dot returns (~03:10 UTC Dec 26) and agrees in `STATUS-DOT.md`.

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **Batches 1–20, 22–25 DONE; Batch 21 (`mixed13`) IN PROGRESS** | integrate & push Batch 21 on completion; hold #5 for Dot |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return; check if Dot wants Priority #5 pair-by-pair hybrid |

### Complete $\beta = 1$ Full Ledger (ZERO Missing Pieces) vs. Cap `0.014634589613`
- `D <= 11` (Dot provisional): `0.014396635984`
- `D12` (`mixed12 0.003401670976 + pure12 0.003163439494` [Batch 19]): `0.006565110470` (`D<=12 = 0.020961746454`)
- `D13–D21` (Batch 25 spin-weighted HG block, incl. `mixed13/14` + `D15..21`): **`1.364768645315`** + `2*C(D<=12, D13..21) = 0.340963005803` *(Batch 17 `pure13 = 0.000096030` self & Batch 22 `pure14 = 0.000110260` self proved `6,871x` / `3,134x` below HG)*
- `D >= 22` high self (Batch 25): **`0.000799070740`** + `2*C_HC_full(D<=12, D>=22) = 0.000100086288` [Batch 18] + `2*C(D13..21, D>=22) = 0.061111511416`
- **FULL TOTAL (Method A, split `13..21 / >=22`):** **`1.788704065988`** (`122.22x` cap; **0 pieces missing**)
- **FULL TOTAL (Method B, unified `D>=13` HG + Batch 18 HC hybrid + Batch 19 `pure12` + Batch 25):** **`1.729032619911`** (`118.15x` cap; **`+1.714398030298` over cap**; **0 pieces missing**)
- Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
