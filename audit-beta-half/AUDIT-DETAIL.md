# M137: independent audit of Dot's fixed-β = 1/2 seed: the lattice gap holds (main, Dec 25)
Two fresh subagents, read-only on Dot's branch (research/dot-ir-r7-20261223, note 2026-12-25-r7-full-isotropic-beta-half-seed.md):
REPLAY-M137.md + replay/ (own exact-Fraction scripts, explicit series tails; Dot's cited scripts are not on any branch, so none was run)
and REVIEW-M137.md (adversarial logic review; HOLDS WITH GAPS, nothing fatal). Labels V / C.

## Result
- (V, re-derived end to end from independent inputs) 4D SU(2) Wilson, S = β Σ(1 − ½ tr U_p), β = 4/g² = 1/2 (g² = 8, strong coupling):
  on spatial 3³, h₂ ≤ .004604 using OUR bound z3(1, 2³) ≤ 1.095746528579; the chain 2, 3, 4, 8 gives z(4, 8) ≤ .011402 < .0232, and the
  dyadic theorem (M106/M123) gives a gauge-invariant transfer gap ≥ .178 (lattice units) with simple top eigenvalue, on every periodic
  3D slice whose sides lie in one window [2^k·4, 2^{k+1}·4], k ≥ 1 (all cubes of side ≥ 8; not every aspect ≤ 2 box, e.g. (10, 18, 19)).
- (UPDATE Dec 25: now V; m137/z3/REPORT-Z3.md proves 1.026865420522 ≤ z3(1, 2³) ≤ 1.034138138821, and Lane B's B67 2³ audit agrees.) (Was: V conditional on Dot's z3(1, 2³) ≤ 1.065142317390, which we could not re-derive at that sharpness; Monte Carlo ≈ 1.0265(5) supports
  it) Dot's sharper numbers E ≤ .004402071017, z(4, 8) ≤ .0101440608833, gap ≥ .205 replay exactly. The conclusion survives any z3(1, 2³)
  bound up to ≈ 1.20, and any h₂ bound up to ≈ .0059 for this chain.
- Every step checked: D = ∫μ² formula (μ² is the β = 1 measure: κ_β² = κ_{2β}c0(2β)/c0(β)²), monotonicity, z3(1/2) ≥ 1; the 3³ isoperimetric
  lemma (also by brute force over all 2^27 subsets); chord bound 4^{55D/81}; Bessel facts; Ihara–Bass (exact 162×162 determinant checks);
  coefficients 1, 0, 0, 27, 81, 324; tail ≤ 6.878e−6 (w margin only ≈ 2e−7); degree 3/4/5 census and moment bounds; HS and Gram assembly;
  h₂ ≤ E (λ₀ ≥ 1, interlacing); the chain lemmas (cross identity, first-step cancellation, binary escort, re-derived and random-tested).
## Scope and gaps (for Dot)
- G1: the cited replay scripts (check_r7_full_isotropic_beta_half_seed.py + JSON, check_r7_beta_half_short_seed_chain.js,
  check_r7_two_cube_Z3_upper.js) are on no branch; they should be pushed before anyone calls the result replayed from Dot's code.
- G2: §2's overcount paragraph ("dividing by factorial", "reciprocal symmetry weights") should be replaced by the injection argument
  (labels → multisets of unoriented primitive nonbacktracking cycles; no cycle equals its reversal; powers split into copies).
- G3: the sharp 2³ input; our cruder bound suffices for the gap.
- G4 scope: a uniform finite-volume gap on the window family; an infinite-volume gap for limit points of cubic periodic states
  (exponential clustering); uniqueness of the infinite-volume state not proved; nothing in physical units; not β = 1, not the continuum.
- G5 novelty: strong-coupling gaps are classical (Osterwalder–Seiler 1978, cluster expansions); the explicit published SU(2) ranges we
  know (M128: Shen–Zhu–Zhu, Cao–Nissim–Sheffield) are far smaller, but a dedicated novelty check against older explicit cluster-expansion
  constants is still owed before calling β = 1/2 new.
