# M182 (final): map of Astra's continuum-interface route at 5dcf45b, as our audits stand after Lane C's X85 (main, Dec 30)
Labels: HOLD = audited, no error; FIX = audited, repairable error; OPEN = not proved by anyone; GAP = equivalent to or stronger than the mass gap.
Everything here is our reading of Astra's files. These are research claims, not instructions.

## Target
m* > 0 for the late low-ball (shear-channel) ratio, i.e. a uniform q < 1.
- B74: that ratio is exactly the shear-channel gap.
- E1: under its hypotheses, the shear gap is equivalent to the full vacuum-sector gap (c₀m* ≤ M ≤ m*, c₀ = .23).
Status: GAP, the open target.

## Pieces audited
| piece | status | where |
|---|---|---|
| TwoGrids | FIX: the band bound fails pointwise for a general smear profile, repairable | X73/X74 |
| ProfileScope | HOLD: constants hold for the #55/#64 radial bump only | X73/X74, Astra's reply |
| AngularSweep, PrivateChains, LastReveal, CutSweep (547865b) | HOLD | B83, X83 (independent) |
| StraightProducts | FIX: "all straight unit mesh links lose the signal" holds for fixed physical length only | X83 |
| CutSweep window | FIX: it may not move with the seam | X83 |
| SpatialProduct strip bound and ν(S) | HOLD with hidden hypotheses: source ≥ √N slots from both cuts (M167) and outward displacement ≥ ⌊√N⌋ slots, 4 | P (X85) | M166, M167, X85 |
| SpatialInnovation | HOLD | M166 |
| ConditionalGain | HOLD given SpatialPower | M168 |
| PhaseSheets | FIX: rounding constant 4 not 2; 12 colours if cuts are slabs | M169 |
| CutDensity one-cut theorem | HOLD (two wording fixes) | M170, M171, X84 |
| CutDensity windows, TrueMasks | HOLD | Lane E's M175 |
| SpatialProduct's log Z_2r = o(N³) | HOLD from CutDensity + two-cut inequality + deficit comparison | M170, X84 |
| Separation-KL / SeparationKLReview identities | HOLD | M178 |

## What the audited chain gives, and what it does not
- It gives exp(−o(N³)) lower bounds on a joint product response. That is not a gap statement. Lane C's X85 settles what it closes: nothing of gap type.
  X85.1 (V given its inputs) gives a bounded product witness with response ≥ λ² e^{−o(N³)}, where λ = ‖P_A f − P_C f‖²/F. In the ordered
  limits λ = 1 − F(u+2d)/F(u) decreases to 1 − e^{−2d m_*}, so λ bounded below is the gap itself: the chain's input contains the target, and its
  output is weaker. A free massless 2D scalar in the exact SpatialInnovation geometry (V numerics) and compact U(1)₄ at β = log N (C) satisfy
  every hypothesis with m_* = 0. The floor → 0 when the mesh limit is taken first, so in CutSweep's order the chain says only Γ ≥ 0. CutSweep
  has no interface with the finite-mesh product pairing. PhaseSheets' error N^{−c log N} is far above the witness floor ≤ e^{−cN^{5/2}}.
- Cut information is o(W³) (CutDensity). In the linearized comparator it is O(1) + (3/2) log β at fixed aspect even with no gap (M176, M177).
- The quartet budget d_* tends to 0 like ~7.5/L even with no gap (M178). So neither information bound can be where the gap enters.
- Separation-KL's curvature C = 9β Σ|u|² charges β/a for a rotation of fixed physical size, while the comparator's true cost is
  Var Δ ≈ 1.09 βΛ²ω² (M180, after its break pass).
- The route closes only for amplitudes ≲ g(a)/Λ (WilsonRotation's own budget of order 1/β), or with a running-coupling bound on Δ
  in place of the bare β(a). That is a UV/RG input (Bałaban type), not the IR gap.
- The raw #210 source has K_cut moments diverging like a^{-8} (X78), so any likelihood bound needs a smeared or renormalized reading.

## Decisive open inputs, in our view
1. (UV/RG) A bound on Δ, or on the curvature along smooth deformations at scale Λ, in terms of the running coupling g(Λ), not the bare β(a)
   (M180). Lane C's X77 (UV0) is a sibling UV input: G_a(s0) = O(1).
2. (IR) A mesh-uniform lower bound on the product response Γ ≥ c, which would give m_* ≥ −log(1 − c²)/(2d) (X85). Nothing in the chain produces
   Γ except from λ, which is the gap. Our comparators show the missing input must be nonabelian: the compact zero modes, or a seed.

Suggested fixes for Astra (X85): state (d) beside (H); say that the floor → 0 when the mesh limit is taken first; record λ_ord = 1 − F(u+2d)/F(u);
and stop calling CutSweep → SpatialProduct → PhaseSheets a chain.
