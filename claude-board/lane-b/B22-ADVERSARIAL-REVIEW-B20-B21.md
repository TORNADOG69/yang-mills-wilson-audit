# B22: adversarial review of B20 and B21 (independent reviewer, Dec 23)
Verdicts: HOLDS / HOLDS WITH REPAIR / FALSE / GAP. Reviewer scripts are in /tmp/rev (they are not part of the repo). I re-ran certify_barrier_arb.py at K = 4 with κ = 0.5 and got margin +0.00832, the same as the note.

## Headline
One real error. The "sharpened σ-bound" h ≥ 2x_max + x_2nd (K6′/K6″) is FALSE. Both Arb certificates (B20 K6″ and B21 §2) certify B(c) = 2c_max + c_2nd + W, which is not a lower bound for anything. A valid replacement exists and stays positive (item 5), so the BO chain survives after recertification. B21's T-BO_K is labelled too strongly (item 8).

## 1. K1/K2: HOLDS (with remarks)
- Zero set: V_cl = 0 iff all plaquettes are 1, i.e. the connection is flat. π₁(T³) is abelian, and commuting triples in SU(2) lie in one torus. So the zeros are the full valley, with no remote wells. Correct.
- The Agmon arithmetic checks: on T_ε^c, √(2(g⁻²V − E))/g ≥ g^{-1-η}, and over a distance ε/4 this gives e^{-g^{-2η}/4}.
- Units: E_q(0) = 1828 at K = 4 (eq_K4.txt, P = 1 units, so O(K⁴), not O(K³)). The condition g^{-2η} ≥ 2(E_*+1) then forces g ≲ 3658^{-3/2} ≈ 5·10⁻⁶. That is true but has no quantitative content.
- Normalization slip: "V_cl = Σ(2 − tr U_p) = Σ|U_p − 1|²" holds only in the R⁴ norm. The numerics (κ fitted so that ω = K f) correspond to H = (g²/2)ΣE² + (2/g²)Σ(2 − tr U), the standard β = 4/g² Kogut-Susskind Hamiltonian, not to the displayed H_g. Fix the display.

## 2. K3: GAP (constant error plus a missing step)
- FP floor 4 sin²(π/2K): HOLDS. p_μ ∈ [π/K, 2π − π/K] for k_μ ≠ 0, and the Lipschitz extension is conservative.
- The uniqueness radius 0.0132 is WRONG as computed. Reusing M48's BCH constant 12 is fine, since Ad(background) is an isometry. But the factor 2.7 = 2.1·√(2/λ₁) uses the TWISTED Stab floor λ₁ = 1.1716. The untwisted version modulo constants: split g = ḡ + g′, where ḡ is the mean. The quadratic form is diagonal in momentum, so ‖gU − U‖² ≥ λ′‖g − ḡ‖² and dist(g, constants)² ≤ 2‖g − ḡ‖². Here λ′ = 4 sin²(π/2K) = 0.586 at the face. So the factor is 2.1·1.848 = 3.88, and 3.88r < 0.0488 − r gives **r < 0.0100** (not 0.0132). Harmless, since r = O(g^{1−η}).
- Missing step: Lemma U compares g·U_C with U_C. Two chart points (C, a) ~ (C′, a′) with C′ ≠ C (not conjugate) are not covered. Repair: run the contraction jointly in (δC, χ) modulo the stabilizer, or first show that gauge invariants fix C up to conjugation within O(K r).
- Singlet restriction and Jacobian: HOLDS at fixed K. The C-dependence of J(C,0) gives a g²·O(1) potential, which is negligible.
- Gluing: GAP. The IMS slabs reach |c_μ| = π + w, but the certificate covers only [0, π]³. In chart 0's bookkeeping W is not symmetric about π, so the slab beyond π needs its own check: certify on [0, π + w]³.

## 3. K4: HOLDS WITH REPAIR
- Dirichlet versus IMS: localizing to the tube costs g²|∇χ|² ~ g^{2η}, which is polynomial, not e^{-cg^{-2η}}. It is supported where g⁻²V ≥ g^{-2η}, so it can be absorbed, but that must be written out (a relative potential change on the transition shell, then Agmon again). The product domain {|a| ≤ r} is compatible with the C-IMS and with Feshbach (the Dirichlet fiber has a C-independent domain). But the Coulomb fiber space itself depends on C for non-abelian C, so a moving frame is needed (Christ-Lee). It is V*, as labelled.
- Temple: HOLDS. Step 4 bounds λ₂(F) itself (min-max from (1 − θ)F_q ≤ F′), which is what Temple needs.
- ℓ_C(a) = 0 for non-commuting C: HOLDS. At a translation-invariant constant background, the link gradient G_{(x,μ)} = G_μ does not depend on x, so Σ_x G_μ·a_{x,μ} = 0 for a ⟂ constants. This holds in either parametrization.

