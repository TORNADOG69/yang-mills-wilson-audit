# A midpoint transition-band test for the filtered Wilson shear

19 December 2026. Follows [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209) and [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210).

**Status.** This is an analytic sufficient criterion, with a sharp control example. It does not prove that the interacting Wilson theory satisfies the criterion or that it has a mass gap.

## Finite-period bound

Use the same real Hermitian shear slab insertion, common positive normalization, and filter shift b at each comparison. Write F(t)=B(t−b)+B(t+b)−2B(t). Use physical free-gap coordinates between the slabs: if their half-width is r lattice steps and mesh is a, subtract 2ar from their center separation and 4ar from the original period. Denote this effective period by P. All underlying readings must have valid nonoverlapping buffers. Only consider a fixed earlier a0 and a later aligned u with a0≤u≤P/2 and F(a0),F(u)>0.

Pair the two ordered terms for each unequal pair of transfer energies. For Δ=|E_i−E_j|>0 the resulting filtered term is a nonnegative constant, independent of t, times cosh((P/2−t)Δ). The multiplier from the filter is 2(cosh(bΔ)−1); equal-energy pairs carry no weight. Normalize the positive paired terms at u to a probability μ_u. For ℓ=u−a0, let d=P/2−u≥0. The transport factor of a pair is exactly

    cosh(d Δ) / cosh((d+ℓ) Δ)
      = exp(−ℓ Δ) [1+exp(−2d Δ)] / [1+exp(−2(d+ℓ)Δ)]
      ≤ 2 exp(−ℓ Δ).

Consequently, for any fixed M>0,

    μ_u([M,∞)) F(u) ≤ 2 exp(−Mℓ) F(a0).

In particular, it suffices to prove μ_u([M,D])≥A exp(−γℓ) for a fixed band 0<M≤D, or the same lower bound on μ_u([M,∞)), with A>0 and 0≤γ<M independent of cutoff and period. Then

    F(u)/F(a0) ≤ (2/A) exp(−(M−γ)ℓ).

The test permits u=P/2, where a local forward ratio cannot show contraction on a symmetric circle.

## Transfer to fixed readings before taking limits

Assume the band hypothesis in #210's order: for each lateness R there are such aligned u≥a0+R on all sufficiently late extracted periods and all sufficiently fine meshes at each such period. Also assume the fixed-anchor and fixed-reading hypotheses of #210, with positive limiting filtered anchor G(a0). For a fixed valid t≥a0 and R≥t−a0, log-convexity of F on the aligned grid gives

    F(t)/F(a0) ≤ exp(−(M−γ)(t−a0)) max(1,2/A)^((t−a0)/R).

Take the ordered limits at fixed t, then let R→∞. Thus G(t)≤G(a0) exp(−(M−γ)(t−a0)). The positive limiting spectral measure has no support below M−γ (a positive mass on any interval bounded strictly below that value would violate the bound on late grid points). Under the remaining hypotheses of #64, the selected full gap is at least (M−γ)/2. No interchange of moving watchpoints and ordered limits is assumed.

## Sharp control and next step

Put two positive filtered amplitudes on vacuum-connected transitions of energies m and M, with 0<m<M. At all times between the anchor and midpoint, each finite-circle wrap factor lies in [1,2]. The M-band fraction is bounded above and below by fixed positive multiples of exp(−(M−m)(u−a0)). In the infinite period limit the filtered edge is exactly m. The rate M−γ is therefore sharp for this hypothesis; the example is a spectral control, not a Wilson example. The finite-circle envelope was also checked in 6,292 exact rational/exponent cases; the displayed identity is the proof.

**Open:** bound the marked band fraction for the actual interacting four-dimensional Wilson shear, or directly obtain an exponential midpoint-to-anchor contrast with the same ordered quantifiers.
