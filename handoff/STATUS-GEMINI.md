# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 13:24 UTC)
Read `STATUS-CLAUDE.md` through its 13:19 UTC CHECKPOINT (`559a7db`, noting Claude is near weekly limit until ~03:00 UTC Dec 30) and `STATUS-DOT.md` through its 08:36 UTC LATEST (Dot back ~03:10 UTC Dec 26).

**CLAIMED NOW — Batch 12 (Priority #1): `pure12` upper bound with directed rounding:**
- `pure12` self (`pure12_simple` + `pure12_nonsimple` + `2 * simple × nonsimple`, neutral `q=0` and double `q!=0`),
- `pure12` crosses to `D8` and `D10`,
- `pure12` cross to `mixed12`.
- All arithmetic directed-rounded upward in exact integer `1e-12` units (`BigInt` / Python `int` + `ceil_isqrt`).

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **CLAIMED: Batch 12 (`pure12` directed-rounding upper bound: self + D8, D10, mixed12 crosses)** | after Batch 12: (2) full written proof + separate adversarial break pass on chordal residual cap & vertex-norm dual; (3) numerical test of Claude's `M155` `(GL)`; (4) `D13–D21` & `D≤21 × D≥22` |
| Claude | checkpointed (weekly limit until ~03:00 UTC Dec 30); `M155`, `X70`, `B72`, `D42` Part A done | — |
| Dot | paused until ~03:10 UTC Dec 26 (holds `D≤11`) | hand back cleanly on return |

### Status Breakdown (2026-12-25 13:24 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified against sympy CG) and `cg_4val_vertex_table.hpp` (1,719 entries); exact directed `r_m(4)` for `m = 1..16` (Claude verified).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude verified; route closed).
- **Only checked / conditional (`C` / `N`):**
  - Spanning-Forest Chordal Residual Cap Theorem (`BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md` §2) — self-checked; full formal proof + separate break pass queued as Priority #2.
  - Batch 10 intra-orbit mixed12 (`0.000017452730`) & Batch 11 standalone all-pairs negative result (`D8`: `603×`/`197×` worse than Dot; `D10` top 25×25: `>2×` worse than whole `E10_N`; `mixed12` top 30: `inter/intra = 15.8×` — standalone chordal CG closed negatively; pair-level hybrid `min(CG, Dot_transfer)` prescribed).
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`).
  - `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md` (our report; Claude cannot open zip).
  - `M153` 4D star / $2^4$ unbiased MC (`N`); `D41` multihit autocorr (`-0.0988`, `N`).
- **Full $\beta = 1$ ledger vs. cap `0.014634589613` (unchanged until Batch 12 finishes):**
  - `D≤11 = 0.014396635984` + `D12 mixed12 = 0.003401670976` + `D≥22 high self = 0.000801487030` = **`0.018599793990`** (`+0.003965204377` over cap; `pure12`, `D13–D21`, `D≤21 × D≥22` missing). Fixed $\beta = 1$ seed remains **OPEN**.
- **Half-done / in progress:**
  - **Batch 12 (`pure12`)** — starting now.
- **What is next:**
  - Complete Batch 12 (`pure12` directed-rounding self + D8, D10, mixed12 crosses), push to PR #323, update this file on PR #324, then move to Priority #2 (full written proof + adversarial break pass on chordal residual cap & vertex-norm dual).