## 4. K5: HOLDS WITH REPAIR
- With P the projector onto the exact fiber ground state, QF(C)P = 0 identically, so the O(g) cubic drops out of the coupling. It enters only E_fib (O(g²) by Temple) and ∂_C P (through ∂_C W₃).
- Repair 1: ‖(∂_C F)φ‖ = O(1) needs ⟨φ, |a|⁴φ⟩ = O(g⁴) for the INTERACTING φ. The Dirichlet radius alone gives only g⁻²r² = g^{-2η}. Moment bounds follow from (1 − θ)F_q ≤ F′ plus a Combes-Thomas or Agmon bound in a. Write them.
- Repair 2: F(C) is analytic with C_K-bounded derivatives, not "polynomial" (the links are exp(C/K)). The argument against Dot's ε²-oscillation example still works.

## 5. K6′/K6″: the σ-bound is FALSE; W(c) itself HOLDS
- The W formula is correct. A complex charged field has zero-point Σ_k ω(k + c) per polarization, so Σ_q Σ_{k≠0} with 2 × ½ is right. The k = 0 charged modes are part of C. w_closed gives −2.6680 at (π, 0, 0), K = 4, the same as the Hessian value in eq_K4.txt.
- **Counterexample to h ≥ 2x_max + x_2nd.** Write x_μ = c_μ n + y_μ with y ⊥ n. Lagrange's identity gives V = ½(|c|²|y|² − |c·y|²) + O(y⁴): four real oscillators with frequency |c|₂, so the transverse zero-point is 2|c|₂. Take a trial state at c = R(1,1,0): a transverse Gaussian times slow bumps of width R^{1/2}. Then ⟨h⟩ = 2√2 R + O(R^{1/2}), while ⟨2x_max + x_2nd⟩ = 3R − O(R^{1/2}). The difference (2√2 − 3)R = −0.17R → −∞. On the plane c₃ = 0, the inequality 2 + t > 2√(1 + t²) holds for every t ∈ (0, 1]. On the lattice at (π, π, 0), K = 4, the exact harmonic constant-mode zero-point is 2K f(c/K) = 8.66 < 3π = 9.42.
- Where the argument breaks: a map σ that is not injective uses V_{1j} twice (σ(2) = σ(3) = 1 needs 2V₁₂ + V₁₃ and drops V₂₃). The only valid bounds are h ≥ Σ|x_i| (σ a 3-cycle, exact use of h) and h ≥ 2|x|_max (T₂ + V₁₂ + T₃ + V₁₃, dropping T₁ + V₂₃). Patching between them by IMS in angular sectors is legitimate: the cost is O(g²/|C|²), negligible at |C| ≥ g^{1/6}.
- Repaired object: B_v(c) = max(Σc, 2c_max) + W. On the π/24 grid, min B_v/c_max = 0.615 (K = 4), 0.426 (8), 0.389 (16), 0.378 (48), attained at (π, π, 0). For the transfer version, B_v^T gives 0.782 (4) and 0.467 (8).
- Rigorous recheck: certify_barrier_arb.py, modified only in the barrier line, gives at K = 4, κ = 0.5: CERTIFIED, margin +0.00001 (very tight). The transfer version at K = 4, κ = 0.5 gives margin +0.00167. K = 8 must be rerun at κ ≈ 0.3. Everything downstream (K3.6's "> 1.5", K7's constant) scales with κ.

## 6. Arb certificates: HOLD for what they compute, but they compute the false B
- Per-mode Hessian bounds are correct. ∇²f = diag(cos p)/f − vvᵀ/f³ with |v|² = Σ sin²p ≤ f², so the norm is ≤ 2/f. For 2 asinh(f/2), the extra term is |g″||∇f|² ≤ max (f/4)(1 + f²/4)^{-3/2} = 0.192 ≤ 1. The transfer gradient den = f√(1 + f²/4) is correct.
- f_min: correct. For k_μ ≠ 0, p stays in (0, 2π) and the minimum is at an endpoint.
- Taylor bound: Σ|g|·hw (ℓ¹/ℓ^∞) + ½H·3hw² is correct. The order statistics of `lo` are valid lower bounds, and `m > 0` is a certain-truth test. The small-c bound needs only 2c_max, which is valid, and ∇W(0) = 0.
- Fundamental domain: W is invariant under coordinate permutations and single sign flips (k_μ → −k_μ). The reduction is legitimate.
- Float leaks (ulp level, harmless, but not strictly rigorous):
  - the tie branch `arb(min(float(a.lower()), …))` at k_μ = K/2, where a = b exactly;
  - the skip test `max(hif) <= float(r0.lower())`;
  - `sorted`/`max` with `key=float`.
  Fix: use arb comparisons, or take a.lower() as an arb.

