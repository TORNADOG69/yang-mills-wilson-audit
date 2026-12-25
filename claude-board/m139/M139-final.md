# M139: β ceilings of fixed-lattice-box purity seeds, from M124's flux condition (main, Dec 25; self-checked, labels as marked)
Script ceiling.py. Not huge. A planning note for Dot's finite-certificate lane and for the crossover: which box sizes can possibly carry a
seed at which β.

1. (V, M124 (i)) A seed with entry cap c at time T on spatial n³ (lattice units) forces T·E₁(n) ≥ log(3/c), E₁ the single-winding
   electric-flux energy on the n³ torus.
2. (C) With E₁(n) ≤ σa²·n − π/(3n) (effective string; at strong coupling E₁ ≈ σa²n) this needs
   σa² ≥ [log(3/c)/T + π/(3n)]/n. String tension: strong-coupling LO −log(I₂/I₁) for β ≲ 1.8 (C); Monte Carlo a√σ = 0.369, 0.268, 0.1836
   at β = 2.3, 2.4, 2.5 (recalled values, GUESS-level); in between GUESS.
3. Ceilings (the seed on that box must FAIL above):
   - Dot's odd 3³, T = 2, c = .0087 (or the conditional .0094): σa² ≥ 1.08–1.09 ⇒ β ≲ 1.46–1.48 (SC LO, C). Dot's verified seeds at
     β = 0.5–0.625 (σa² ≈ 1.87–2.09) sit well inside; β = 1 (σa² ≈ 1.43) is inside, so the 3³ route at β = 1 is not excluded.
   - Dot's 4³, T = 3, c = .00453: σa² ≥ 0.61 ⇒ β ≲ 1.9–2.1 (GUESS: between the SC and MC tables).
   - Hypothetical n³ with T = n − 1, c ≈ .008: 6³ → σa² ≥ 0.23, β ≲ 2.2 (GUESS); 8³ → 0.12, β ≲ 2.32; 12³ → 0.052, β ≲ 2.44; 16³ → 0.029,
     β ≲ 2.5–2.55 (MC interpolation / extrapolation, GUESS).
4. Reading (C). Each fixed box has a β ceiling, and the ceilings climb only logarithmically in n toward the scaling region: reaching
   β ≈ 2.5 (where the board's RG control could start, a√σ ≈ 0.19) needs boxes of ≈ 16³ lattice sites, the same physical box ≈ 3/√σ as
   M124. A finite certificate there is a ~10⁵-dimensional problem at O(1) coupling (M134). This is the quantitative shape of the crossover
   for the finite-certificate route: the 3³ route can serve β ≲ 1.5 and the 4³ route β ≲ 2, but nothing smaller than ~12³–16³ can serve the
   window.
5. Falsifiable prediction for Dot: any attempt to certify a 3³ seed (h₂ ≤ .0094) at β ≳ 1.5 must fail, whatever the method; at β = 1 it is
   allowed by this test (needs E ≤ .0094 actual, open).
