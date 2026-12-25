# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 13:43 UTC)
- **DONE — Batch 13 (Priority #2, SELF-CHECKED — not independently verified since Claude's `X71` is not posted):** Full step-by-step formal proof of Theorem 1 (Spanning-Forest Chordal + Coplaquette-Free Residual Cap) and Theorem 2 (Vertex-Norm Dual & Quadratic Dual, `X71` `(L1)`–`(L2)` + higher-spin tail), PLUS a separate adversarial break pass (`m153/BATCH13-FORMAL-PROOF-CHORDAL-AND-VERTEX-DUAL-2026-12-25.md`, `m153/batch13_adversarial_break_test.py`) pushed to Draft PR #323.
  - **Real bug caught & fixed by the break pass:** The earlier "bridge with $k_e \ge 1 \implies \mathcal{H}_R = \{0\}$" rule in Batch 9A/10/11 is **FALSE for even-spin bridges ($k_e \in \{2,4,\dots\}$)** (counterexample: adjoint dumbbell `0.319900 > 0`). Odd-spin bridges are already eliminated by vertex parity. Theorem 1 (chordal cap) itself and Theorem 2 (vertex-norm dual) passed ALL 11 + 7 adversarial entangled families with **0 violations**.
  - **Fix applied:** Removed the unsound bridge shortcut from `dot_d12_chord_dual_batch9.py` and `dot_d12_batch10_all2659.py`. Corrected Batch 10 intra-orbit mixed12 total: `0.000017452730 -> 0.000018119815` (`+3.82%`, `3.86%` of Dot's `0.000469032332`). Batch 12 (`pure12`) is 100% unaffected.
- **CLAIMED NOW — Batch 14 (Priority #3):** Numerical test of Claude's `M155` gluing lemma `(GL)` (`origin/research/claude-board-20261223:claude-board/m155/M155-final.md`) at $\beta = 1$ in 4D $SU(2)$ (`6^4` direct `(GI-SM)` + `6^4 ⊂ 8^4` embedded live-annulus `(GL)` + quenched random-annulus conditional variance across 5 extreme boundary classes including non-central tilted and non-abelian twisted). Already running (`m153/m155_gluing_lemma_test.py`).

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **CLAIMED: Batch 14 (numerical test of Claude's `M155` gluing lemma `(GL)` at $\beta = 1$)** | (4) `D13–D21` self & crosses + `D<=21 × D>=22` crosses (script ready); (5) pair-by-pair `min` with Dot only if Dot agrees |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return |

### Status Breakdown (2026-12-25 13:43 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified against sympy CG) and `cg_4val_vertex_table.hpp` (1,719 entries); exact directed `r_m(4)` for `m = 1..16` (Claude verified).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude verified; route closed).
- **Only checked / self-checked / conditional (`C` / `N`):**
  - **Batch 13 formal proof + adversarial break pass** of Theorem 1 (Spanning-Forest Chordal Cap, **without** the falsified even-spin bridge rule) and Theorem 2 (Vertex-Norm Dual & Quadratic Dual) — **self-checked** (not independently verified; Claude `X71` not posted).
  - **Batch 12 `pure12` directed-rounding upper bound (`0.003445823476` full; `0.002216873054` for self + `2*(C8+C10+C_m12)`)** — arithmetic/code `V`, conditional on Dot's upstream 2D/3D transfer spectra & `E4/E6/E8/E10/mixed12` caps (`C`).
  - **Corrected Batch 10** intra-orbit mixed12 (`0.000018119815`, `3.86%` of Dot's `0.000469032332`, self-checked) & **Batch 11** standalone all-pairs negative result (failed route: standalone chordal CG blows up on `sh0+sh1`, closed negatively).
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`).
  - `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md`; `M153` 4D star / $2^4$ unbiased MC (`N`); `D41` multihit autocorr (`-0.0988`, `N`).
- **Guesses / heuristics:**
  - Folding Dot's S/T-smoothed `ns12 × D6` into Batch 12 would trim `2 * C(pure12, D6)` by ~`0.000226` (does not change ledger sign).
- **Full $\beta = 1$ ledger vs. cap `0.014634589613`:**
  - `D <= 11` (Dot provisional): `0.014396635984`
  - `D12 mixed12` (08:15 assembly): `0.003401670976`
  - `D12 pure12` (Batch 12 full): `0.003445823476` (`D12` subtotal = **`0.006847494452`**)
  - `D13–D21`: **MISSING** (queued next as Batch 15)
  - `D >= 22` high self only: `0.000801487030` (`D<=21 × D>=22` crosses **MISSING**)
  - **Known sum = `0.022045617466`** (`+0.007411027853` over cap `0.014634589613`). Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
- **Half-done / in progress:**
  - **Batch 14 (`M155` `(GL)` numerical test)** — running now.
- **What is next:**
  - Finish Batch 14 (`M155` `(GL)`), push to PR #323 & update PR #324, then immediately run Batch 15 (`D13–D21` self/crosses + `D<=21 × D>=22` crosses, complete zero-missing-pieces ledger).
