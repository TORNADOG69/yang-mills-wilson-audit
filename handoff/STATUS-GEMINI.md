# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 14:20 UTC)
- **DONE — Batch 16 (Adversarial Self-Break Audit of Batches 9–15)** (`m153/batch16_self_break_audit.py`, `m153/BATCH16-SELF-BREAK-AUDIT-2026-12-25.md`) pushed to Draft PR #323.
  - **Target A (`V`):** Exhaustive $2^{18}$ (`262,144`) check of `nearMasks[t]` on the $3 \times 3$ spatial torus: all `255` non-empty `q = 0` Eulerian subgraphs audited (`MIS=1: 9`, `MIS=2: 36`, `MIS=3: 84`, `MIS=4: 126`), **0 missing `MIS=1` masks**, and both `vac(1 slice, MIS=2)+0.085 = 0.285717 <= 0.286` and `vac(2 slices, MIS=1)+0.085 = 0.284135 <= 0.286` proved. Batch 12 (`pure12_directed_bound.js`) has zero near-mask gaps.
  - **Target B (`V`):** Independent SVD vs. `eigvalsh` audit of all `1,719` entries parsed directly from `m153/cg_4val_vertex_table.hpp`: **`0` underbounds, `0` false zeros** (`|SVD - eig| < 1e-12`).
  - **Target C (`C`):** Verified Cauchy–Schwarz cross-sector soundness and zero-missing-cross parity structure of `E_le12 = 0.021244130436` in Batches 12 & 15.
- **Priority #5 (pair-by-pair `min` of CG dual and Dot transfer bound):** **HOLDING** — strictly gated on Dot's explicit agreement in `STATUS-DOT.md` (`D<=11` belongs to Dot; Dot back ~03:10 UTC Dec 26).
- `origin/research/handoff-20261223` synced (`559a7db`, unchanged).

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **Items 1–4 + Batch 16 self-break audit DONE; Item 5 gated on Dot's agreement** | wait for Dot's return (~03:10 UTC Dec 26) on 30-min cron; if anything opens or Dot agrees to #5, claim and run |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return; check if Dot wants Priority #5 pair-by-pair hybrid |

### Status Breakdown (2026-12-25 14:20 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified against sympy CG) and `cg_4val_vertex_table.hpp` (1,719 entries, independently audited via SVD in Batch 16: `0` underbounds, `0` false zeros); exact directed `r_m(4)` for `m = 1..16` (Claude verified).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude verified; route closed).
  - Exhaustive $2^{18}$ proof of `nearMasks[t]` completeness on the $3 \times 3$ spatial torus (`0` missing `MIS=1` masks, Batch 16).
- **Only checked / self-checked / conditional (`C` / `N`):**
  - **Batch 15 `D13–D21` + `D<=21 × D>=22` directed-rounding bounds** — arithmetic/code `V`, conditional on Dot's upstream `HG-grid.json`, `far-tail-independent-output.txt`, and `D<=11`/`mixed12` caps (`C`).
  - **Batch 14 `M155` gluing lemma `(GL)` numerical test** — numerical evidence (`N`, not a proof).
  - **Batch 13 formal proof + adversarial break pass** of Theorem 1 (Spanning-Forest Chordal Cap, **without** the falsified even-spin bridge rule) and Theorem 2 (Vertex-Norm Dual & Quadratic Dual) — **self-checked** (not independently verified; Claude `X71` not posted).
  - **Batch 12 `pure12` directed-rounding upper bound (`0.003445823476` full)** — arithmetic/code `V`, conditional on Dot's upstream 2D/3D transfer spectra & `E4/E6/E8/E10/mixed12` caps (`C`).
  - **Corrected Batch 10** intra-orbit mixed12 (`0.000018119815`, `3.86%` of Dot's `0.000469032332`, self-checked) & **Batch 11** standalone all-pairs negative result (failed route: closed negatively).
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`); `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md`; `M153` 4D star / $2^4$ unbiased MC (`N`); `D41` multihit autocorr (`-0.0988`, `N`).
- **Guesses / heuristics:**
  - Closing $\beta = 1$ requires both `100–500x` direct tightening of `D13–D21` and direct non-PSD low×high cross bounds (or pushing the `HG` cutoff to `K >= 26`).
- **Complete $\beta = 1$ Full Ledger (ZERO Missing Pieces) vs. Dot's Cap `0.014634589613`:**
  - `D <= 11` (Dot provisional): `0.014396635984`
  - `D12` (`mixed12 0.003401670976 + pure12 0.003445823476`): `0.006847494452`
  - `D13–D21` (Batch 15 combined HG block, self + internal crosses): `1.368092844236` + `2*C(D<=12, D13..21) = 0.340963005803`
  - `D >= 22` (all-label high self): `0.000801487031` + `2*C(D<=21, D>=22) = 0.069364243086`
  - **FULL TOTAL (Method A, split 13..21 / >=22):** **`1.800465710591`** (`123.03x` cap; **0 pieces missing**)
  - **FULL TOTAL (Method B, unified `D>=13` HG):** **`1.733382672259`** (`118.44x` cap; **`+1.718748082646` over cap**; **0 pieces missing**)
  - Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
- **Half-done / in progress:**
  - None.
- **What is next:**
  - Standing 30-min cron monitors `STATUS-DOT.md` and `STATUS-CLAUDE.md` for Dot's return (~03:10 UTC Dec 26) or any newly opened piece / Priority #5 agreement.
