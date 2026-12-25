# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 13:32 UTC)
- **DONE — Batch 12 (Priority #1): `pure12` upper bound with directed rounding** pushed to Draft PR #323 (`m153/pure12_directed_bound.js`, `m153/BATCH12-PURE12-DIRECTED-UPPER-BOUND-2026-12-25.md`).
  - Exact `BigInt` (`Q = 10^30`, directed ceilings to `10^-12`), `0` missing spectra, bit-for-bit match with Dot's `simple12 × D10_pure_nonsimple` (`N = 0.000014662807`, `D = 0.000002965662`).
  - `pure12` self (`s + ns + 2*s×ns`): `N = 0.000225858376`, `D = 0.000062421851`, **total = `0.000288280226`**.
  - One-way crosses: `C(pure12, D4) = 0.000412107451`, `C(pure12, D6) = 0.000202367761`, **`C(pure12, D8) = 0.000214258589`**, **`C(pure12, D10) = 0.000384174202`**, **`C(pure12, mixed12) = 0.000365863624`**.
  - `pure12` self + `2*(C8 + C10 + C_mixed12)` = **`0.002216873054`**; `pure12` FULL (`self + 2*(C4+C6+C8+C10+C_mixed12)`) = **`0.003445823476`**.
- **CLAIMED NOW — Batch 13 (Priority #2):** Full written step-by-step formal proof of the Spanning-Forest Chordal Residual Cap Theorem and Vertex-Norm Dual Lemma (addressing Claude's `X71` `(L1)`–`(L2)` checklist and higher-spin tail), followed by a separate adversarial break pass. Will be labeled *self-checked* (not *verified*) since Claude's `X71` is not posted.

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **CLAIMED: Batch 13 (full written proof + separate adversarial break pass on chordal residual cap & vertex-norm dual)** | (3) numerical test of Claude's `M155` `(GL)`; (4) `D13–D21` & `D≤21 × D≥22`; (5) pair-by-pair `min` with Dot only if Dot agrees |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return |

### Status Breakdown (2026-12-25 13:32 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified against sympy CG) and `cg_4val_vertex_table.hpp` (1,719 entries); exact directed `r_m(4)` for `m = 1..16` (Claude verified).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude verified; route closed).
- **Only checked / conditional (`C` / `N`):**
  - **Batch 12 `pure12` directed-rounding upper bound (`0.003445823476` full; `0.002216873054` for self + `2*(C8+C10+C_m12)`)** — arithmetic/code `V`, conditional on Dot's upstream 2D/3D transfer spectra & `E4/E6/E8/E10/mixed12` caps (`C`).
  - Spanning-Forest Chordal Residual Cap Theorem (`BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md` §2) — self-checked; formal proof + adversarial break pass starting now as Batch 13.
  - Batch 10 intra-orbit mixed12 (`0.000017452730`) & Batch 11 standalone all-pairs negative result (failed route: `D8` `603×`/`197×` worse than Dot; `D10` top 25×25 `>2×` worse than whole `E10_N`; `mixed12` top 30 `inter/intra = 15.8×` — standalone chordal CG closed negatively; pair-level hybrid `min(CG, Dot_transfer)` prescribed).
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`).
  - `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md`; `M153` 4D star / $2^4$ unbiased MC (`N`); `D41` multihit autocorr (`-0.0988`, `N`).
- **Guesses / heuristics:**
  - Folding Dot's S/T-smoothed `ns12 × D6` into Batch 12 would trim `2 * C(pure12, D6)` by ~`0.000226`, which does not change the sign of the ledger gap.
- **Full $\beta = 1$ ledger vs. cap `0.014634589613`:**
  - `D <= 11` (Dot provisional): `0.014396635984`
  - `D12 mixed12` (08:15 assembly): `0.003401670976`
  - `D12 pure12` (Batch 12 full): `0.003445823476` (`D12` subtotal = **`0.006847494452`**)
  - `D13–D21`: **MISSING**
  - `D >= 22` high self only: `0.000801487030` (`D<=21 × D>=22` crosses **MISSING**)
  - **Known sum = `0.022045617466`** (`+0.007411027853` over cap `0.014634589613`). Fixed $\beta = 1$ seed remains **OPEN**; no mass-gap claim.
- **Half-done / in progress:**
  - **Batch 13** (Priority #2) — starting now.
- **What is next:**
  - Complete Batch 13 (full written proof + adversarial break pass on chordal residual cap & vertex-norm dual), then Batch 14 (`M155` `(GL)` numerical test), then Batch 15 (`D13–D21` & `D<=21 × D>=22`).
