# B59: SU(2) with a fundamental Higgs as the massive reference. The rigorous analyticity region does not reach the pure-gauge line above strong coupling (Lane B, Dec 24)

Candidate 1 of B58's ranking. Labels: V, C, READ, RECALLED.

## Sources
- **Osterwalder–Seiler (Ann. Phys. 110, 1978) and Fradkin–Shenker (PRD 19, 1979)** (RECALLED; summarized in arXiv 1502.04362, READ).
  For a Higgs in the fundamental representation, convergent cluster expansions show analyticity of local expectations in a connected
  region of the (β, κ) plane. It is made of two strips:
  - a strong-gauge-coupling strip, small β for every κ, which includes the pure-gauge line κ = 0 only at small β;
  - a large-hopping strip, large κ for every β (the Higgs or unitary-gauge expansion).
  These meet at small β and large κ. The region's shape is a lower bound on the true region. The papers give no explicit β reach on κ = 0
  for SU(2) beyond the strong-coupling convergence radius.
- **arXiv 1502.04362 (READ)** argues that the FS/OS proofs have a gap: the analyticity of each partition-function ratio is not shown.
  That is that author's claim, not an established result.
- Mass gap: exponential clustering holds where the expansions converge (both strips). Nothing is known outside them.

## Test: does the region meet κ = 0 above β ≈ 1? No (C)
- On κ = 0 the only rigorous control is the pure-gauge strong-coupling expansion. In our normalization that is β < 0.125–0.25 (B49), or
  at the very most the region where the strong-coupling series is believed to converge (β ≲ 1.9, "appears to converge", not a bound;
  1502.04362).
- So the analytic path from the controlled Higgs region to pure SU(2) at β ≈ 2.3 runs through κ = 0 at small β, where the seed is
  already known (D19, B44). From there it needs pure-gauge control from small β up to 2.3, which is the crossover.
- In X58's frame, the direct path in κ on fixed seed tori is:
  z(κ = 0) − z(κ₀) = |L| ∫₀^{κ₀} [k_S(κ) − k_L(κ)] dκ, with k_Λ the mean hopping density ⟨Σ Re φ†Uφ⟩/|Λ|.
  - It needs box-scale clustering of the hopping density along a path that leaves both strips at β ≈ 2.3.
  - That is X58's form (b), gap-strength.

## Seed in the Higgs region itself (C, SEMI)
The light states are W/Z (3 vectors × 3 polarizations) and the Higgs scalar, roughly 10 states. A seed z ≈ 2X ≤ 0.022 needs about
Lm_W ≳ 7–8. That is fine for a reference, but it never helps the path back.

## Verdict
DEAD for the same reason as B57. The massive reference is controlled only in a region that meets pure SU(2) at strong coupling. The
bridge to β ≈ 2.3 at κ = 0 is the crossover itself. Not huge.

## Where all five candidates stand (B57–B59)
Every reference with rigorous or semiclassical control on the seed tori is either:
- (a) pure SU(2) at strong coupling;
- (b) a different theory whose controlled region meets pure SU(2) only at strong coupling (Higgs) or only in another geometry
  (centre-stabilized, small ℓ); or
- (c) a different limit (N → ∞ at strong 't Hooft coupling).
No candidate offers a controlled path into the crossover. That is consistent with M96–M99, M111, M115 and B47. The missing object stays
what B55 and X58 named.
