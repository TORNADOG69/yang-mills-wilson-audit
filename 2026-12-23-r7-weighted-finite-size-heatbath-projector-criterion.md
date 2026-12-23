# Weighted finite-size spectral criterion for actual Wilson conditional heatbath projections

23 December 2026. An explicit fixed-β_B finite conditional spectral test, alternative to worst-case Hamming. This is a sufficient criterion, not a claim it has been passed for β≈1–2.5. The actual registered-source transport and physical/ordered bridge remain separate. Inspired by the marked track's unweighted local projection square counting.

## 1. Actual projections, locality and conditional finite patches

Let μ be the actual finite periodic Wilson law with possible genuine raw pin pattern, or a specified finite-range effective law. Choose local translated update blocks with finite types, indices i=(x,a) on update lattice; every mutable raw link is covered. D_i=I−E_i, where E_i is exact conditional expectation replacing the block given its entire raw complement under μ. These are orthogonal projections in L²(μ). Let H=Σ_i D_i. D_i,D_j commute if their active blocks are disjoint and no interaction touches both (conditional law of interiors factors given common exterior). Thus their anticommutator is ≥0 for nonadjacent indices, and the possibly noncommuting pairs have displacement bounded R and degree Δ independent volume. For any pair, D_iD_j+D_jD_i≥−D_i−D_j by positivity of (D_i+D_j)².

For a finite patch of update indices, the union of their raw active blocks is finite; disintegrate μ over its exterior. Restricting exact updates to this finite conditional Gibbs law (including ALL boundary plaquettes) preserves the conditional expectations being used. If a local weighted sum of projections has a gap γ in each such anchored conditional law, its operator inequality A²≥γ A holds in full L²(μ), by direct integral (not assuming global gap). Local kernel constants if the patch updates cover its union: positive conditional densities and overlapping conditional-coordinate invariant subspaces imply intersection of E_i ranges consists of functions independent of all covered coordinates, as can verify by equivalence to product Haar. Gauge invariant subspace can be restricted if the finite check is proven on that invariant subspace and the decomposition preserves it, but safest test is all raw functions.

## 2. Smooth-window quadratic cancellation

Choose a finite nonnegative weight w_x on update-center positions in Z⁴, supported cube |x|∞<n and same weight for all finite update types. For translate z define H_z=Σ_i w_{x_i−z} D_i. Assume no wrap of support or use periodic translated weights with compatible larger tori. Write W=Σ_x w_x, N=Σ_x w_x², and c_δ=Σ_x w_x w_{x+δ}. Then exact translation identities (including different update types at same center):
  Σ_z H_z = W H,
  Σ_z H_z² = N Σ_i D_i + Σ_{i<j} c_{x_i−x_j} {D_i,D_j}.
Also N−c_δ=½Σ_x (w_x−w_{x+δ})²≥0. Consequently
  N H²−Σ_z H_z² ≥ −Σ_adjacent pairs (N−c_δ)(D_i+D_j)
                      ≥ − C_w Δ N R²/n² H
if the normalized difference energy for adjacent δ is ≤C_w |δ|²/n².

For tent w_x=(1−|x|∞/n)_+ on Z⁴, uniform Lipschitz constant ≤1/n in ℓ∞, support union of two expanded cubes O(n⁴) for |δ|≤R≤n. N≥c n⁴ by w≥1/2 on half cube. Hence bound holds with explicit dimension-only C_w, e.g. count union ≤(6n+1)^4, N≥(n)^4/4 for n≥2 gives conservative constant, or compute exact finite sums c_δ,N. Smooth separable profiles can optimize finite constants; no need choose a continuum approximation. All weights deterministic. For finite update types, W,N count only centers because both sides use same translation multiplicity.

If every actual conditional patch H_z has weighted spectral gap γ_w (uniform over actual pinned/exterior configurations of interest), then sum H_z²≥γ_w W H, and hence
  H² ≥ [γ_w W/N − Δ max_adjδ(N−c_δ)/N] H.
A strict positive margin gives actual uniform block heatbath gap by spectral theorem. For tent W/N≈constant and boundary correction O(1/n²), the DIRECT weighted finite patch spectral test need only exceed O(1/n²). Do not claim improved unweighted threshold automatically: min positive weight is ~1/n, so comparing weighted γ via w_min times an unweighted γ_0 merely returns O(1/n) requirement. A genuine direct weighted spectral calculation or a stronger comparison is required.

## 3. Why this is different from raw Hamming and what it would give

The test uses true conditional spectral forms with all overlapping plaquette interactions and gauge variables. It does not multiply individual staple TV influences, does not count Haar marginal independence as joint mixing, and can in principle pass even when a worst-case raw Hamming path criterion fails. Small perturbations of finite conditional kernels must preserve a strictly positive finite margin; for a finite-range action a uniform conditional log-density comparison gives an explicit form perturbation for each fixed patch. For general quasi-local interactions, nonadjacent projections need not commute exactly; the locality/error term must separately control the sum of their commutators/negative anticommutators. The present exact cancellation assumes a finite dependency radius; do not infer it for arbitrary analytic polymer norm without an error estimate.

Given a passed fixed-β_B global H gap, the marked track's local commutator/Duhamel finite propagation argument yields exponential connected covariance normalized by both L² norms and the smaller local support count in the same law (for finite supports). This could serve as a non-tautological H* fixed coarse acceptance plus actual source near norm and transport. A passed finite conditional certificate does not, on its own, prove physical registered filtered shear ratio after RG or continuum. The actual weighted finite conditional spectral margin is OPEN. The six-link thermal pair obstruction concerns difference frequencies, not this heatbath generator. No continuum result.
