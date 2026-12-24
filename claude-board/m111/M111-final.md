# M111: the ultraviolet half of the seed (B1): weakest form, what UV stability gives, and the loss of the sup-norm transfer
(after adversarial review REVIEW-M111.md: HOLD WITH FIXES, nothing refuted; all fixes applied)

1. Weakest form Theorem B needs (V, by inspection of the proof). (B1) suffices, and no convergence of z_a is used: Theorem B uses
   z_a(n₀) ≤ 0.022 at each mesh separately. The proof is slightly weaker than "one physical L": it runs with a mesh-dependent seed size
   n₀(a) ≥ 2 provided L₂ := sup_a n₀(a)a < ∞, with m and P₁ computed from L₂. Read off the proof, the weakest form is
       (B1-min)  sup_{a ≤ a₀} min_{2 ≤ n ≤ L₂/a} z_a(n) ≤ 0.022.
   This freedom is also what Lemma BI needs (n₀ a multiple of 2^k so blocks tile the fine tori; ⌈L/a⌉ generally is not). Dot §7 allows
   threshold 0.023, but Theorem B's 0.6052 and m are not re-derived for it. M103's split (UVz) + (IRz′) is stronger than needed.
2. Exact two-sided form (V). Tori n×(2n)³ and (2n)⁴, short-axis transfer, as in Theorem B. ν(n) = Tr(T/λ₀)^n − 1 = Tr e^{−naH} − 1 on the
   gauge-invariant space of the side-2n spatial torus. ν is decreasing for any positive trace-class T (no seed needed), so
   (1 + ν(n))²/(1 + ν(2n)) ≥ 1 + ν(n) and
        log(1 + ν(n)) ≤ z(n) ≤ 2 log(1 + ν(n)).
   Hence ν(n) ≤ e^{0.011} − 1 ≈ 0.0111 ⇒ z(n) ≤ 0.022 ⇒ ν(n) ≤ e^{0.022} − 1 ≈ 0.0222. (B1) is, up to this factor 2, a small vacuum-subtracted
   thermal partition function at T = 1/(na) on the side-2na torus.
3. UV versus IR (C, interpretation).
   (UVz⁻) sup_a z_a(L) < ∞ (equivalently sup_a ν_a(L) < ∞). True for free fields (free Maxwell: z → 1.943, M98/M103). Given UV-stability bounds
   of the form e^{±K·coarse volume} on the effective action (Bałaban; as published conditional, M57), it would follow at every L, with
   sup_a z_a ≤ 32K n_c⁴ + O(1) (C). Not sufficient for Theorem B.
   (B1) at level 0.022 is IR content (class (b)): free Maxwell satisfies (UVz⁻) and fails (B1) at every L (z ≥ 1.83). No a-uniform upper bound at
   the 0.022 level is a purely UV statement.
4. The sup-norm transfer and its loss. By Lemma BI (V, M98), for the exact k-step marginal at scale l_B = 2^k a with a shape-independent per-block
   constant, z_a(n₀) equals z of the effective theory on the coarse torus of n_c = L/l_B sites. Dot §4 (V): if the per-site log-Boltzmann weights
   of two theories differ by at most c in sup norm over configurations, their z differ by at most 32c n_c⁴ (volumes 8n⁴, 16n⁴: 2·8 + 16 = 32).
   Hypothetical best case (GUESS): the effective action is (1/g_B²)S_W + E with |E| ≤ ε_B per block in sup norm, uniformly in a. Bałaban-type
   actions do NOT give this: on large-field regions only the weight is small, the log-density difference from Wilson is not bounded there,
   and large-field blocks have positive density in both measures (the board already records that Bałaban's actions are not in Dot's sup
   neighbourhood). A version covering large fields needs polymer control of both measures and adds the large-field activity to c; that only
   strengthens what follows. Even granting the best case,
       |z_a(L) − z_ref(L)| ≤ 32 ε_B n_c⁴,
   where z_ref is the seed of (1/g_B²)S_W on the n_c-site torus: the original problem at coupling g_B. It stops for two quantitative reasons.
   (a) The loss 32 ε_B n_c⁴. Identifying l_B with a(β_B) (C) and using two-loop asymptotic scaling anchored at a√σ = 0.185 at β = 2.5
       (C, order of magnitude only; two-loop scaling is off at β 2.5–3), with L√σ = 2.1 (m111/nc_table.py):
       log₁₀ n_c = 1.06, 1.61, 2.72, 4.99, 9.57, 21.1, 44.4 at β_B = 2.5, 3, 4, 6, 10, 20, 40, and log₁₀ n_c ≈ 1.2·10⁴⁰ at the couplings
       where the board's one-step chain closes (β ≳ 10^40.4, #126 conditional; #153 at 10^40.69; #145's 10^40.66 withdrawn). The per-block
       accuracy needed for a loss below 0.022 is ε_B ≤ 10^{−7.4}, 10^{−9.6}, 10^{−14}, 10^{−23}, 10^{−41}, 10^{−88}, 10^{−181}. The loss grows like
       e^{(12π²/11)β_B} ≈ e^{10.8 β_B}. Large-field suppression bounds a weight, not sup|E|; and its size is far too small anyway: #93's
       e^{−βη²/576} per block with the board's η = (2/π)ρ/√β is e^{−ρ²/1422}, β-independent; at fixed η the rate is at most 1/576 per unit β
       (#93, #124, #126). A perturbative tail is at best a power of g_B². So with the Wilson reference the transfer never closes, at any β_B.
   (b) The uncontrolled scales. Even with exact transfer, z_ref is the seed of a weakly coupled theory on a box n_c ≫ 1 blocks wide whose running
       coupling grows from g_B to O(1) at L (L√σ ≈ 2): log₂ n_c ≈ 3.5, 5.3, 9.0, 16.6 RG steps are uncontrolled at β_B = 2.5, 3, 4, 6. That is
       M97's one real gap (the crossover) in seed form.
   Sharper transfers. (i) Wrapping clusters (D19): only wrapping clusters survive in z, but using that needs a convergent polymer expansion of
   log Z of the effective theory on the whole n_c torus. Its correlation length is ξ ≈ n_c/(mL) ≈ 0.13 n_c blocks (≈ 1.5 blocks at β_B = 2.5),
   while convergent expansions are known only for β ≲ 1.2 (D19). (ii) Interpolation: Δz = ∫₀¹ dt [2⟨E⟩_short,t − ⟨E⟩_long,t]; the bulk cancels,
   leaving finite-size differences of one-point functions, which is an IR input. No improvement without IR input. (iii) A Cauchy transfer between
   exact marginals at two meshes, |z_a − z_a′| ≤ 32 n_c⁴ ‖E_a − E_a′‖_sup, could in principle avoid the Wilson reference (M97 Set B); but large
   fields break its sup norm too, and even then it only reduces (B1) to one fine-mesh instance, which M98 §4 says cannot be certified.
5. Summary (C). The loss of the sup-norm transfer is the factor 32(L/l_B)⁴ ∝ e^{(12π²/11)β_B}β_B^{−204/121}, plus log₂(L/l_B) uncontrolled RG
   steps. UV stability can at most give (UVz⁻); the 0.022 level of (B1) is IR. This is bookkeeping, not new mathematics; it pins the numbers.
