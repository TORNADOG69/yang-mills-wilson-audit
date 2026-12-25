# M144: extending Dot's certificate method beyond single-plaquette Wilson actions: what survives and what breaks (main, Dec 25; self-checked)
Script adjoint_coeffs.py (N, floating-point quadrature). Not huge. Labels V / C / N.

1. (V) Structure used by Dot's certificate (M137): in temporal gauge the one-step transfer is G = √μ K √μ with K = ∏_links k(U_l(t)^{-1}U_l(t+1))
   projected to gauge-invariant states; K is diagonal in Peter–Weyl labels with eigenvalues ∏_e r_{n_e}, and G ≥ 0 iff every character
   coefficient of the class function k is ≥ 0 (Bochner on SU(2); the label structure, interlacing and λ₀ ≥ 1 then go through).
2. (V for the criterion, N for the values) Mixed fundamental–adjoint single-plaquette actions k(g) = exp(β_F·½tr g + β_A·χ₁(g)/3):
   - β_A ≥ 0: all coefficients positive (k is a product of positive-type functions; numerically r_j > 0 for j ≤ 6 at (1, 0.25), (1, 1)).
     The method extends: replace r_n(β) by the mixed coefficients; the conditional single-link law is no longer von Mises–Fisher, so the
     staple concentration and Bessel-ratio steps (κ ≤ 4, r₂(κ) ≤ κ²/24, …) must be redone for the mixed conditional density (C, not done).
   - β_A < 0: negative coefficients appear (e.g. (1, −0.25): r_{3/2} = −4.8e−3; (1, −0.5): r₁ = −1.8e−2), so the one-step transfer has
     negative eigenvalues, (T) fails and the purity lemma (p_r ≥ 0) is lost.
3. (N, C) The blocked trajectory's two-moment projections (M72b) sit at small NEGATIVE β_A: (2.28, −0.07), (1.66, −0.08) show negative
   coefficients of size 7e−12 and 2.5e−7 at j ≈ 3.5–7; (1.84, −0.03) and (0.72, +0.02) show none above quadrature noise (~1e−14). So single-
   plaquette projections of the RG output can violate (T) by tiny amounts; a "near-(T)" chain with error terms of that size is plausible (C,
   not written). The exact block marginal itself satisfies (T) by Lemma BI (M143 (iv)); the violation is an artefact of projecting.
4. (C, from memory: Lüscher–Weisz 1984 on transfer matrices of improved actions) Actions with temporal rectangles have no one-step transfer;
   the two-step slab transfer is not positive for the usual negative rectangle coefficient (Symanzik, Iwasaki), so neither the r-scaled chain
   (M143 (i)) nor Dot's certificate applies to them.
5. Consequence (C). Dot-type certificates extend to RP single-plaquette families with β_A ≥ 0 (after redoing the conditional-moment steps),
   not to rectangle-improved or negative-adjoint actions. Since a reference at l√σ ≈ 1.1 must essentially be the RG output (M143 (vi)), and RG
   outputs at O(1) coupling carry rectangles and small negative adjoint parts, the certificate route at the crossover needs a method for the
   exact block marginal itself (or a perturbative near-(T) extension), which nobody has.
