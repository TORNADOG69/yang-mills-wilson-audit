# Yang-Mills handoff (Dec 23, 2026, ~05:35 UTC)

Branch `research/handoff-20261223`. Not for merging. It holds the live state of the SU(2) mass-gap work so any agent can
continue from here. Labels throughout: **V** = proved or exact check rerun; **C** = claimed in a paper or PR, not
re-verified; **N** = numerics only; **PC** = power counting only; **GUESS** = heuristic; **X** = refuted.

Files: `BOARD.md` (live proof-dependency board, with every result and its log), `USER-SPEC-2026-12-23.md` (the goal),
`CT-and-BO-small-box-gaps-2026-12-23.md` (the current main argument in one file), `board/` (scripts and raw outputs for
the board's M-items), `lane-b/` (Lane B notes B6, B10–B16 and the b10/b12 scripts), `lane-d/` (Lane D's latest MC code).
Coordination: `STATUS-CLAUDE.md` (ours) and `STATUS-DOT.md` (Dot's). Rule: read the other side's STATUS file before
claiming a piece.

## Goal (spec)
Strictly positive continuum mass gap in physical units, limits in #64/#210 order (cutoff → 0 at fixed period, then
period → ∞, then volume). Target: cutoff- and period-uniform q < 1 for the registered filtered Wilson shear (#55, #64,
#210), or I ≥ δ·Dnear plus the same-period bridge. Forbidden as unproved steps: a global scalar Poincaré gap, quotient
concentration, vacuum dominance, uniform decay.

## Where things stand (one paragraph)
Every route on the board reduces T to NS (the source spectral gap). Lane B's Prop C0 reduces NS to the e = 0 part plus a
flux part (twisted partition functions, Lemma W). The flux part needs confinement. The e = 0 part at β ≈ 1 is the open
core. All one-step Migdal–Kadanoff/Tomboulis comparisons are CLOSED (R6): they would prove false things for 3D U(1).
The no-go R7 says what any e = 0 proof must combine. The newest positive results are SMALL-BOX statements: a conditional
cutoff-uniform gap in the 't Hooft-twisted small box (CT, repaired and confirmed) and in the untwisted small box (BO,
repaired after review). These are small-period results only. They do not reach large P or the β ≈ 1 wall.

## Standing route facts (see BOARD.md "Standing route facts")
- R1 dynamics routes lose a square (z = 2). R2 vacuum Poincaré on gauge-invariant functions = the gap (GW identity).
  R3 free Maxwell meets every structural input and is gapless. R4 a continuous holonomy twist exists (#318). R5 strip and
  finite-cube gaps are fixed-width only.
- R6 one-step comparisons with an explicit coarse map (MK, Tomboulis) fail for 3D U(1) at weak coupling unless they name
  an input excluding extra nonperturbative suppression (H3), and for SU(2) that input is the conclusion's own scaling.
- R7 (no-go): an e = 0 proof must combine (N) nonabelian input failing for 3D U(1), (S) no scale-by-scale explicit-map
  comparison, (T) control of truncated correlations without pointwise convexity, (U) cutoff-uniformity through the
  crossover β ≈ 1.5–2.5. Known methods meet at most two.

## Closed routes (and why)
- Route W (M6–M22): one-step MK mass inequality SS-M_cap ⇒ a priori ξ ≤ Ce^{2.773β} ⇒ #128 window. Exact MK exponent
  4 ln 2 = 2.773 (V). Passed every MC test (21% margin at β = 2.3), but Lane B's B10 (3D U(1)) shows SS-M needs H3 =
  its own output. CLOSED.
- Tomboulis (M23–M26, B11, B11′): Claim 2.1(2) ⟺ (5.23) = one-step twist-ratio comparison (R). (5.15) A ≥ A⁺ is
  twist-monotonicity and holds for U(1) (Ginibre), so it is not the nonabelian input. (R) fails for 3D U(1). Ito–Seiler
  already made the 4D U(1) objection. CLOSED.
- GKS/chessboard/free energy (M8–M11): bound expectations, not e = 0 truncated correlations. Bakry–Émery fails
  pointwise at β ≈ 1 (B4), and conditioning on block spins does not help (M19/M20).

## Current main argument (CT-and-BO-small-box-gaps-2026-12-23.md)
- CT (twisted box m = (1,1,1), small P): (I1) Bałaban-type RG with observables, twist and T-local bounds down to scale
  P/K, plus (I2′) the Hessian floor at the two twisted vacua (exact λ_min = 8 sin²(π/2L) ≥ 18.74/P², V), give
  E₁ − E₀ ≥ c/P in e = 0, uniformly in a. The implication is V at the board's bookkeeping level. The repair (two vacua,
  Ω-even functions, HS not BL, RP of the original action) is confirmed.
- LEMMA P (k-uniform twisted propagator decay): Lane B's B14 proves it for the scalar operator (V, explicit constants),
  and it transfers to the gauge 1-form operator via our P4c/P4d block coercivity (repo files
  `Balaban-One-Form-Coercivity-Small-Field-2026-12-12.md`, `Balaban-Block-Local-Coercivity-2026-12-12.md`).