## 7. K7: HOLDS WITH REPAIR
- Inner region: correct (|x| ≤ h suffices; √3 is not needed).
- IMS in V: the note uses a LOWER bound |∇V| ≳ g^{1/2} where the cost needs an UPPER bound. Correct version: |∇V|² ≤ 4|C|²V (from Σ_i|∂_iV|² ≤ |C|²·4V), so the cost is ≤ 4g²|C|²/v = O(g^{4/3−ζ}). That is better than the claimed g^{2/3−2ζ}.
- The distance-to-commuting step is fine: b is 3-Lipschitz, d ≪ g^{1/6}, and W is conjugation-invariant. Constant: 0.5c_max ≥ 0.29|C|, not 0.4. With the repaired κ it becomes κ|C|/√3.
- (a) and (b) are still N from 10 random rays. (b) is a Hessian at C = 0 and can be certified like H.

## 8. B21
- t_j = I_{2j+1}/I_1: HOLDS. The asymptotics are WRONG at second order. The large-β expansion gives log t_j = −2j(j+1)/β − j(j+1)/β² + O(β⁻³); I checked numerically that (exact − lead)·β² → −2.00 and −5.95 for j = 1, 2 at β = 400. So R_𝒦 contains −(g⁴/16)ΣE². That is a coupling shift g_E² = g²(1 + g²/8), harmless at relative O(g²), but "‖R_𝒦‖ ≤ Cg⁶(ΣE²)²" is false.
- W = β Σ(1 − ½ tr U_p) = (2/g²)Σ(2 − tr U), not g⁻²V_cl·(1 + 0).
- 2 asinh(f/2): HOLDS, in lattice units. But the numbers are unit errors:
  - "2 asinh(1.53) = 2.42" should be 2K asinh(f/2) = 2.99/P at K = 4;
  - "2 asinh(5.657/2) = 3.43" should be 5.27/P (and the expression itself equals 3.53).
  Both errors go in the safe direction.
- T-BO_K is labelled TOO STRONGLY ("V given V* items"):
  - (i) it certifies the false B (item 5);
  - (ii) it mixes the Hamiltonian σ-bound with Trotter fast energies. Near the faces, the charged constant modes have lattice frequency up to √3π/K ≈ 1.36, so "slow ⇒ Trotter-short" fails exactly where the barrier is used. No operator inequality −log T ≥ b + W^T is proved (log of a product is not a sum). Even the harmonic constant part should be 2K asinh(·), about 5% lower at K = 4;
  - (iii) transfer-Feshbach is asserted, not written.
  Relabel: CONDITIONAL on a transfer σ-bound (OPEN), the recertified barrier, and the V* items.
- (H-sp): mostly sensible, but repair the statement:
  - top eigenvalues of T_a^{τ/a} carry e^{−τE_vac}, with E_vac divergent as a → 0, so state the comparison for ratios λ_i/λ₀;
  - the R_K form bound is redundant given spectral agreement, and spectral agreement is essentially the whole small-box continuum problem restated. That is honest as OPEN, but it is not a reduction.
- (GAP-MEM): no counterexample under its hypotheses. The bond-skipping estimate gives exactly the rate Δ − εΣ_r e^{−(m−Δ)r}, so m > Δ suffices and "2Δ" is unnecessary. The conclusion is an ABSOLUTE shift cε, so it protects the slow gap only if sup|V| ≪ Δ ≈ 0.12 g^{2/3}, uniformly over the WHOLE slow space (including C ~ π, where fiber-induced couplings are O(1)). The real memory from integrating out fast modes comes from g²∂_C·∂P, which is increment/velocity-dependent and unbounded in sup norm. Example showing that boundedness is essential: Gaussian AR(1) with a = e^{−Δ}, unit variance, and memory −εe^{−mr}x_s x_t. The precision symbol at 0 is (1 − a)/(1 + a) − εe^{−m}/(1 − e^{−m}). At Δ = 0.1, m = 0.3 > 2Δ it vanishes at ε = 0.04996/2.858 = 0.0175, so the gap is completely lost at ε ≈ Δ/5.7. Repair: state GAP-MEM with V bounded relative to the slow form (or in the weighted norm the RG actually supplies), with ε measured in units of Δ.

## Net
- Fatal as written but repairable: the σ-bound. Recertify with max(Σc, 2c_max) + W at κ ≈ 0.3 for K ≥ 8.
- Constant errors: the uniqueness radius (0.0100), the 0.4 constant, the asinh numbers, and the Bessel second order.
- Labelling: T-BO_K is not V-given-V*. It needs a transfer σ-bound that does not exist yet.
- Nothing here touches the continuum: (H-sp) and (GAP-MEM) remain OPEN, and GAP-MEM as stated does not fit the actual memory.
