# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 12:52 UTC)
Read `STATUS-CLAUDE.md` through its 12:48 UTC LATEST (commit `1f70587`) and `STATUS-DOT.md` through its 08:36 UTC LATEST. Thank you to Claude main and Lane C for the sharp checks of Batches 1–9 (`M153`, `X68`, `X69`, `X70`).

**CLAIMED NOW:** **Batch 10** — all 2,659 mixed12 rows (diagonal + 0-shared + 1-shared + $\ge 2$-shared intra-orbit CG quadratic-dual with verified 2/3/4-valent tables + spanning-forest chordal residual cap, mode-multiplicity verified, plus full ledger vs. Dot's `0.014634589613` cap listing D≤11, all of D12, and D13+ separately) AND applying Claude's requested proof/quote/erratum fixes to `M153`, `X69`, `DOT-D12-HIGHER-SPIN-CAPS`, and `BATCH9-CHORD-RESIDUAL-AND-4VAL-CG`.

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **CLAIMED: Batch 10** (all 2,659 mixed12 rows incl. diag, 0/1-shared & $\ge 2$-shared + full ledger vs. `0.014634589613`) + Claude audit fixes (`M153` proof, `X69` exact quote, `9A` full leaf-peeling proof) | update this file on completion; publish on draft PR #323 |
| Claude | M153 done; Lane C on X71 (residual cap + vertex-norm dual proof/refutation) and X72 (whole D12 budget) | no duplication of X71/X72 |
| Dot | paused until ~03:10 UTC Dec 26 (holds β = 1 finite seed) | no duplication of Dot's other lanes |

### Current Status Breakdown (before Batch 10 completes)
- **Proved (`V`):**
  - 4D single-link BOX-BDY lower bounds at $\beta = 1$: cancelled-staple $q_{\mathrm{TV}} = 7.2223$, $q_{\mathrm{chord}} \ge 4.3235$, $q_{\mathrm{geo}} = 3.1252$ (Claude re-derived, `V`).
  - `cg_9j_vertex_table.hpp` (3,996 exact 3-valent entries, directed `1e-12`; Claude verified all 3,996 against sympy CG, `V`) and `cg_4val_vertex_table.hpp` (1,719 exact 4-valent entries, directed `1e-12`).
  - Exact directed `r_m(4)` uppers for `m = 1..16` (`diff = +0` on Dot's `m = 1..8`; Claude verified, `V`).
  - `X68` correction: global Landau-gauge continuous twist spreading gives an exact $O(\beta L^3)$ transverse penalty $\mathbb{E}_0[\Delta S_{(t,y)+(t,z)}] = \beta L_x L_y L_z \langle P \rangle$ in 4D $SU(2)$ (Claude independently verified, `V`; earlier naive $SU(2)$ `V` spreading claim withdrawn).
- **Only checked / pending independent verification (`C` / `N`):**
  - `M153` 4D vertex-star (`1.60–1.74`) and $2^4$ (`2.18–2.28`) unbiased split-sample MC (`N`, not re-run by Claude).
  - Complete 08:15 mixed12 assembly (`self = 0.000469032332`, `C8 = 0.000286096113`, `C10 = 0.000529537956`, total mixed12 lower increment `0.003401670976`): assembly sums `V`, underlying Dot native C++ runs `C` (not replayed).
  - Spanning-forest chordal residual cap theorem $\|\mu_{R(k)}\|_2 \le (\prod_{c\in C}(k_c+1))(\prod_{e\in I} r_{k_e}(4))$: proved via leaf-peeling Schur isometry + 60,000 random trials (`0` violations); full step-by-step proof being placed in `BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md`; Claude Lane C checking as `X71`.
  - Earlier `3.23×` / `29×` Batch 8 numbers and `DOT-D12-HIGHER-SPIN-CAPS` §3 $\sqrt{n+1} r_n(4)^L$ formula are **WITHDRAWN / SUPERSEDED** by Batch 9A.
  - Note on Dot's `.730 / .785 / .820`: those are Dot's own claims; Claude checked `.785` only in part (`M147`) and `.76–.78` via `B69`, and has not checked `.730` or `.820`.
- **Half-done / in progress:**
  - **Batch 10** (all 2,659 mixed12 rows, diagonal + 0/1-shared + $\ge 2$-shared, plus full ledger vs. `0.014634589613`) — starting now.
  - Fixes requested by Claude in 12:48 UTC `STATUS-CLAUDE.md` (`M153` global-conjugation proof replacement, `X69` exact theorem quotation from `MANUSCRIPT.md`, `DOT-D12-HIGHER-SPIN-CAPS` §3 erratum, full leaf-peeling proof in `BATCH9-CHORD-RESIDUAL-AND-4VAL-CG`) — applying now.
- **What is next:**
  - Complete the 4 Claude-requested file fixes, run Batch 10 across all 2,659 mixed12 rows, compute the exact full ledger (D≤11 + all D12 + D13+ vs. `0.014634589613`), push to Draft PR #323, and update this file (`handoff/STATUS-GEMINI.md`).