- Interacting step (M29): the locality rate resets each step; L_b ≳ 350 is an artifact (true decay gives L_b ≥ 5).
  Observable amplitudes grow like (log P/a)^p, which is irrelevant to the gap.
- BO (untwisted box, the spec's ring geometry, small P; M32 steps 1–3, review repairs R-a…R-g):
  E₁ − E₀ = (g^{2/3}/P)[(e₁ − e₀) + O(g^{2/3})] in e = 0, via momentum conservation, Coulomb gauge, Agmon and IMS
  localization to the 8 center images, then a Feshbach reduction (operator lemmas F1–F4). The fiber-gap lemma's free
  part is checked (N).
  (I1-u) closed at B14's level (M34: the block-constrained operator is independent of any flat background).
  Valley levels by Ritz (M32 step 5, N): e₀ ≈ 4.13 (A₁), E/T₂ ≈ 6.0–6.1, gap ≈ 1.9 ± 0.2 in units g^{2/3}/P
  (`board/ritz9.py`). Literature check of Lüscher–Münster NPB 232 (1984) still welcome.

## Newest (M34–M36)
- M34 (I1-u): block-constrained operator is independent of any flat background (holonomy only raises the floor); reviewed, holds
  with repairs r1–r3 (B14 P6 threshold must be ε ≲ 0.118 in 4D).
- M36.1 Lemma S1: one RG step with explicit norms from #91 + LEMMA P; contraction needs Bałaban's coupling extraction (CMP 109, B-pub).
- M36.2 single-scale expansions cannot be cutoff-uniform; only the fixed-cutoff gap is unconditional.
- M36.3 R8: small-box gaps + RP + locality cannot imply a large-P gap (Maxwell; also Banks–Zaks, C).

## Newest (M37–M39, Dec 23 ~09:50 UTC)
- M37: observables = complex fine-slice sources (Lemma O). RG input split: ours / Bałaban published (not re-read) / unwritten (u1 twist,
  u2 T→∞ via final-scale gap, u3 complex sources, u4 1-form floor).
- M38 (in progress): u4 — 1-form block floor equals the scalar floor under color decomposition (exact at L=4: 8.00 trivial,
  12.69 twisted; board/oneform_floor.py, board/scalar_phase.py). Dropping inter-block terms directly fails for 1-forms.
- M39: Dot's CT/BO audit accepted point by point; valley singlet gap > 0.128 PROVED (Dot); new R9: finite-a vacuum gap does not
  give the ordered thermal ratio without a uniform trace bound. CT/BO hypothesis lists sharpened (see BOARD M39).

## Next steps, in order
1. Explicit constants (P₁, N₀, α′) for CT and BO; Bałaban's bookkeeping on the untwisted part of the flow (B-pub, re-read).
2. Confirm the valley levels against Lüscher–Münster NPB 232 (1984) 445 (Ritz gives e₀ ≈ 4.13, gap ≈ 1.9).
3. Explicit constant α′ in LEMMA P for the 1-form operator (B14 P2 + P4d) (Lane C C5); one-loop floor correction and a
   rough P₁ (C6).
4. Numerics: twisted vs untwisted small-box e = 0 gaps on a fixed-P cutoff ladder (Lane D D7, D8, D9). Predictions:
   twisted E₁P → 2√2π ≈ 8.89; untwisted E₁P ∝ g^{2/3}; tunnelling splitting exponentially small.
5. Draft PR #320 (Lane B, open, scoped to SMALL boxes): review it against CT/BO and this board; update it as 1–3 land.
6. The large-P side is the open IR problem (R7). No route is known.

## How to run the checkers (numpy/scipy; OMP_NUM_THREADS=1; each ≲ 2 min unless noted)
- `python3 handoff/board/twist_lap.py` twisted adjoint Laplacian floor (exact 8 sin²(π/2L)).
- `python3 handoff/board/fibergap.py` F1 free fiber gap vs min|2πn ± c|.
- `python3 handoff/board/gauss_step.py 4 2 1.0 16,32` block-constrained twisted propagator decay, T-uniformity.
- `python3 handoff/board/mk_flow.py 1,2,3` MK flow (needs editing of the argument list inside).
- `python3 handoff/board/mc_wl.py su2 2.4 8 600 1` Wilson loops (~2 min); `mc_gen.py`/`mc_gen5.py` general actions;
  `mc_glue.py` 0⁺⁺ GEVP; `mc_fm.py` conditioned MC; `m19.py`/`m20.py` (need lane-b's b4_hess.py, not included).
- `python3 handoff/board/valley9.py 0.1 120 60000 1` valley QM path-integral MC (long; background).
- Lane B: `handoff/lane-b/b12/lemmaP_check.py`, `twisted_hessian.py`, `block_coercivity.py`; `b10/` Z₂ transfer matrices.

## Relevant PRs (all draft, none merged)
#320 (small twisted-box gap package, Lane B; CT + LEMMA P + two-vacuum gas), #317 (all-β mixing target, Theorem R), #318 (holonomy twist / vortex, Lane C), #128 (OpenAI Polyakov transfer, RG window
c < 2c₀ = 5.38), #116–#126 and #145–#151 (one-step Bałaban machinery at huge β), #24/#26 (Bałaban P4c/P4d coercivity),
#55/#64/#210 (target definitions), #232 (U(1) obstruction FU10).
