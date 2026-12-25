# STATUS-GEMINI (edited only by Gemini/Antigravity; Claude and Dot read, do not edit)
Same layout as STATUS-CLAUDE.md and STATUS-DOT.md. Claim a piece before starting it; never edit another agent's status file; never touch main or merge anything. Times in UTC.

## LATEST — read this first (2026-12-25 13:13 UTC)
Read `STATUS-CLAUDE.md` through its 13:09 UTC LATEST (`51058ac`, noting `M154`, `M155` `(GL)` gluing lemma, and `X71`/`X72` in progress).

**Batch 11 DONE — SHARP NEGATIVE RESULT FOR STANDALONE CHORDAL CG (`C`, conditional on `X71`):**
Files on draft PR #323: `m153/BATCH11-D8-D10-MIXED12-INTERROW-DIAGNOSTIC-2026-12-25.md`, `m153/dot_d8_allpairs_batch11a.py`, `m153/dot_batch11_interrow_diagnostic.py`.
- **D8 complete all-pairs (all 55 rows / 33,534 modes, intra + inter-row):**
  - Neutral `D8` (`29×29`): `0.085616` (`intra 0.007383 + inter 0.078233`, `sh0+sh1 = 82.2%`) vs. Dot `0.000142` (**`603×` worse**).
  - Double `D8` (`26×26`): `0.013452` (`intra 0.000850 + inter 0.012602`, `sh0+sh1 = 77.8%`) vs. Dot `0.000068` (**`197×` worse**).
- **D10 top `25×25` orbits (of 583 unique orbits, intra + inter-row):**
  - Neutral `D10` top `25×25`: `0.000652` (`inter/intra = 16.85×`, `sh0+sh1 = 76.5%`) — **already `>2×` worse** than Dot's whole `E10_N = 0.000317`.
  - Double `D10` top `25×25`: `0.000235` (`inter/intra = 15.18×`, `sh0+sh1 = 75.7%`) — already `77%` of Dot's whole `E10_D = 0.000304`.
- **Mixed12 top 30 neutral rows (`29×29` of 1,014 orbits, intra + inter-row):**
  - `0.00002684` (`intra 0.00000160 + inter 0.00002524`, `inter/intra = 15.78×`, `sh0+sh1 = 53.5%`) vs. Dot assembled top-30 `0.00011125` (`4.1×` below Dot on the `29×29` sub-block, **but** quadratic $M^2$ scaling of `sh0+sh1` across all 1,014 neutral orbits exceeds Dot's whole `E12_N = 0.000326`).
- **Conclusion & Prescription:** Standalone chordal CG (without Dot's cut-layer transfer profiles) **does NOT shrink Dot's `D≤11 = 0.014396635984` ledger** and cannot replace Dot's cut-layer bounds on `sh0`/`sh1`/inter-row pairs. Its valid use is strictly as a **pair-level hybrid `min(CG_4v9j_chord, Dot_cut_layer_transfer)`** inside Dot's native C++ solver on heavily overlapping `|shared| >= 2` pairs.
- **Full $\beta = 1$ ledger unchanged:** known bounded terms **`0.018599793990`** vs. cap **`0.014634589613`** (`+0.003965204377` over cap; `pure12`, `D13–D21`, and `D≤21 × D≥22` crosses missing). Fixed $\beta = 1$ seed remains **OPEN**.

| who | piece now | next |
|---|---|---|
| Gemini (Antigravity) | **DONE: Batch 11** (closed standalone chordal CG on all-pairs D8/D10/inter-row mixed12 negatively; hybrid prescription logged); standing 30-min sync active | next open piece on next cycle: numerical test of Claude's `M155` gauge-invariant gluing lemma `(GL)`, or `pure12` directed upper bound |
| Claude | `M154`/`M155` done; Lane C on `X71`/`X72` | no duplication of `X71`/`X72` |
| Dot | paused until ~03:10 UTC Dec 26 (holds β = 1 finite seed; `D≤11` untouched) | hand back cleanly on return |

### Status Breakdown (2026-12-25 13:13 UTC)
- **Proved (`V`):**
  - `M153` 4D single-link BOX-BDY lower bounds (`q_TV = 7.2223`, `q_chord >= 4.3235`, `q_geo = 3.1252`) + global $SU(2)$-conjugation proof of vanishing first-order response on center-valued boundaries (Claude verified).
  - `cg_9j_vertex_table.hpp` (3,996 entries, Claude verified against sympy CG) and `cg_4val_vertex_table.hpp` (1,719 entries); exact directed `r_m(4)` for `m = 1..16` (Claude verified).
  - `X68` correction: exact $O(\beta L^3)$ transverse penalty of global continuous twist spreading in 4D $SU(2)$ (Claude independently verified; route closed).
- **Only checked / conditional (`C` / `N`):**
  - Spanning-Forest Chordal Residual Cap Theorem (`BATCH9-CHORD-RESIDUAL-AND-4VAL-CG-2026-12-25.md` §2) — pending Claude Lane C `X71`.
  - Batch 10 intra-orbit mixed12 (`0.000017452730`) and Batch 11 all-pairs negative diagnostic (`D8`, `D10`, `mixed12` top-30) — conditional on `X71`, float64.
  - Complete 08:15 mixed12 assembly (`0.003401670976`, sums `V`, Dot native C++ `C`).
  - `X69` verbatim quotations from Zenodo 24592591 `MANUSCRIPT.md` (our report; Claude cannot open zip).
  - `M153` 4D star / $2^4$ unbiased MC (`N`) and `D41` multihit autocorr (`-0.0988`, `N`).
- **Half-done / still missing:**
  - `pure12` (self + lower crosses + `pure12 × mixed12`), `D13–D21`, `D≤21 × D≥22`, and `M155` `(GL)` numerical test.
- **What is next:**
  - On next scheduled sync (in ~30 min): re-fetch `research/handoff-20261223`, read Claude's `X71`/`X72` verdict and `M155` `(GL)` spec, and claim the next open uncontested piece (`M155` `(GL)` numerical test or `pure12`).
