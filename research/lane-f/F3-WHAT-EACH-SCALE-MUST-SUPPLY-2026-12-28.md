# F3: what a multiscale functional inequality must supply at each scale for SU(2)₄, and where it stops (Lane F, Dec 28 2026)
Unreviewed. Labels V / C / N / GUESS. Uses F1 (square-root locality) and F2 (universal interior bound), REVIEW-F1-F2.md.

1. **Target form (V, F1).** The inequality to aim at is (BP_ℓ): Var f ≤ K Σ_B E Var_B f, gauge-invariant f, blocks of fixed physical size ℓ, K uniform in a, volume, period. It gives m ≥ c/(ℓ√K) in every channel.
   The bare-link inequality at physical scale is the wrong form: it fails in 2D U(1), which has a gap (V, F1), and may fail for SU(2)₄ through topological charge. So the natural output of a Polchinski / Bakry–Émery flow
   for the bare Dirichlet form is not the thing to prove; the flow must stop at scale ℓ and hand over to blocks.
2. **What cannot be asked at one scale (C).** A gap for the conditional law of a whole patch of n ≥ 2 blocks, uniform over all exteriors, fails as β → ∞ at fixed n. Reason: take a closed loop of smooth exteriors on X ≅ S³ with winding 1
   in 𝒜/𝒢 (π₁(𝒜/𝒢) = π₃(SU(2)) = Z). A continuous choice of minimising interiors would change ∫tr F∧F by one unit around the loop and also return to itself, so somewhere two inequivalent interiors are both minimal.
   With a barrier of fixed action between them the patch gap is ≤ e^{−cβ}. (Continuum topology is standard; that the lattice barrier stays positive is argued, not proved.) So Knabe-type criteria (patch gap ≥ C/n² for every exterior) are
   not available at weak coupling. Only statements about the core of a patch can be uniform in the exterior.
3. **What F2 supplies (V).** For the core, extreme exteriors are harmless in action: at depth n the interior action is ≤ C(1 + n⁴L), and ≤ C[(m/n)^α + τ + n⁴L] in Q_m. This is the large-field half of a scale step, uniform in the exterior, and it uses that ℍ has real dimension 4 (fails for U(1)).
4. **What F2 cannot supply (C, N).** At small flux SU(2) is Maxwell. A constant abelian field b in a box of side s is a stable critical point until the charged Landau mode goes negative, b s² ≈ π² (−2b + 2π²/s² < 0 for the adjoint charge 2b,
   ignoring the wall in the 12-plane). F2's runs agree: b s² = 7.2 is recovered exactly, 12.8 decays. Below the threshold the interior field equals the exterior one: classical response exactly 1, no contraction.
5. **Bookkeeping (C).** Typical flux at scale j is b s² ~ g_j. For g_j ≪ 1 it sits far below the threshold, so a weak-coupling scale can contribute at most a factor 1 − O(g_j²) to the contraction of the low channel. With g_j² ~ 1/(2b₀ j log 2) the product over all weak-coupling
   scales is a power of the coupling, not e^{−(length)}. So no choice of flow gets a rate from the weak-coupling scales. The required input is (BP_ℓ) at the scale where g ~ 1, i.e. where typical flux reaches the threshold in 4. That is the crossover, the same place every other lane stops (B1, M159's (SC)).
6. **Heuristic (GUESS; tested in F4, inconclusive: no reduction resolved at b s² = 4, clear loss at 8 and 16).** The mass scale would be where typical fluctuations reach b s² ~ π²: exterior flux is then in F2's saturated regime for typical, not only extreme, exteriors, and the response drops below 1. Test: Monte Carlo of the mean interior flux response to an imposed exterior flux b s²
   (small versus above threshold) at fixed physical box size, for SU(2) and U(1). A number < 1 for SU(2) that is stable in a would name the quantity a crossover certificate should bound.

Verdict: the starting route (Polchinski-type criterion for the shear channel) is reduced to (BP_ℓ) at one physical scale. The scale-by-scale part has no gap content at weak coupling; F2 removes one real obstacle there (arbitrary exteriors). No step past the crossover.
